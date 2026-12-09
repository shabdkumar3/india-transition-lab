"""
Step 8 — Real steel baseline MILP validation.

Runs the economics-available route subset (BF-BOF, NG-DRI-EAF, Scrap-EAF)
against the frozen control configuration and validates every invariant in
Step 8 §20: demand balance, capacity balance, non-negativity, start years,
availability, objective, resource accounting, emissions accounting,
disabled-route diagnostics, no production/capacity confusion, gas-price
conversion, discount-rate provenance, M1 disabled, dynamic scrap disabled.
"""

import os

import pytest
import yaml

from steel_model.optimization.model import (
    ALL_ROUTES,
    BaselineMILP,
    derive_annual_demand,
    load_baseline_inputs,
)

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_PATH = os.path.join(PROJECT_ROOT, "configs", "optimization", "baseline.yaml")
INTENSITIES_PATH = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml")

# All 6 routes now have best-available economics and are enabled.
DISABLED: list[str] = []
ENABLED = ["BF-BOF", "Coal-DRI-EAF", "Coal-DRI-IF", "NG-DRI-EAF", "H2-DRI-EAF", "Scrap-EAF"]


@pytest.fixture(scope="module")
def inputs():
    return load_baseline_inputs(CONFIG_PATH, INTENSITIES_PATH)


@pytest.fixture(scope="module")
def result(inputs):
    return BaselineMILP(inputs).solve()


# ----------------------------------------------------------------------
# Loader / config integrity
# ----------------------------------------------------------------------

def test_baseline_config_loads(inputs):
    assert inputs.baseline_label == "Baseline MILP — economics-available route subset"
    assert set(inputs.routes) == set(ENABLED)


def test_baseline_demand_anchors_and_interpolation(inputs):
    assert inputs.demand_mt[2024] == pytest.approx(144.29, abs=1e-6)
    assert inputs.demand_mt[2050] == pytest.approx(624.00, abs=1e-6)
    assert inputs.demand_mt[2070] == pytest.approx(821.00, abs=1e-6)
    # 2050 is the midpoint-ish anchor; monotone increasing path
    prev = 0.0
    for t in inputs.years:
        assert inputs.demand_mt[t] >= prev - 1e-9
        prev = inputs.demand_mt[t]


def test_derive_annual_demand_piecewise_linear():
    anchors = {2024: 100.0, 2030: 200.0}
    out = derive_annual_demand(anchors, 2024, 2030)
    assert out[2024] == 100.0
    assert out[2030] == 200.0
    # 2027 is 3/6 of the way from 2024 to 2030
    assert out[2027] == pytest.approx(150.0, abs=1e-9)


# ----------------------------------------------------------------------
# Gas-price conversion (Step 8 §8, registry units retained)
# ----------------------------------------------------------------------

def test_gas_price_source_unit_retained(inputs):
    assert inputs.resource_price_source_unit["natural_gas"] == "USD/MBtu"
    assert inputs.resource_price_model_unit_name["natural_gas"] == "USD/GJ"
    assert "1.055" in inputs.resource_price_conversion_formula["natural_gas"]


def test_gas_price_conversion(inputs):
    # 6 USD/MBtu / 1.055 GJ/MBtu = 5.687... USD/GJ
    assert inputs.resource_price_model_unit["natural_gas"] == pytest.approx(6.0 / 1.055, abs=1e-9)


def test_gas_price_conversion_matches_registry_units():
    # cost per tonne NG-DRI = intensity 10.7 GJ/t x (6 USD/MBtu / 1.055)
    cost_per_t = 10.7 * (6.0 / 1.055)
    assert cost_per_t == pytest.approx(60.8530805687, abs=1e-6)


def test_non_gas_prices_are_identity(inputs):
    assert inputs.resource_price_model_unit["iron_ore"] == pytest.approx(80.0, abs=1e-9)
    assert inputs.resource_price_model_unit["scrap"] == pytest.approx(250.0, abs=1e-9)
    assert inputs.resource_price_model_unit["electricity_route"] == pytest.approx(45.0, abs=1e-9)


# ----------------------------------------------------------------------
# Discount-rate provenance
# ----------------------------------------------------------------------

def test_discount_rate_provenance(inputs):
    assert inputs.discount_rate == pytest.approx(0.08, abs=1e-9)
    assert inputs.discount_rate_provenance == "PROJECT_PROPOSAL"


def test_availability_provenance(inputs):
    assert inputs.availability_provenance == "PROJECT_PROPOSAL"
    for r in ENABLED:
        assert 0.0 < inputs.availability[r] <= 1.0


