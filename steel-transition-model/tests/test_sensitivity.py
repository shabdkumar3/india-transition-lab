"""
Tests for OAT sensitivity and override mechanisms.
"""

from __future__ import annotations

import os
import pytest

from steel_model.optimization.model import load_baseline_inputs, BaselineMILP
from steel_model.uncertainty import (
    UncertaintyRegistry,
    ScenarioRunner,
    apply_overrides,
    extract_scenario_metrics,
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


def test_apply_overrides():
    """Verify that apply_overrides updates inputs in-memory and isolates copies."""
    inputs = load_baseline_inputs(BASELINE_CONFIG, INTENSITIES_PATH)
    
    # Override discount rate
    overridden = apply_overrides(inputs, {"discount_rate": 0.15})
    assert overridden.discount_rate == 0.15
    # Original is untouched
    assert inputs.discount_rate == 0.08

    # Override scrap price
    overridden2 = apply_overrides(inputs, {"price_scrap": 180.0})
    assert overridden2.resource_price_model_unit["scrap"] == 180.0
    assert inputs.resource_price_model_unit["scrap"] == 250.0

    # Override capex
    overridden3 = apply_overrides(inputs, {"capex_BF-BOF": 85.0})
    assert overridden3.capex_annualised_usd_per_t["BF-BOF"] == 85.0
    assert inputs.capex_annualised_usd_per_t["BF-BOF"] == 73.0


def test_oat_runner():
    """Verify that OAT runner runs a subset of bounds successfully."""
    inputs = load_baseline_inputs(BASELINE_CONFIG, INTENSITIES_PATH)
    registry = UncertaintyRegistry(REGISTRY_PATH)
    
    # Select only two parameters to keep the test fast
    runner = ScenarioRunner(inputs, registry)
    # Mock registry list to only return iron ore price and discount rate
    registry._parameters = {
        k: v for k, v in registry._parameters.items()
        if k in ("price_iron_ore", "discount_rate")
    }
    
    oat_results = runner.run_oat_sensitivity()
    
    # 1 base + 2 parameters * 2 variations = 5 results
    assert len(oat_results) == 5
    
    # Check that OAT results have solver status 0 (optimal)
    for r in oat_results:
        assert r["solver_status"] == 0
        assert r["objective"] > 0.0
        assert "CO2" in r
        assert "technology_mix" in r
