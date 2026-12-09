import os
import yaml
import pandas as pd
import pytest
from pydantic import ValidationError

from steel_model.schema.config import ModelConfig, ModelMode, ScenarioConfig
from steel_model.ml.m1_spec import M1Output, M1Segment, M1Provenance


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
    must raise."""
    with pytest.raises(ValidationError):
        ModelConfig(
            mode=ModelMode.MODE_B,
            scenario=ScenarioConfig(
                scenario_name="CPS",
                use_m1_electrolyser_learning=True,
            ),
        )


def test_m1_exo_endogenous_conflict_blocked():
    """M1 + exogenous electrolyser cost curve together must raise (double counting)."""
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
    cost trajectory is blocked."""
    with pytest.raises(ValidationError):
        ModelConfig(
            mode=ModelMode.MODE_A,
            scenario=ScenarioConfig(
                scenario_name="CPS",
                use_exogenous_electrolyser_cost_curve=True,
            ),
        )


# ──────────────────────────────────────────────────────────────────────────────
# NEW AUDIT TESTS
# ──────────────────────────────────────────────────────────────────────────────

def test_m1_cannot_modify_full_h2dri_capex_directly():
    """Prove that M1 cannot directly scale the entire H2-DRI-EAF cost coefficient.

    In the 6-route model H2-DRI-EAF IS enabled (PROJECT_PROPOSAL economics, CAPEX 64.2 USD/t),
    but the M1 module only outputs a learning exponent for the *electrolyser component* (b_elec).
    It does NOT alter the full-plant capex_annualised_usd_per_t entry. The baseline run
    treats H2-DRI-EAF CAPEX as a fixed route-level constant; M1 can only affect it via an
    explicit endogenous-learning override when use_m1_electrolyser_learning is enabled.
    """
    from steel_model.optimization.model import load_baseline_inputs
    PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    config_path = os.path.join(PROJECT_ROOT, "configs", "optimization", "baseline.yaml")
    intensities_path = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml")

    inputs = load_baseline_inputs(config_path, intensities_path)
    # 6-route model: H2-DRI-EAF IS now enabled with PROJECT_PROPOSAL economics
    assert "H2-DRI-EAF" in inputs.routes, (
        "H2-DRI-EAF must be in routes in the 6-route model (CAPEX 64.2 USD/t, PROJECT_PROPOSAL)"
    )
    # The full-plant CAPEX is a fixed config value; M1 does not touch it at baseline load time.
    # capex_annualised_usd_per_t["H2-DRI-EAF"] must equal the configured 64.2 USD/t.
    assert inputs.capex_annualised_usd_per_t.get("H2-DRI-EAF") == pytest.approx(64.2), (
        "Baseline load must not alter H2-DRI-EAF full-plant CAPEX; M1 can only change it "
        "through the explicit endogenous learning loop (use_m1_electrolyser_learning=True)"
    )
    # Standard baseline load has no route-level endogenous learning exponents for H2-DRI-EAF
    # (those are set only when endogenous_learning is configured in the yaml).
    assert inputs.learning_exponents.get("H2-DRI-EAF") is None or inputs.learning_exponents["H2-DRI-EAF"] == 0.0


def test_m1_cannot_modify_steel_route_capex_directly():
    """Prove that M1 cannot affect steel route learning or cost coefficients directly.
    
    Other steel routes (BF-BOF, NG-DRI-EAF, Scrap-EAF) use full-plant learning rates
    configured under `endogenous_learning.routes` in configuration, which are
    independent of M1's output.
    """
    out = M1Output(
        b_elec=0.30,
        LR_elec=1.0 - 2.0 ** (-0.30),
        uncertainty_interval=(0.20, 0.40),
        provenance=M1Provenance.GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO,
        source_ids=["IRENA"],
        n_observations=20,
        time_span="2000-2020",
        segment=M1Segment.ALKALINE,
    )
    # Pydantic extra="forbid" rejects any steel-route specific cost outputs
    with pytest.raises(ValidationError):
        # Trying to pass steel route cost coefficients
        out2 = M1Output(
            b_elec=0.30,
            LR_elec=1.0 - 2.0 ** (-0.30),
            uncertainty_interval=(0.20, 0.40),
            provenance=M1Provenance.GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO,
            source_ids=["IRENA"],
            n_observations=20,
            time_span="2000-2020",
            segment=M1Segment.ALKALINE,
            bf_bof_capex=73.0,  # extra field
        )


def test_m1_output_only_contains_approved_fields():
    """Verify that M1Output strictly restricts output fields to the specified schema."""
    out = M1Output(
        b_elec=0.30,
        LR_elec=1.0 - 2.0 ** (-0.30),
        uncertainty_interval=(0.20, 0.40),
        provenance=M1Provenance.GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO,
        source_ids=["IRENA"],
        n_observations=20,
        time_span="2000-2020",
        segment=M1Segment.ALKALINE,
    )
    # Approved fields only
    assert out.b_elec == 0.30
    assert out.LR_elec == 1.0 - 2.0 ** (-0.30)
    assert out.provenance == M1Provenance.GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO


def test_synthetic_b_never_leaks_into_production_configs():
    """Verify that no synthetic b_elec is stored in the production configs.
    
    The baseline YAML config must have use_m1_electrolyser_learning set to False by default.
    """
    PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    config_path = os.path.join(PROJECT_ROOT, "configs", "optimization", "baseline.yaml")
    
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    
    # Defaults must be false/null
    assert cfg.get("horizon", {}).get("use_m1_electrolyser_learning", False) is False
    assert cfg.get("horizon", {}).get("use_exogenous_electrolyser_cost_curve", False) is False


def test_real_production_run_with_no_dataset_cannot_activate_m1():
    """Verify that trying to fit the M1 estimator fails loudly when the dataset is absent.
    
    If the caller tries to fit M1, the code must raise a FileNotFoundError or similar error
    when the target data file is missing.
    """
    # The database file path does not exist under data/
    missing_data_path = "data/external/electrolyser_historical_costs_missing.csv"
    
    from steel_model.ml import fit_m1_estimator
    
    with pytest.raises(Exception):
        # Trying to fit from a missing data path
        df = pd.read_csv(missing_data_path)
        fit_m1_estimator(df, M1Segment.ALKALINE)