# ----------------------------------------------------------------------
# Solver / objective
# ----------------------------------------------------------------------

def test_baseline_solver_optimal(result):
    assert result.status == 0, f"not optimal: {result.status_label}: {result.message}"
    assert result.solver == "HiGHS (scipy.optimize.milp)"


def test_baseline_objective_positive(result):
    assert result.objective_value is not None
    assert result.objective_value > 0.0


def test_baseline_objective_discounted_positive(inputs, result):
    # With a positive discount rate, undiscounted cost exceeds discounted cost.
    undiscounted = 0.0
    discounted = 0.0
    for i in inputs.routes:
        for t in inputs.years:
            df = (1.0 + inputs.discount_rate) ** (-(t - inputs.start_year))
            undiscounted += inputs.capex_annualised_usd_per_t[i] * result.cap_mt[i][t]
            undiscounted += (inputs.opex_fixed_usd_per_t[i] + inputs.vom_usd_per_t[i]) * result.act_mt[i][t]
            discounted += df * (
                inputs.capex_annualised_usd_per_t[i] * result.cap_mt[i][t]
                + (inputs.opex_fixed_usd_per_t[i] + inputs.vom_usd_per_t[i]) * result.act_mt[i][t]
            )
    for r in inputs.resources:
        for t in inputs.years:
            df = (1.0 + inputs.discount_rate) ** (-(t - inputs.start_year))
            undiscounted += inputs.resource_price_model_unit[r] * result.res_use[r][t]
            discounted += df * inputs.resource_price_model_unit[r] * result.res_use[r][t]
    assert discounted < undiscounted
    assert result.objective_value == pytest.approx(discounted, rel=1e-6)


# ----------------------------------------------------------------------
# Demand balance
# ----------------------------------------------------------------------

def test_baseline_demand_balance(result, inputs):
    for t in inputs.years:
        total = sum(result.act_mt[i][t] for i in ENABLED)
        assert total == pytest.approx(inputs.demand_mt[t], abs=1e-4), f"year {t}"


# ----------------------------------------------------------------------
# Capacity balance: CAP = CumNCAP - CumRET (+ existing = 0)
# ----------------------------------------------------------------------

def test_baseline_capacity_balance(result, inputs):
    for i in ENABLED:
        # existing_capacity_per_route_mt seeds CAP at t=start_year
        existing = inputs.existing_capacity_per_route_mt.get(i, 0.0)
        cum_ncap = 0.0
        cum_ret = 0.0
        for t in inputs.years:
            cum_ncap += result.ncap_mt[i][t]
            cum_ret += result.ret_mt[i][t]
            expected = existing + cum_ncap - cum_ret
            assert result.cap_mt[i][t] == pytest.approx(expected, abs=1e-4), (
                f"{i} {t}: CAP {result.cap_mt[i][t]} vs {expected}"
            )


def test_baseline_retirement_limited_by_vintage(result, inputs):
    # CumRET[i,t] <= CumNCAP[i, t - lifetime]
    for i in ENABLED:
        cum_ret = 0.0
        cum_ncap_aged = 0.0
        for t in inputs.years:
            cum_ret += result.ret_mt[i][t]
            if t - inputs.lifetime_years >= inputs.start_year:
                cum_ncap_aged += result.ncap_mt[i][t - inputs.lifetime_years]
            assert cum_ret <= cum_ncap_aged + 1e-4


# ----------------------------------------------------------------------
# Non-negativity
# ----------------------------------------------------------------------

def test_baseline_non_negativity(result, inputs):
    for i in ENABLED:
        for t in inputs.years:
            assert result.ncap_mt[i][t] >= -1e-6
            assert result.cap_mt[i][t] >= -1e-6
            assert result.act_mt[i][t] >= -1e-6
            assert result.ret_mt[i][t] >= -1e-6
    for r in inputs.resources:
        for t in inputs.years:
            assert result.res_use[r][t] >= -1e-6
    for t in inputs.years:
        assert result.co2_total_mt[t] >= -1e-6


# ----------------------------------------------------------------------
# Start years
# ----------------------------------------------------------------------

def test_baseline_start_year_no_early_ncap(result, inputs):
    for i in ENABLED:
        sy = inputs.start_years[i]
        for t in inputs.years:
            if t < sy:
                assert result.ncap_mt[i][t] == pytest.approx(0.0, abs=1e-6)
                assert result.act_mt[i][t] == pytest.approx(0.0, abs=1e-6)


# ----------------------------------------------------------------------
# Availability: ACT <= avail * CAP
# ----------------------------------------------------------------------

