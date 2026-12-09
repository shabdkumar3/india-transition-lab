"""
Tests for the run manifest schema and properties (Step 16).
"""

from __future__ import annotations

import json
import os
import pytest

from steel_model.run import run_experiment

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS_DIR = os.path.join(PROJECT_ROOT, "configs", "runs")


def test_manifest_metadata_correctness():
    """Verify that the generated manifest includes all mandatory fields."""
    run_cfg_path = os.path.join(RUNS_DIR, "mode_a_baseline.yaml")
    results_dir = run_experiment(run_cfg_path)

    manifest_path = os.path.join(results_dir, "run_manifest.json")
    assert os.path.exists(manifest_path)

    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    # Check mandatory fields
    assert "run_id" in manifest
    assert "config_hash" in manifest
    assert "data_hash" in manifest
    assert "objective" in manifest
    assert manifest["model_version"] == "0.16.0"
    assert "git_available" in manifest
    assert "environment_metadata" in manifest
    
    # Check solver info
    assert "HiGHS" in manifest["solver"]
    assert manifest["solver_status"] == "OPTIMAL"
