"""
Tests for the M1 electrolyser capital-cost learning estimator.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from steel_model.ml import M1Segment, fit_m1_estimator


def _generate_synthetic_dataset(
    b_true: float = 0.30,
    n_obs: int = 20,
    noise_std: float = 0.02,
    tech: str = "alkaline",
) -> pd.DataFrame:
    seed_offset = 1 if tech == "pem" else 0
    np.random.seed(42 + seed_offset)
    years = list(range(2005, 2005 + n_obs))
    # Cumulative capacity growing from 0.2 GW to 20.0 GW
    cum_cap = np.geomspace(0.2, 20.0, n_obs)
    # Cost following Wright's Law with noise
    base_cost = 452.0
    cost = base_cost * (cum_cap / cum_cap[0]) ** (-b_true) * np.exp(np.random.normal(0, noise_std, n_obs))

    return pd.DataFrame({
        "year": years,
        "technology_type": [tech] * n_obs,
        "cost_usd_per_kwe": cost,
        "cumulative_capacity_gw": cum_cap,
        "source_id": ["synthetic_source"] * n_obs,
    })


def test_estimator_recovers_exponent():
    """Verify that OLS fit on synthetic data recovers the true exponent approximately."""
    b_true = 0.30
    df = _generate_synthetic_dataset(b_true=b_true, n_obs=22, noise_std=0.01)

    out = fit_m1_estimator(df, M1Segment.ALKALINE)

    # Check close estimation
    assert out.b_elec == pytest.approx(b_true, abs=0.05)
    # Check uncertainty interval contains true value
    lo, hi = out.uncertainty_interval
    assert lo <= b_true <= hi
    assert out.LR_elec == pytest.approx(1.0 - 2.0 ** (-out.b_elec))
    assert out.n_observations == 22
    assert out.time_span == "2005-2026"
    assert out.segment == M1Segment.ALKALINE
    assert out.validation_metrics["r2"] > 0.90


def test_estimator_pooled_with_indicator():
    """Verify pooled OLS estimation with a technology indicator."""
    b_true = 0.25
    df_alk = _generate_synthetic_dataset(b_true=b_true, n_obs=18, noise_std=0.01, tech="alkaline")
    # PEM costs are 1.5x higher but share the same learning rate
    df_pem = _generate_synthetic_dataset(b_true=b_true, n_obs=18, noise_std=0.01, tech="pem")
    df_pem["cost_usd_per_kwe"] *= 1.5

    df = pd.concat([df_alk, df_pem], ignore_index=True)

    out = fit_m1_estimator(df, M1Segment.POOLED_WITH_INDICATOR)

    assert out.b_elec == pytest.approx(b_true, abs=0.05)
    lo, hi = out.uncertainty_interval
    assert lo <= b_true <= hi
    assert out.segment == M1Segment.POOLED_WITH_INDICATOR
    assert out.n_observations == 36


def test_estimator_insufficient_sample_size():
    """Verify that fitting fails if sample size is under the 15-observation gate."""
    df = _generate_synthetic_dataset(n_obs=12)
    with pytest.raises(ValueError, match="Insufficient observations"):
        fit_m1_estimator(df, M1Segment.ALKALINE)


def test_estimator_insufficient_time_span():
    """Verify that fitting fails if time span is under the 10-year gate."""
    df = _generate_synthetic_dataset(n_obs=16)
    # Condense years to 5 years
    df["year"] = [2020 + (i % 5) for i in range(16)]
    with pytest.raises(ValueError, match="Insufficient time span"):
        fit_m1_estimator(df, M1Segment.ALKALINE)