def test_baseline_availability_holds(result, inputs):
    for i in ENABLED:
        for t in inputs.years:
            assert result.act_mt[i][t] <= 1e-6 + inputs.availability[i] * result.cap_mt[i][t]


# ----------------------------------------------------------------------
# Resource accounting: RES[r,t] = sum_i ACT[i,t] * intensity[i,r,t]
# ----------------------------------------------------------------------

def test_baseline_resource_accounting(result, inputs):
    for r in inputs.resources:
        for t in inputs.years:
            expected = sum(
                result.act_mt[i][t] * (inputs.resource_intensity.get((i, r), 0.0) or 0.0)
                for i in ENABLED
            )
            assert result.res_use[r][t] == pytest.approx(expected, abs=1e-4), (
                f"RES[{r}][{t}] {result.res_use[r][t]} vs {expected}"
            )


def test_baseline_gas_resource_use(inputs, result):
    # Only NG-DRI-EAF consumes natural gas at 10.7 GJ/t.
    for t in inputs.years:
        expected = result.act_mt["NG-DRI-EAF"][t] * 10.7
        assert result.res_use["natural_gas"][t] == pytest.approx(expected, abs=1e-4)


def test_baseline_electricity_use_separate(inputs, result):
    # electricity_route tracked separately from other resources.
    for t in inputs.years:
        expected = sum(
            result.act_mt[i][t] * (inputs.resource_intensity.get((i, "electricity_route"), 0.0) or 0.0)
            for i in ENABLED
        )
        assert result.res_use["electricity_route"][t] == pytest.approx(expected, abs=1e-4)


# ----------------------------------------------------------------------
# Emissions accounting: total = process + combustion (no double count)
# ----------------------------------------------------------------------

def test_baseline_emissions_accounting(result, inputs):
    em = result.emissions()
    for t in inputs.years:
        expected_total = sum(
            result.act_mt[i][t] * (inputs.process_emission[i] + inputs.combustion_emission[i])
            for i in ENABLED
        )
        assert em["total"][t] == pytest.approx(expected_total, abs=1e-4)
        assert em["total"][t] == pytest.approx(em["process"][t] + em["combustion"][t], abs=1e-4)


def test_baseline_emissions_separate_components(inputs, result):
    em = result.emissions()
    for i in ENABLED:
        for t in inputs.years:
            a = result.act_mt[i][t]
            assert em["process"][t] >= -1e-6
            assert em["combustion"][t] >= -1e-6
    # at least some emissions are tracked (demand is huge)
    assert em["total"][2070] > 0.0


# ----------------------------------------------------------------------
# Disabled-route diagnostics (Step 8 §2, §14, §19)
# ----------------------------------------------------------------------

def test_disabled_routes_flagged(result):
    for route in DISABLED:
        assert route in result.technology_status
        assert result.technology_status[route]["technology_enabled"] is False
        assert result.technology_status[route]["reason_disabled"] == "EXTERNAL_PENDING_FULL_PLANT_ECONOMICS"


def test_enabled_routes_flagged(result):
    for route in ENABLED:
        assert result.technology_status[route]["technology_enabled"] is True
        assert result.technology_status[route]["reason_disabled"] is None


def test_disabled_routes_zero_production(result, inputs):
    for route in DISABLED:
        for t in inputs.years:
            assert result.production_mt(route)[t] == pytest.approx(0.0, abs=1e-9)


def test_disabled_zero_is_data_limitation_not_cost_conclusion(result):
    # All 6 routes are now enabled with best-available economics.
    # H2-DRI-EAF has PROJECT_PROPOSAL economics and 0% share due to cost-competitiveness,
    # not a data absence. The interpretation must explain this without calling it "unattractive".
    joined = " ".join(result.interpretation).lower()
    # Project-proposal routes should be flagged as such
    assert "project_proposal" in joined or "proposal" in joined
    # The phrase is STRICTLY forbidden: low-share routes are never described
    # as economically unattractive (Step 8 §19).
    assert "economically unattractive" not in joined


def test_technology_status_covers_all_six_routes(result):
    assert set(result.technology_status.keys()) == set(ALL_ROUTES)


# ----------------------------------------------------------------------
# Existing capacity data limitation (Step 8 §3, §4)
# ----------------------------------------------------------------------

def test_existing_capacity_data_unavailable(result, inputs):
    assert inputs.existing_capacity_data_available is False
    assert result.existing_capacity_data_available is False
    assert result.technology_capacity_data == "unavailable"
    assert result.aggregate_capacity_context_mt == pytest.approx(200.333, abs=1e-9)


def test_existing_capacity_zero_is_documented(result):
    assert any("BASELINE DATA LIMITATION" in line for line in result.data_limitations)


