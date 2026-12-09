"""
Tests for the run execution pipeline and configuration validations (Step 16).
"""

from __future__ import annotations

import os
import pytest
from pydantic import ValidationError

from steel_model.run import run_experiment, validate_config_dict, apply_overrides
from steel_model.run_schemas import RunConfig

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS_DIR = os.path.join(PROJECT_ROOT, "configs", "runs")


def test_baseline_execution_pipeline():
    """Verify that running the baseline run configuration completes and saves results."""
    run_cfg_path = os.path.join(RUNS_DIR, "mode_a_baseline.yaml")
    results_dir = run_experiment(run_cfg_path)
    
    assert os.path.exists(results_dir)
    assert os.path.exists(os.path.join(results_dir, "run_manifest.json"))
    assert os.path.exists(os.path.join(results_dir, "results.json"))
    assert os.path.exists(os.path.join(results_dir, "results.csv"))
    assert os.path.exists(os.path.join(results_dir, "plots", "tech_share.png"))


def test_invalid_configuration_rejections():
    """Verify that validation rejects invalid feature combinations."""
    # 1. Mode A + endogenous learning (rejected by config validation)
    run_cfg = RunConfig(
        base_config="configs/optimization/baseline.yaml",
        overrides={"mode": "MODE_A", "use_endogenous_learning": True}
    )
    with pytest.raises(ValueError, match="Mode A cannot enable endogenous learning"):
        validate_config_dict(run_cfg.overrides, run_cfg)

    # 2. M1 + exogenous electrolyser (double counting electrolyser learning)
    run_cfg_m1 = RunConfig(
        base_config="configs/optimization/baseline.yaml",
        overrides={
            "mode": "MODE_B",
            "use_endogenous_learning": True,
            "use_m1_electrolyser_learning": True,
            "use_exogenous_electrolyser_cost_curve": True,
        }
    )
    with pytest.raises(ValueError, match="mutually exclusive"):
        validate_config_dict(run_cfg_m1.overrides, run_cfg_m1)


def test_external_pending_protection():
    """Verify that enabling routes with EXTERNAL_PENDING values is rejected without overrides."""
    # Coal-DRI-EAF has pending economics in baseline
    run_cfg = RunConfig(
        base_config="configs/optimization/baseline.yaml",
        overrides={"enabled_routes": ["BF-BOF", "Coal-DRI-EAF"]},
        allow_external_pending=False
    )
    with pytest.raises(ValueError, match="contains EXTERNAL_PENDING parameters"):
        validate_config_dict(run_cfg.overrides, run_cfg)
