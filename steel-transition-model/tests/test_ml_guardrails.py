"""
M1 guardrail tests (Step 7B) — specification/configuration level ONLY.

These tests enforce the M1 interface contract WITHOUT training or fitting:
  1. M1 cannot be enabled in Mode A.
  2. M1 output schema rejects technology-mix / production / capacity fields.
  3. M1 output schema round-trips a valid record.
  4. b_elec carries the mandatory provenance label.
  5. uncertainty fields exist, are ordered, and contain b_elec.
  6. exogenous electrolyser cost curve + M1 is blocked (no double counting).
"""

import pytest
from pydantic import ValidationError

from steel_model.ml.m1_spec import (
    CAPEX_ELEC_0_USD_KWE,
    M1Output,
    M1Provenance,
    M1Segment,
    m1_trajectory,
)
from steel_model.schema.config import ModelConfig, ModelMode, ScenarioConfig

VALID_SOURCE_IDS = ["IRENA", "IEA-GHR", "DOE-H2", "Schmidt-2017", "David-2024"]


def _valid_m1_output(**overrides):
    defaults = dict(
        b_elec=0.30,
        LR_elec=1.0 - 2.0 ** (-0.30),
        uncertainty_interval=(0.20, 0.42),
        source_ids=VALID_SOURCE_IDS,
        n_observations=22,
        time_span="2000-2024",
        segment=M1Segment.ALKALINE,
        validation_metrics={"walk_forward_rmse_log": 0.11, "r2": 0.86},
    )
    defaults.update(overrides)
    return M1Output(**defaults)


# ──────────────────────────────────────────────────────────────────────────────
# 1. M1 cannot run in Mode A
# ──────────────────────────────────────────────────────────────────────────────


def test_m1_blocked_in_mode_a():
    """Mode A + M1 electrolyser learning must raise ValidationError."""
    with pytest.raises(ValidationError):
        ModelConfig(
            mode=ModelMode.MODE_A,
            scenario=ScenarioConfig(
                scenario_name="CPS",
                use_m1_electrolyser_learning=True,
            ),
        )


def test_m1_allowed_in_mode_b_with_learning_loop():
    """Mode B may enable M1 electrolyser learning, but only alongside the
    outer sequential learning loop that consumes b_elec."""
    config = ModelConfig(
        mode=ModelMode.MODE_B,
        scenario=ScenarioConfig(
            scenario_name="NZS",
            use_m1_electrolyser_learning=True,
            use_endogenous_learning=True,
        ),
    )
    assert config.scenario.use_m1_electrolyser_learning is True
    assert config.scenario.use_endogenous_learning is True


def test_m1_requires_learning_loop():
    """M1 without the endogenous learning loop is an incoherent state and
    must raise (b_elec would be produced but unconsumed)."""
    with pytest.raises(ValidationError):
        ModelConfig(
            mode=ModelMode.MODE_B,
            scenario=ScenarioConfig(
                scenario_name="CPS",
                use_m1_electrolyser_learning=True,
            ),
        )


# ──────────────────────────────────────────────────────────────────────────────
# 2. M1 cannot output technology mix / production / capacity
# ──────────────────────────────────────────────────────────────────────────────


def test_m1_output_rejects_technology_mix_fields():
    """extra='forbid' must reject decision-variable-like fields outright."""
    with pytest.raises(ValidationError):
        _valid_m1_output(act_mt=100.0)  # type: ignore[call-arg]


def test_m1_output_rejects_technology_share():
    with pytest.raises(ValidationError):
        _valid_m1_output(technology_share_h2dri=0.5)  # type: ignore[call-arg]


def test_m1_output_rejects_production_and_capacity():
    with pytest.raises(ValidationError):
        _valid_m1_output(production_mt=50.0, capacity_mt=60.0)  # type: ignore[call-arg]


# ──────────────────────────────────────────────────────────────────────────────
# 3. M1 output schema correctness
# ──────────────────────────────────────────────────────────────────────────────


def test_m1_output_schema_correct():
    """A valid M1Output round-trips with expected values."""
    out = _valid_m1_output()
    assert out.b_elec == pytest.approx(0.30)
    assert out.LR_elec == pytest.approx(1.0 - 2.0 ** (-0.30))
    assert out.mode == "MODE_B"
    assert out.model_form == "OLS log-log (Wright's law)"
    assert out.currency_basis == "2019 USD"


def test_m1_output_lr_consistency_enforced():
    """LR_elec that does not equal 1 - 2^(-b_elec) must be rejected."""
    with pytest.raises(ValidationError):
        _valid_m1_output(b_elec=0.30, LR_elec=0.50)


