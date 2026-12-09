"""
Uncertainty regression tests.
"""

from __future__ import annotations

import os
import pytest

from steel_model.optimization.model import load_baseline_inputs
from steel_model.uncertainty import UncertaintyRegistry, ScenarioRunner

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
FROZEN_BASELINE_OBJECTIVE = 1726583.3837816007


def test_base_scenario_reproduces_objective():
    """Verify that the BASE scenario reproduces the frozen baseline objective exactly."""
    inputs = load_baseline_inputs(BASELINE_CONFIG, INTENSITIES_PATH)
    registry = UncertaintyRegistry(REGISTRY_PATH)
    runner = ScenarioRunner(inputs, registry)

    results = runner.run_scenario_matrix()
    base_res = results["BASE"]
    
    assert base_res["solver_status"] == 0
    assert base_res["objective"] == pytest.approx(FROZEN_BASELINE_OBJECTIVE, rel=1e-9)


def test_no_m1_leakage_in_scenarios():
    """Verify that no M1 or synthetic b_elec parameters leak into runner inputs."""
    inputs = load_baseline_inputs(BASELINE_CONFIG, INTENSITIES_PATH)
    registry = UncertaintyRegistry(REGISTRY_PATH)
    runner = ScenarioRunner(inputs, registry)

    # Inputs should not have M1 enabled
    assert runner.inputs.m1_enabled is False
    
    # b_elec registry entry should have base_value as None
    b_elec = runner.registry.get_parameter("b_elec")
    assert b_elec.base_value is None
    assert b_elec.lower_bound is None
