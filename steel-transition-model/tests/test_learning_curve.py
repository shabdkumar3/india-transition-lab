import pytest
import math
from steel_model.ml.m1_spec import m1_trajectory

def test_learning_exponent():
    # Verify b_elec to LR_elec conversion formula: LR = 1 - 2^(-b)
    # Test for various learning rates
    rates = [0.05, 0.10, 0.15, 0.20, 0.30]
    for lr in rates:
        b = -math.log2(1.0 - lr)
        expected_lr = 1.0 - 2.0 ** (-b)
        assert expected_lr == pytest.approx(lr)

def test_m1_trajectory_doubling():
    # If cumulative deployment doubles, cost should decrease by LR
    capex_0 = 452.0
    cumcap_0 = 10.0
    
    # 15% learning rate
    lr = 0.15
    b = -math.log2(1.0 - lr)
    
    # Check one doubling
    cumcap_1 = cumcap_0 * 2.0
    capex_1 = m1_trajectory(cumcap_1, cumcap_0, b, capex_0)
    assert capex_1 == pytest.approx(capex_0 * (1.0 - lr))
    
    # Check two doublings
    cumcap_2 = cumcap_0 * 4.0
    capex_2 = m1_trajectory(cumcap_2, cumcap_0, b, capex_0)
    assert capex_2 == pytest.approx(capex_0 * (1.0 - lr) ** 2)

def test_m1_trajectory_monotonicity():
    # Cost must not increase for higher cumulative deployment
    capex_0 = 100.0
    cumcap_0 = 1.0
    b = 0.2
    
    last_cost = capex_0
    for scale in [1.5, 2.0, 5.0, 10.0, 100.0]:
        cost = m1_trajectory(cumcap_0 * scale, cumcap_0, b, capex_0)
        assert cost < last_cost
        last_cost = cost

def test_m1_trajectory_zero_exponent():
    # If b = 0, cost remains base cost (no learning).
    # Since m1_trajectory requires b > 0 (by design), we check raising ValueError or handling inside model.
    # The MILP engine uses 0.0 exponent directly to skip learning, which we verify separately.
    with pytest.raises(ValueError, match="b_elec must be > 0"):
        m1_trajectory(2.0, 1.0, 0.0, 100.0)

def test_m1_trajectory_zero_safeguards():
    # If cumulative capacity is 0 or negative, m1_trajectory must raise a ValueError.
    b = 0.2
    with pytest.raises(ValueError, match="cumcap_0 must be > 0"):
        m1_trajectory(10.0, 0.0, b, 100.0)
        
    with pytest.raises(ValueError, match="cumcap_0 must be > 0"):
        m1_trajectory(10.0, -1.0, b, 100.0)
        
    with pytest.raises(ValueError, match="cumcap_t must be > 0"):
        m1_trajectory(0.0, 10.0, b, 100.0)
        
    with pytest.raises(ValueError, match="cumcap_t must be > 0"):
        m1_trajectory(-5.0, 10.0, b, 100.0)