def test_m1_output_b_elec_positive_bound_enforced():
    """b_elec must be > 0 (the gt=0.0 field bound is genuinely exercised here)."""
    with pytest.raises(ValidationError):
        _valid_m1_output(b_elec=-0.30, LR_elec=1.0 - 2.0 ** 0.30)


def test_m1_output_lr_consistency_vs_bounds():
    """LR is bound to b via LR=1-2^(-b); LR in (0,1) is implied by b>0 and is
    not an independent degree of freedom — inconsistency is rejected by the
    LR-consistency validator (test_m1_output_lr_consistency_enforced)."""
    with pytest.raises(ValidationError):
        _valid_m1_output(b_elec=0.05, LR_elec=0.9999, uncertainty_interval=(0.02, 0.08))


def test_m1_output_mode_must_be_b():
    """M1 output mode is locked to MODE_B."""
    with pytest.raises(ValidationError):
        _valid_m1_output(mode="MODE_A")


# ──────────────────────────────────────────────────────────────────────────────
# 4. b_elec carries provenance
# ──────────────────────────────────────────────────────────────────────────────


def test_m1_output_provenance_required_and_correct():
    """Provenance defaults to the mandatory global-estimate label."""
    out = _valid_m1_output()
    assert out.provenance == M1Provenance.GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO
    assert out.provenance.value == "GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO"


def test_m1_output_invalid_provenance_rejected():
    """An arbitrary provenance value (e.g. 'Indian learning rate') is rejected."""
    with pytest.raises(ValidationError):
        _valid_m1_output(provenance="INDIAN_LEARNING_RATE")  # type: ignore[call-arg]


# ──────────────────────────────────────────────────────────────────────────────
# 5. uncertainty fields exist and contain b_elec
# ──────────────────────────────────────────────────────────────────────────────


def test_m1_output_uncertainty_fields_present_and_contain_b():
    out = _valid_m1_output()
    lo, hi = out.uncertainty_interval
    assert lo < out.b_elec < hi
    assert lo > 0.0


def test_m1_output_uncertainty_must_contain_b():
    with pytest.raises(ValidationError):
        _valid_m1_output(uncertainty_interval=(0.02, 0.10))  # b=0.30 outside


# ──────────────────────────────────────────────────────────────────────────────
# 6. exogenous-vs-endogenous electrolyser learning conflict is blocked
# ──────────────────────────────────────────────────────────────────────────────


def test_m1_exo_endogenous_conflict_blocked():
    """M1 + exogenous electrolyser cost curve together must raise, isolated
    from the requires-learning-loop gate (learning loop is enabled here)."""
    with pytest.raises(ValidationError):
        ModelConfig(
            mode=ModelMode.MODE_B,
            scenario=ScenarioConfig(
                scenario_name="CPS",
                use_m1_electrolyser_learning=True,
                use_endogenous_learning=True,
                use_exogenous_electrolyser_cost_curve=True,
            ),
        )


def test_exogenous_curve_blocked_in_mode_a():
    """Mode A is the frozen cross-section benchmark; an exogenous electrolyser
    cost trajectory would silently alter the 452 USD/kWe (2019) basis."""
    with pytest.raises(ValidationError):
        ModelConfig(
            mode=ModelMode.MODE_A,
            scenario=ScenarioConfig(
                scenario_name="CPS",
                use_exogenous_electrolyser_cost_curve=True,
            ),
        )


def test_exogenous_curve_alone_allowed():
    """Exogenous curve alone is permitted in Mode B (BASE structure)."""
    config = ModelConfig(
        mode=ModelMode.MODE_B,
        scenario=ScenarioConfig(
            scenario_name="CPS",
            use_exogenous_electrolyser_cost_curve=True,
        ),
    )
    assert config.scenario.use_exogenous_electrolyser_cost_curve is True


# ──────────────────────────────────────────────────────────────────────────────
# Trajectory helper sanity (no training — pure math)
# ──────────────────────────────────────────────────────────────────────────────


def test_m1_trajectory_math():
    """CAPEX_elec,t = CAPEX_0 * (CumCap_t/CumCap_0)^(-b); doubling halves cost by (1-LR)."""
    capex_after_doubling = m1_trajectory(cumcap_t=2.0, cumcap_0=1.0, b_elec=0.30)
    assert capex_after_doubling == pytest.approx(CAPEX_ELEC_0_USD_KWE * (2.0 ** (-0.30)))
    lr = 1.0 - 2.0 ** (-0.30)
    assert capex_after_doubling == pytest.approx(CAPEX_ELEC_0_USD_KWE * (1.0 - lr))


def test_m1_trajectory_rejects_nonpositive_capacity():
    with pytest.raises(ValueError):
        m1_trajectory(cumcap_t=0.0, cumcap_0=1.0, b_elec=0.30)
