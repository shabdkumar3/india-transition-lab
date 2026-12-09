"""
Tests for the M1 interface and Wright's Law trajectory helper.
"""

from __future__ import annotations

import pytest

from steel_model.ml import (
    CAPEX_ELEC_0_USD_KWE,
    M1Output,
    M1Provenance,
    M1Segment,
    m1_trajectory,
)


def test_m1_trajectory_helpers():
    """Verify that Wright's law trajectory scaling is correct."""
    b_elec = 0.32
    lr = 1.0 - 2.0 ** (-b_elec)

    # 1. Base cost at cumcap_t = cumcap_0
    assert m1_trajectory(1.0, 1.0, b_elec) == CAPEX_ELEC_0_USD_KWE

    # 2. Doubling capacity reduces cost by exactly LR
    doubled = m1_trajectory(2.0, 1.0, b_elec)
    assert doubled == pytest.approx(CAPEX_ELEC_0_USD_KWE * (1.0 - lr))

    # 3. Monotonic decrease
    assert m1_trajectory(10.0, 1.0, b_elec) < doubled


def test_m1_trajectory_error_handling():
    """Verify trajectory constraints on capacity and exponents."""
    with pytest.raises(ValueError, match="cumcap_0 must be > 0"):
        m1_trajectory(cumcap_t=2.0, cumcap_0=0.0, b_elec=0.30)

    with pytest.raises(ValueError, match="cumcap_t must be > 0"):
        m1_trajectory(cumcap_t=-1.0, cumcap_0=1.0, b_elec=0.30)

    with pytest.raises(ValueError, match="b_elec must be > 0"):
        m1_trajectory(cumcap_t=2.0, cumcap_0=1.0, b_elec=-0.1)


def test_m1_output_provenance():
    """Verify that the M1 output provenance label is restricted to approved enum."""
    out = M1Output(
        b_elec=0.25,
        LR_elec=1.0 - 2.0 ** (-0.25),
        uncertainty_interval=(0.15, 0.35),
        provenance=M1Provenance.GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO,
        source_ids=["IRENA"],
        n_observations=18,
        time_span="2010-2020",
        segment=M1Segment.ALKALINE,
    )
    assert out.provenance == M1Provenance.GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO
