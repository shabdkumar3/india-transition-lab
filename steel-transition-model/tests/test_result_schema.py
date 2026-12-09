"""
Tests for result output schema and JSON/CSV consistency (Step 16).
"""

from __future__ import annotations

import json
import os
import pandas as pd
import pytest

from steel_model.run import run_experiment

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS_DIR = os.path.join(PROJECT_ROOT, "configs", "runs")


def test_json_csv_consistency():
    """Verify that JSON and CSV result outputs contain identical data fields."""
    run_cfg_path = os.path.join(RUNS_DIR, "mode_a_baseline.yaml")
    results_dir = run_experiment(run_cfg_path)

    # 1. Load JSON
    with open(os.path.join(results_dir, "results.json"), "r", encoding="utf-8") as f:
        res_json = json.load(f)

    # 2. Load CSV
    res_csv = pd.read_csv(os.path.join(results_dir, "results.csv"))

    # Verify row counts
    assert len(res_json["yearly_results"]) == len(res_csv)

    # Verify values for select years
    for idx, yr_json in enumerate(res_json["yearly_results"]):
        year = yr_json["year"]
        csv_row = res_csv[res_csv["year"] == year].iloc[0]

        # Verify resources
        assert yr_json["H2"] == pytest.approx(csv_row["H2"], abs=1e-5)
        assert yr_json["electricity"] == pytest.approx(csv_row["electricity"], abs=1e-5)
        assert yr_json["CO2"] == pytest.approx(csv_row["CO2"], abs=1e-5)
        assert yr_json["investment"] == pytest.approx(csv_row["investment"], abs=1e-5)

    # Verify shares
    for tech, share_val in yr_json["technology_shares"].items():
        assert share_val == pytest.approx(csv_row[f"share_{tech}"], abs=1e-5)


def test_run_artifact_surfaces_economic_completeness():
    """The run results.json must carry the economic-completeness flags and the
    interpretation caveats so the cornered Scrap-EAF mix is never read as a
    cost conclusion (ECONOMIC_INTEGRATION_AUDIT.md, 2026-08-14)."""
    run_cfg_path = os.path.join(RUNS_DIR, "mode_a_baseline.yaml")
    results_dir = run_experiment(run_cfg_path)

    with open(os.path.join(results_dir, "results.json"), "r", encoding="utf-8") as f:
        res_json = json.load(f)

    # Economic-completeness flags must be present (not null / missing).
    assert "economically_complete" in res_json
    assert isinstance(res_json["economically_complete"], dict)
    assert res_json["economically_complete"]["BF-BOF"] is True
    assert res_json["economically_complete"]["NG-DRI-EAF"] is True
    # All routes now have cross-referenced economics, so all should be complete.
    for route, complete in res_json["economically_complete"].items():
        assert complete is True, f"{route} should be economically complete"

    # The interpretation caveats must be surfaced.
    assert isinstance(res_json["interpretation"], list)
    assert len(res_json["interpretation"]) > 0
    # total_cost should be present (economics are complete).
    assert res_json["yearly_results"][0]["total_cost"] is not None
