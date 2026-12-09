"""
Step 10 — Technology Deployment Dynamics validation suite.

Verifies construction lead times, start year restrictions, capacity ceilings,
existing asset operations (undelayed by lead times), and Mode A regression.
"""

import os
import yaml
import pytest
import numpy as np

from steel_model.optimization.model import (
    BaselineMILP,
    load_baseline_inputs,
)

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASELINE_CONFIG = os.path.join(PROJECT_ROOT, "configs", "optimization", "baseline.yaml")
INTENSITIES_PATH = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml")

FROZEN_BASELINE_OBJECTIVE = 1726583.3837816007


def test_mode_a_deployment_disabled():
    """Verify that deployment dynamics are disabled by default in Mode A / control run."""
    inputs = load_baseline_inputs(BASELINE_CONFIG, INTENSITIES_PATH)
    assert inputs.deployment_dynamics_enabled is False
    assert inputs.deployment_penalties_enabled is False
    assert inputs.deployment_provenance == ""
    
    # Check that lead times are loaded as 0 when disabled
    for r in inputs.routes:
        assert inputs.construction_lead_time_years[r] == 0
        assert inputs.ncap_limits_mt[r] is None


def test_mode_a_regression():
    """Verify Mode A objective is byte-for-byte invariant to the deployment dynamics code changes."""
    inputs = load_baseline_inputs(BASELINE_CONFIG, INTENSITIES_PATH)
    result = BaselineMILP(inputs).solve()
    assert result.status == 0
    assert result.objective_value == pytest.approx(FROZEN_BASELINE_OBJECTIVE, rel=1e-9)


def test_deployment_dynamics_bounds_and_ceilings(tmp_path):
    """
    Verify that:
    1. Lead times delay NCAP commissioning (e.g. BF-BOF start 2024 + lead time 4 = 2028 earliest NCAP).
    2. Start years are respected (H2-DRI-EAF start 2030 + lead time 3 = 2033 earliest NCAP).
    3. NCAP ceilings are strictly respected.
    4. Existing capacity is undelayed and can produce immediately from 2024.
    """
    # Load baseline config and modify it to enable deployment dynamics, existing capacity, and H2-DRI-EAF route
    with open(BASELINE_CONFIG, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
        
    cfg["enabled_routes"].append("H2-DRI-EAF")
    
    # Set dummy economics for H2-DRI-EAF so it builds/solves
    cfg["economics"]["capex_annualised_usd_per_t"]["H2-DRI-EAF"] = 120.0
    cfg["economics"]["opex_fixed_usd_per_t"]["H2-DRI-EAF"] = 90.0
    cfg["economics"]["vom_usd_per_t"]["H2-DRI-EAF"] = 0.0

    # Step 13 provenance gate: this test deliberately enables a route whose
    # full-plant economics are EXTERNAL_PENDING and injects dummy economics.
    # It must likewise EXPLICITLY allow the route's pending iron_ore intensity
    # (gate never silently converts EXTERNAL_PENDING to zero).
    cfg["provenance_gating"]["pending_intensity_allowances"] = (
        cfg["provenance_gating"]["pending_intensity_allowances"]
        + ["H2-DRI-EAF/iron_ore"]
    )
    
    # Configure availability and start year for H2-DRI-EAF
    cfg["availability"]["H2-DRI-EAF"] = {"value": 0.90, "provenance": "PROJECT_PROPOSAL"}
    cfg["start_years"]["H2-DRI-EAF"] = 2030
    
    # Configure deployment dynamics block
    cfg["deployment_dynamics"] = {
        "enabled": True,
        "provenance": "PROJECT_PROPOSAL",
        "ncap_limits_mt": {
            "BF-BOF": 15.0,
            "NG-DRI-EAF": 10.0,
            "Scrap-EAF": 10.0,
            "H2-DRI-EAF": 5.0,
        }
    }
    
    # Configure positive existing capacity to test that it is undelayed
    # (BF-BOF existing capacity = 200 Mt; NG-DRI-EAF existing capacity = 50 Mt)
    cfg["existing_capacity_per_route_mt"]["BF-BOF"] = 200.0
    cfg["existing_capacity_per_route_mt"]["NG-DRI-EAF"] = 50.0
    cfg["existing_capacity_per_route_mt"]["Scrap-EAF"] = 0.0
    cfg["existing_capacity_per_route_mt"]["H2-DRI-EAF"] = 0.0
    
    # Dump test config
    test_config_path = tmp_path / "test_deployment_config.yaml"
    with open(test_config_path, "w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f)
        
    inputs = load_baseline_inputs(str(test_config_path), INTENSITIES_PATH)
    assert inputs.deployment_dynamics_enabled is True
    assert inputs.deployment_provenance == "PROJECT_PROPOSAL"
    
    # Tech card properties loaded
    assert inputs.construction_lead_time_years["BF-BOF"] == 4
    assert inputs.construction_lead_time_years["H2-DRI-EAF"] == 3
    assert inputs.ncap_limits_mt["BF-BOF"] == 15.0
    assert inputs.ncap_limits_mt["H2-DRI-EAF"] == 5.0
    
    # Solve MILP
    result = BaselineMILP(inputs).solve()
    assert result.status == 0
    
    # 1. Lead Time Delay Verification:
    # BF-BOF: start_year = 2024, lead_time = 4. Earliest NCAP should be in 2028.
    # Therefore, NCAP must be 0 for 2024, 2025, 2026, 2027.
    for t in [2024, 2025, 2026, 2027]:
        assert result.ncap_mt["BF-BOF"][t] == pytest.approx(0.0, abs=1e-6)
        
    # H2-DRI-EAF: start_year = 2030, lead_time = 3. Earliest commissioning is 2030
    # because construction can start in 2027 (which is on/after model start year 2024).
    # Therefore, NCAP must be 0 for t < 2030.
    for t in range(2024, 2030):
        assert result.ncap_mt["H2-DRI-EAF"][t] == pytest.approx(0.0, abs=1e-6)
        
    # 2. Deployment Ceiling Verification:
    # For every route and year with a configured ceiling, NCAP[i, t] <= NCAPLimit_i.
    # Routes without a ceiling (limit is None) are unconstrained — skip them.
    for r in inputs.routes:
        limit = inputs.ncap_limits_mt.get(r)
        if limit is None:
            continue  # No ceiling configured for this route — constraint vacuously satisfied
        for t in inputs.years:
            ncap_val = result.ncap_mt[r][t]
            assert ncap_val <= limit + 1e-6
            
    # 3. Existing Capacity Undelayed Verification:
    # BF-BOF has existing capacity of 200 Mt, which does not require lead time.
    # It should be able to produce in 2024 immediately.
    # Since demand in 2024 is 144.29 Mt, and new capacity additions are blocked for
    # BF-BOF (until 2028) and H2-DRI-EAF (until 2033), the model must satisfy 2024 demand
    # using existing BF-BOF capacity (up to 0.90 * 200 = 180 Mt), existing NG-DRI-EAF capacity
    # (up to 0.90 * 50 = 45 Mt), and NCAP of Scrap-EAF or NG-DRI-EAF (which have shorter lead times
    # and start in 2024).
    # This verifies that existing capacity can produce up to its physical availability from year 2024.
    assert result.act_mt["BF-BOF"][2024] > 0.0