def test_no_plf_capacity_derivation(inputs, result):
    # Capacity is a decision variable, NOT production/0.80.
    for t in inputs.years:
        d = inputs.demand_mt[t]
        cap_total = sum(result.cap_mt[i][t] for i in ENABLED)
        # If capacity were derived as production/0.80, it would equal 1.25*demand.
        # Availability is 0.90 here, so cap = demand/0.90 approx; assert distinct.
        assert abs(cap_total - d / 0.80) > 1e-3


# ----------------------------------------------------------------------
# No production/capacity confusion
# ----------------------------------------------------------------------

def test_production_and_capacity_are_distinct(result):
    for i in ENABLED:
        for t in result.years:
            act = result.act_mt[i][t]
            cap = result.cap_mt[i][t]
            # Where a route produces, ACT <= avail*CAP with avail < 1 -> CAP > ACT
            assert act <= cap + 1e-6


# ----------------------------------------------------------------------
# M1 / dynamic scrap / learning disabled (Step 8 §16, §22)
# ----------------------------------------------------------------------

def test_m1_disabled_in_baseline(inputs, result):
    assert inputs.m1_enabled is False
    assert inputs.endogenous_learning_enabled is False
    assert inputs.dynamic_scrap_enabled is False
    assert inputs.deployment_penalties_enabled is False
    assert result.objective_value is not None  # model still solves without them


def test_objective_excludes_learning_and_penalties():
    from steel_model.optimization.objective import build_objective
    from steel_model.optimization.variables import VariableIndex

    inputs = load_baseline_inputs(CONFIG_PATH, INTENSITIES_PATH)
    index = VariableIndex(inputs.routes, inputs.resources, inputs.years).build()
    _, meta = build_objective(index, inputs)
    excluded = " ".join(meta["excluded"]).lower()
    assert "m1" in excluded
    assert "learning" in excluded
    # "scrap" is no longer in excluded: dynamic scrap is a Mode-B module
    # and is disabled in baseline, but scrap price is included via resource costs.
    assert "penalt" in excluded


# ----------------------------------------------------------------------
# Interpretation rule (Step 8 §19)
# ----------------------------------------------------------------------

def test_baseline_label_present(result):
    assert set(result.routes) == set(ENABLED)
    assert len(result.routes) == len(ENABLED)


# ----------------------------------------------------------------------
# Step 8 final-polish regressions (review items 1-3)
# ----------------------------------------------------------------------

# --- 1. Gas-price conversion is CONFIGURATION-DRIVEN (review item 1) ---

