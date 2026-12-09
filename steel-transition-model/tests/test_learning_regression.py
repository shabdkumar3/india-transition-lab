import os
import yaml
import pytest
from steel_model.optimization.model import BaselineMILP, load_baseline_inputs

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASELINE_CONFIG = os.path.join(PROJECT_ROOT, "configs", "optimization", "baseline.yaml")
INTENSITIES_PATH = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml")
FROZEN_BASELINE_OBJECTIVE = 1726583.3837816007

def test_learning_disabled_regression():
    """Verify that when learning is disabled, the model reproduces the frozen baseline objective exactly."""
    inputs = load_baseline_inputs(BASELINE_CONFIG, INTENSITIES_PATH)
    assert inputs.endogenous_learning_enabled is False
    
    result = BaselineMILP(inputs).solve()
    assert result.status == 0
    assert result.objective_value == pytest.approx(FROZEN_BASELINE_OBJECTIVE, rel=1e-9)

def test_mode_a_learning_disabled_by_default():
    """Verify that in Mode A, endogenous learning is disabled by default and doesn't run the loop."""
    inputs = load_baseline_inputs(BASELINE_CONFIG, INTENSITIES_PATH)
    assert inputs.endogenous_learning_enabled is False
    
    result = BaselineMILP(inputs).solve()
    assert result.learning_history is None
