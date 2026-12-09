"""
Tests for the run comparison utility (Step 16).
"""

from __future__ import annotations

import os
import pytest

from steel_model.run import run_experiment
from steel_model.compare_runs import compare_runs

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS_DIR = os.path.join(PROJECT_ROOT, "configs", "runs")


def test_compare_runs_execution(capsys):
    """Verify that compare_runs runs and outputs comparison summaries without crashing."""
    run_cfg1 = os.path.join(RUNS_DIR, "mode_a_baseline.yaml")
    run_cfg2 = os.path.join(RUNS_DIR, "mode_b_scrap.yaml")

    # Generate results
    dir1 = run_experiment(run_cfg1)
    dir2 = run_experiment(run_cfg2)

    # Compare
    compare_runs(dir1, dir2)

    captured = capsys.readouterr()
    assert "Feasibility Difference" in captured.out
    assert "Objective Difference" in captured.out
    assert "Technology Share Differences" in captured.out