def test_gas_conversion_is_config_driven(tmp_path):
    # The loader must apply the CONFIGURED conversion_factor / operation
    # verbatim — it must NEVER infer conversion from unit strings. Rewrite
    # the gas entry with factor 2.0 'divide': the loader must return
    # 6.0 / 2.0 = 3.0 regardless of the USD/MBtu -> USD/GJ labels.
    with open(CONFIG_PATH, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    cfg["resource_prices"]["natural_gas"]["conversion_factor"] = 2.0
    cfg["resource_prices"]["natural_gas"]["conversion_operation"] = "divide"
    p = tmp_path / "baseline_factor2.yaml"
    with open(p, "w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f)
    inputs = load_baseline_inputs(str(p), INTENSITIES_PATH)
    assert inputs.resource_price_model_unit["natural_gas"] == pytest.approx(3.0, abs=1e-9)
    assert inputs.resource_price_conversion_factor["natural_gas"] == pytest.approx(2.0)
    assert inputs.resource_price_conversion_operation["natural_gas"] == "divide"


def test_missing_conversion_metadata_fails_loudly(tmp_path):
    # A price entry WITHOUT explicit conversion metadata must raise: a
    # silent default (e.g. factor 1.0 multiply) could produce a wrong gas
    # price. This guards review item 1's requirement that the config
    # explicitly carry conversion_factor / conversion_operation.
    with open(CONFIG_PATH, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    del cfg["resource_prices"]["natural_gas"]["conversion_factor"]
    del cfg["resource_prices"]["natural_gas"]["conversion_operation"]
    p = tmp_path / "baseline_noconv.yaml"
    with open(p, "w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f)
    with pytest.raises(ValueError, match="conversion_factor"):
        load_baseline_inputs(str(p), INTENSITIES_PATH)


def test_missing_provenance_fails_loudly(tmp_path):
    # Provenance must come from the config record; a missing record must
    # fail loudly, never silently default to a hard-coded label (review
    # item 2).
    with open(CONFIG_PATH, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    del cfg["discount_rate"]["provenance"]
    del cfg["availability"]["BF-BOF"]["provenance"]
    del cfg["resource_prices"]["iron_ore"]["provenance"]
    p = tmp_path / "baseline_noprov.yaml"
    with open(p, "w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f)
    with pytest.raises(ValueError, match="provenance"):
        load_baseline_inputs(str(p), INTENSITIES_PATH)


def test_conversion_metadata_exposed(inputs):
    # Every price entry carries explicit conversion metadata in the inputs.
    assert inputs.resource_price_conversion_factor["natural_gas"] == pytest.approx(1.055)
    assert inputs.resource_price_conversion_operation["natural_gas"] == "divide"
    assert inputs.resource_price_conversion_factor["iron_ore"] == pytest.approx(1.0)
    assert inputs.resource_price_conversion_operation["iron_ore"] == "multiply"
    assert inputs.resource_price_conversion_factor["scrap"] == pytest.approx(1.0)
    assert inputs.resource_price_conversion_operation["scrap"] == "multiply"


# --- 2. Provenance read from config records (review item 2) ---

def test_discount_rate_provenance_from_config(tmp_path):
    # Provenance must come from the config record, never hard-coded. A
    # config carrying a different label must surface it verbatim.
    with open(CONFIG_PATH, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    cfg["discount_rate"]["provenance"] = "CONFIG_TEST_LABEL"
    p = tmp_path / "baseline_prov.yaml"
    with open(p, "w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f)
    inputs = load_baseline_inputs(str(p), INTENSITIES_PATH)
    assert inputs.discount_rate_provenance == "CONFIG_TEST_LABEL"


def test_availability_provenance_per_route_from_config(tmp_path):
    # Per-route availability provenance is read from the config records.
    with open(CONFIG_PATH, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    cfg["availability"]["BF-BOF"]["provenance"] = "CONFIG_TEST_ROUTE"
    p = tmp_path / "baseline_avail.yaml"
    with open(p, "w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f)
    inputs = load_baseline_inputs(str(p), INTENSITIES_PATH)
    assert inputs.availability_provenance_by_route["BF-BOF"] == "CONFIG_TEST_ROUTE"
    assert inputs.availability_provenance_by_route["Scrap-EAF"] == "PROJECT_PROPOSAL"


def test_result_retains_provenance(result, inputs):
    # Results carry the provenance through from the source records.
    assert result.discount_rate_provenance == inputs.discount_rate_provenance
    assert result.availability_provenance == inputs.availability_provenance
    assert result.availability_provenance_by_route == inputs.availability_provenance_by_route
    assert result.resource_price_provenance["natural_gas"] == "EXTERNAL"
    assert result.resource_price_provenance["iron_ore"] == "EXTERNAL"


# --- 3. PLF vs Availability separation (review item 3) ---

def test_availability_coefficient_is_configured_not_plf():
    # The physical-bound row in the constraint matrix must carry the
    # CONFIGURED availability (0.90) — never the 0.80 PLF investment-sizing
    # convention. If 0.80 leaked in as availability, this test fails.
    from steel_model.optimization.constraints import build_constraints
    from steel_model.optimization.variables import VariableIndex

    inputs = load_baseline_inputs(CONFIG_PATH, INTENSITIES_PATH)
    index = VariableIndex(inputs.routes, inputs.resources, inputs.years).build()
    a, lb, ub = build_constraints(index, inputs)
    act_col = index.idx("ACT", "BF-BOF", 2024)
    cap_col = index.idx("CAP", "BF-BOF", 2024)
    found = False
    for row in range(a.shape[0]):
        if a[row, act_col] == 1.0 and a[row, cap_col] != 0.0:
            assert a[row, cap_col] == pytest.approx(
                -inputs.availability["BF-BOF"], abs=1e-9
            )
            assert ub[row] == 0.0
            found = True
    assert found, "capacity-activity row for BF-BOF not found"
    # 0.80 (PLF) is an investment-sizing convention and is NOT the bound.
    assert abs(inputs.availability["BF-BOF"] - 0.80) > 1e-6


def test_utilization_exceeds_plf_0_80(result, inputs):
    # With configured availability 0.90 binding, realized utilisation
    # (ACT/CAP) reaches ~0.90. If 0.80 were accidentally used as the
    # physical availability, ACT/CAP could never exceed 0.80 and this
    # regression test would fail.
    max_util = 0.0
    for i in ENABLED:
        for t in inputs.years:
            cap = result.cap_mt[i][t]
            if cap > 1e-9:
                max_util = max(max_util, result.act_mt[i][t] / cap)
    assert max_util > 0.80 + 1e-6
    assert max_util <= max(inputs.availability.values()) + 1e-6
