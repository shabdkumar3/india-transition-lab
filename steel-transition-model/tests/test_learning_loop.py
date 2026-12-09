import os
import yaml
import pytest
from steel_model.optimization.model import BaselineMILP, load_baseline_inputs
from steel_model.schema.config import ModelConfig

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASELINE_CONFIG = os.path.join(PROJECT_ROOT, "configs", "optimization", "baseline.yaml")
INTENSITIES_PATH = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml")

def test_zero_learning(tmp_path):
    """Verify that enabling learning with 0.0 learning rate has no impact and runs 1 iteration."""
    with open(BASELINE_CONFIG, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
        
    cfg["endogenous_learning"] = {
        "enabled": True,
        "provenance": "PROJECT_PROPOSAL",
        "tolerance": 0.001,
        "max_iterations": 20,
        "routes": {
            "Scrap-EAF": {
                "learning_rate": 0.0,
                "initial_cumulative_capacity_mt": 10.0,
                "learning_scope": "full_plant",
                "provenance": "PROJECT_PROPOSAL",
            }
        }
    }
    
    test_config_path = tmp_path / "test_zero_learning.yaml"
    with open(test_config_path, "w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f)
        
    inputs = load_baseline_inputs(str(test_config_path), INTENSITIES_PATH)
    assert inputs.endogenous_learning_enabled is True
    
    result = BaselineMILP(inputs).solve()
    assert result.status == 0
    assert result.learning_history["converged"] is True
    assert result.learning_history["iteration_count"] == 1
    # Objective should be identical to baseline
    assert result.objective_value == pytest.approx(1726583.3837816007, rel=1e-9)

def test_endogenous_learning_convergence(tmp_path):
    """Verify learning convergence and declining CAPEX trajectories on deployment.

    In the 6-route model, BF-BOF is the cheapest bulk-production route (coking
    coal 0.89 t/t * $140 + CAPEX $73 + FOM $68 ~ $265/t, cheaper than Scrap-EAF
    at 1.08 t/t * $250 + $89 = $359/t). BF-BOF builds new capacity as existing
    plant retires, so endogenous learning on BF-BOF reduces its CAPEX over time.
    This test verifies the LEARNING MECHANISM works, not which route dominates.
    """
    with open(BASELINE_CONFIG, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    # In the 6-route model, Coal-DRI-IF is cheapest (~$319/t) and builds new capacity
    # as the existing 78 Mt fleet retires. Apply learning to Coal-DRI-IF which will
    # build replacement + growth capacity → cumulative grows → CAPEX declines.
    cfg["endogenous_learning"] = {
        "enabled": True,
        "provenance": "PROJECT_PROPOSAL",
        "tolerance": 0.01,
        "max_iterations": 20,
        "routes": {
            "Coal-DRI-IF": {
                "learning_rate": 0.15,
                "initial_cumulative_capacity_mt": 10.0,
                "learning_scope": "full_plant",
                "provenance": "PROJECT_PROPOSAL",
            }
        }
    }

    test_config_path = tmp_path / "test_learning_convergence.yaml"
    with open(test_config_path, "w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f)

    inputs = load_baseline_inputs(str(test_config_path), INTENSITIES_PATH)
    result = BaselineMILP(inputs).solve()

    assert result.status == 0
    history = result.learning_history
    assert history["converged"] is True
    assert len(history["convergence_history"]) >= 1

    # Check that CAPEX declines in final history compared to base for Coal-DRI-IF.
    # Coal-DRI-IF is the cheapest new-build route in the 6-route model and builds
    # replacement + growth capacity → learning drives CAPEX down over the horizon.
    final_capex = history["capex_history"][-1]["Coal-DRI-IF"]
    base_capex = inputs.capex_annualised_usd_per_t["Coal-DRI-IF"]

    # Since Coal-DRI-IF builds significant capacity, CAPEX at 2070 should be lower than base
    assert final_capex[2070] < base_capex

def test_endogenous_learning_non_convergence(tmp_path):
    """Verify that the model terminates and returns NOT_CONVERGED if iterations exceed limit."""
    with open(BASELINE_CONFIG, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
        
    # Use Coal-DRI-IF which builds new capacity in the 6-route model.
    # With tolerance=1e-15 and max_iterations=1, the first CAPEX update won't converge.
    cfg["endogenous_learning"] = {
        "enabled": True,
        "provenance": "PROJECT_PROPOSAL",
        # Tiny tolerance and 1 iteration to guarantee non-convergence
        "tolerance": 1e-15,
        "max_iterations": 1,
        "routes": {
            "Coal-DRI-IF": {
                "learning_rate": 0.20,
                "initial_cumulative_capacity_mt": 10.0,
                "learning_scope": "full_plant",
                "provenance": "PROJECT_PROPOSAL",
            }
        }
    }
    
    test_config_path = tmp_path / "test_non_convergence.yaml"
    with open(test_config_path, "w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f)
        
    inputs = load_baseline_inputs(str(test_config_path), INTENSITIES_PATH)
    result = BaselineMILP(inputs).solve()
    
    assert result.status == 3
    assert result.status_label == "not_converged"
    assert result.learning_history["converged"] is False

def test_negative_initial_capacity_fails(tmp_path):
    """Verify that a negative initial cumulative capacity raises a ValueError during loading."""
    with open(BASELINE_CONFIG, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
        
    cfg["endogenous_learning"] = {
        "enabled": True,
        "provenance": "PROJECT_PROPOSAL",
        "routes": {
            "Scrap-EAF": {
                "learning_rate": 0.10,
                "initial_cumulative_capacity_mt": -5.0,
            }
        }
    }
    
    test_config_path = tmp_path / "test_neg_capacity.yaml"
    with open(test_config_path, "w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f)
        
    with pytest.raises(ValueError, match="initial_cumulative_capacity_mt for Scrap-EAF must be > 0"):
        load_baseline_inputs(str(test_config_path), INTENSITIES_PATH)

def test_exogenous_endogenous_conflict():
    """Verify that schema rejects enabling both M1 learning and exogenous electrolyser cost curve."""
    raw_cfg = {
        "mode": "MODE_B",
        "scenario": {
            "scenario_name": "test",
            "demand_scenario": "baseline",
            "scrap_scenario": "baseline",
            "technology_subset": "all",
            "use_endogenous_learning": True,
            "use_dynamic_scrap": False,
            "use_deployment_dynamics": False,
            "use_m1_electrolyser_learning": True,
            "use_exogenous_electrolyser_cost_curve": True,
        }
    }
    with pytest.raises(ValueError, match="M1 electrolyser learning and the exogenous electrolyser cost curve are mutually exclusive"):
        ModelConfig(**raw_cfg)

def test_mode_a_learning_rejected():
    """Verify that Mode A rejects enabling endogenous learning."""
    raw_cfg = {
        "mode": "MODE_A",
        "scenario": {
            "scenario_name": "test",
            "demand_scenario": "baseline",
            "scrap_scenario": "baseline",
            "technology_subset": "all",
            "use_endogenous_learning": True,
            "use_dynamic_scrap": False,
            "use_deployment_dynamics": False,
            "use_m1_electrolyser_learning": False,
            "use_exogenous_electrolyser_cost_curve": False,
        }
    }
    with pytest.raises(ValueError, match="Mode A cannot enable endogenous learning"):
        ModelConfig(**raw_cfg)
