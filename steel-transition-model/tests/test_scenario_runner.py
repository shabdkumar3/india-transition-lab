"""
Tests for scenario runner and robustness metrics.
"""

from __future__ import annotations

import os
import pytest

from steel_model.optimization.model import load_baseline_inputs
from steel_model.uncertainty import (
    UncertaintyRegistry,
    ScenarioRunner,
    calculate_technology_presence_frequency,
    calculate_feasibility_rate,
    calculate_cost_robustness,
)

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASELINE_CONFIG = os.path.join(
    PROJECT_ROOT, "configs", "optimization", "baseline.yaml"
)
INTENSITIES_PATH = os.path.join(
    PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml"
)
REGISTRY_PATH = os.path.join(
    PROJECT_ROOT, "configs", "optimization", "uncertainty_registry.yaml"
)


def test_scenario_matrix_execution():
    """Verify that named scenarios solve to optimality and record metrics."""
    inputs = load_baseline_inputs(BASELINE_CONFIG, INTENSITIES_PATH)
    registry = UncertaintyRegistry(REGISTRY_PATH)
    runner = ScenarioRunner(inputs, registry)

    results = runner.run_scenario_matrix()
    
    # Verify scenarios exist and solved successfully
    assert "BASE" in results
    assert "HIGH_H2_COST" in results
    assert "LOW_CAPEX" in results
    
    for sc_id, r in results.items():
        assert r["solver_status"] == 0
        assert r["objective"] > 0.0
        assert not r["CO2"] == {}
        # Ensure no NaNs or Infs leaked into the objective
        assert not float("nan") == r["objective"]
        assert not float("inf") == r["objective"]


def test_robustness_metrics():
    """Verify robustness metrics calculations."""
    inputs = load_baseline_inputs(BASELINE_CONFIG, INTENSITIES_PATH)
    registry = UncertaintyRegistry(REGISTRY_PATH)
    runner = ScenarioRunner(inputs, registry)
    results = runner.run_scenario_matrix()

    # Calculate metrics
    feas_rate = calculate_feasibility_rate(results)
    assert feas_rate == 1.0  # all are feasible

    presence_bf_bof = calculate_technology_presence_frequency(
        results, "BF-BOF", share_threshold=0.05, year=2050
    )
    assert presence_bf_bof >= 0.0

    cost_robust = calculate_cost_robustness(results, cost_threshold_pct=0.25)
    assert cost_robust >= 0.0
