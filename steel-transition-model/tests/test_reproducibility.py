"""
Reproducibility tests verifying identical outputs from identical runs (Step 16).
"""

from __future__ import annotations

import json
import os
import pytest

from steel_model.run import run_experiment

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS_DIR = os.path.join(PROJECT_ROOT, "configs", "runs")


def test_reproducible_baseline_runs():
    """Verify that running the baseline twice produces identical objectives and trajectories."""
    run_cfg_path = os.path.join(RUNS_DIR, "mode_a_baseline.yaml")

    # Run 1
    dir1 = run_experiment(run_cfg_path)
    # Run 2
    dir2 = run_experiment(run_cfg_path)

    # Load results
    with open(os.path.join(dir1, "results.json"), "r", encoding="utf-8") as f:
        r1 = json.load(f)
    with open(os.path.join(dir2, "results.json"), "r", encoding="utf-8") as f:
        r2 = json.load(f)

    # 1. Compare objective
    assert r1["objective"] == pytest.approx(r2["objective"], rel=1e-9)
    assert r1["objective"] == pytest.approx(1726583.3837816007, rel=1e-9)

    # 2. Compare yearly trajectories
    y1 = r1["yearly_results"]
    y2 = r2["yearly_results"]
    assert len(y1) == len(y2)

    for d1, d2 in zip(y1, y2):
        assert d1["year"] == d2["year"]
        assert d1["H2"] == pytest.approx(d2["H2"], abs=1e-9)
        assert d1["electricity"] == pytest.approx(d2["electricity"], abs=1e-9)
        assert d1["CO2"] == pytest.approx(d2["CO2"], abs=1e-9)
        assert d1["investment"] == pytest.approx(d2["investment"], abs=1e-9)

        # Tech shares and activity
        for tech in d1["technology_shares"]:
            assert d1["technology_shares"][tech] == pytest.approx(d2["technology_shares"][tech], abs=1e-9)
            assert d1["production"][tech] == pytest.approx(d2["production"][tech], abs=1e-9)
            assert d1["capacity"][tech] == pytest.approx(d2["capacity"][tech], abs=1e-9)
