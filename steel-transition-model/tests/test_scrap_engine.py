"""
Step 9 — Scrap engine mathematical validation (Step 9 §14 Tests 1-4).

Test 1: single 10 Mt cohort, deterministic 20-year lifetime
Test 2: two-cohort superposition
Test 3: collection 80% x processing yield 90%
Test 4: no historical production -> post-2024 production generates scrap

Also covers the Weibull kernel, vectorised-vs-naive agreement, unit
consistency (Mt steel x t/t = Mt scrap), and the no-current-year-EOL rule.
"""

import numpy as np
import pytest

from steel_model.scrap.collection import CollectionProcessing
from steel_model.scrap.cohort import HistoricalCohortSet
from steel_model.scrap.lifetime import LifetimeKernel
from steel_model.scrap.scrap_engine import ScrapEngine


# ----------------------------------------------------------------------
# Test helpers
# ----------------------------------------------------------------------

def _cohorts(production_mt: dict, start: int = 1990, end: int = 2023):
    raw = {
        y: {"value": v, "provenance": "EXTERNAL"}
        for y, v in production_mt.items()
    }
    cfg = {
        "start_year": start,
        "end_year": end,
        "unit": "Mt",
        "provenance": "EXTERNAL",
        "production_mt": raw,
    }
    return HistoricalCohortSet.from_config(cfg, model_start_year=2024)


def _collection(rate: float = 0.80, yield_value: float = 0.90, years=None):
    years = years or list(range(2024, 2071))
    return CollectionProcessing(
        collection_rate={t: rate for t in years},
        processing_yield={t: yield_value for t in years},
        collection_provenance="PROJECT_PROPOSAL",
        yield_provenance="PROJECT_PROPOSAL",
    )


def _engine(
    production_mt: dict,
    distribution: str = "deterministic",
    lifetime: float = 20.0,
    shape: float = 2.5,
    scale: float = 20.0,
    rate: float = 0.80,
    yield_value: float = 0.90,
    imports: float = 0.0,
):
    cohorts = _cohorts(production_mt)
    kernel = LifetimeKernel(
        distribution=distribution,
        shape=shape if distribution == "weibull" else None,
        scale=scale if distribution == "weibull" else None,
        lifetime_years=lifetime if distribution == "deterministic" else None,
        provenance="PROJECT_PROPOSAL",
    )
    return ScrapEngine(
        cohorts=cohorts,
        kernel=kernel,
        collection=_collection(rate, yield_value),
        model_years=list(range(2024, 2071)),
        start_year=2024,
        scrap_imports_mt={t: imports for t in range(2024, 2071)},
        imports_provenance="EXTERNAL_PENDING",
    )


# ----------------------------------------------------------------------
# Test 1 — single cohort, deterministic lifetime
# ----------------------------------------------------------------------

def test_test1_single_cohort_zero_eol_before_lifetime():
    # 10 Mt cohort in 2021; deterministic 20-year lifetime -> EOL in 2041
    # and nowhere before.
    engine = _engine({2021: 10.0}, distribution="deterministic", lifetime=20.0)
    for t in range(2024, 2041):
        assert engine.historical_eol_mt(t) == pytest.approx(0.0, abs=1e-9)
    assert engine.historical_eol_mt(2041) == pytest.approx(10.0, abs=1e-9)
    assert engine.historical_eol_mt(2042) == pytest.approx(0.0, abs=1e-9)


def test_test1_units_are_mt():
    engine = _engine({2021: 10.0}, distribution="deterministic", lifetime=20.0)
    # EOL contribution is Mt (10 Mt cohort x dimensionless omega = 10 Mt).
    assert engine.historical_eol_mt(2041) == pytest.approx(10.0, abs=1e-9)


def test_kernel_deterministic_profile():
    kernel = LifetimeKernel(
        distribution="deterministic", lifetime_years=20.0, provenance="TEST"
    )
    profile = kernel.eol_profile(horizon_years=25)
    assert profile[19] == 0.0 and profile[20] == 1.0 and profile[21] == 0.0
    assert kernel.total_mass() == pytest.approx(1.0, abs=1e-9)


# ----------------------------------------------------------------------
# Test 2 — two-cohort superposition
# ----------------------------------------------------------------------

def test_test2_superposition():
    # Cohorts 2021 (10 Mt) and 2022 (5 Mt), deterministic 20-year lifetime:
    # EOL = 10 Mt in 2041 + 5 Mt in 2042, additive (linear kernel).
    engine = _engine({2021: 10.0, 2022: 5.0}, distribution="deterministic", lifetime=20.0)
    eol = engine.historical_eol_series([2041, 2042])
    assert eol[2041] == pytest.approx(10.0, abs=1e-9)
    assert eol[2042] == pytest.approx(5.0, abs=1e-9)

    # Superposition: engine result == sum of single-cohort engines.
    e1 = _engine({2021: 10.0}, distribution="deterministic", lifetime=20.0)
    e2 = _engine({2022: 5.0}, distribution="deterministic", lifetime=20.0)
    for t in range(2024, 2071):
        combined = engine.historical_eol_mt(t)
        separate = e1.historical_eol_mt(t) + e2.historical_eol_mt(t)
        assert combined == pytest.approx(separate, abs=1e-9)


# ----------------------------------------------------------------------
# Test 3 — collection & processing chain
# ----------------------------------------------------------------------

def test_test3_collection_then_yield():
    # 10 Mt EOL in 2041 x 0.80 collection x 0.90 yield = 7.2 Mt usable.
    engine = _engine(
        {2021: 10.0},
        distribution="deterministic",
        lifetime=20.0,
        rate=0.80,
        yield_value=0.90,
    )
    accounting = engine.account({}, {t: 0.0 for t in range(2024, 2071)})
    assert accounting.eol_generation_mt[2041] == pytest.approx(10.0, abs=1e-9)
    assert accounting.collected_scrap_mt[2041] == pytest.approx(8.0, abs=1e-9)
    assert accounting.usable_scrap_mt[2041] == pytest.approx(7.2, abs=1e-9)
    # Distinct physical quantities: eol != collected != usable.
    assert accounting.collected_scrap_mt[2041] != accounting.eol_generation_mt[2041]
    assert accounting.usable_scrap_mt[2041] != accounting.collected_scrap_mt[2041]
    # Losses reported separately (collection loss, processing loss).
    assert accounting.collection_loss_mt[2041] == pytest.approx(2.0, abs=1e-9)
    assert accounting.processing_loss_mt[2041] == pytest.approx(0.8, abs=1e-9)


def test_collection_yield_are_not_collapsed():
    # 0.80 x 0.90 = 0.72 usable factor; a collapsed coefficient would give
    # the same usable but cannot report the intermediate collected flow.
    engine = _engine({2021: 10.0}, distribution="deterministic", lifetime=20.0)
    acc = engine.account({}, {t: 0.0 for t in range(2024, 2071)})
    assert acc.usable_scrap_mt[2041] == pytest.approx(10.0 * 0.80 * 0.90, abs=1e-9)
    assert acc.collected_scrap_mt[2041] == pytest.approx(10.0 * 0.80, abs=1e-9)


def test_usable_factor_formula():
    engine = _engine({2021: 10.0}, distribution="deterministic", lifetime=20.0)
    assert engine.usable_factor(2041) == pytest.approx(0.80 * 0.90, abs=1e-9)
    assert engine.constraint_rhs(2041) == pytest.approx(10.0 * 0.80 * 0.90, abs=1e-9)


# ----------------------------------------------------------------------
# Test 4 — no historical production: model cohorts generate scrap
# ----------------------------------------------------------------------

def test_test4_no_historical_post2024_generates_scrap():
    engine = _engine({}, distribution="deterministic", lifetime=20.0)
    # No historical cohorts available.
    assert engine.cohorts.available_years() == []
    assert engine.historical_eol_mt(2050) == pytest.approx(0.0, abs=1e-9)

    # Post-2024 model production: 100 Mt in 2024 -> EOL 100 Mt in 2044.
    act = {"Scrap-EAF": {t: (100.0 if t == 2024 else 0.0) for t in range(2024, 2071)}}
    acc = engine.account(act, {t: 0.0 for t in range(2024, 2071)})
    assert acc.eol_model_mt[2044] == pytest.approx(100.0, abs=1e-9)
    assert acc.eol_model_mt[2043] == pytest.approx(0.0, abs=1e-9)
    assert acc.usable_scrap_mt[2044] == pytest.approx(100.0 * 0.8 * 0.9, abs=1e-9)


def test_no_current_year_production_in_own_eol():
    # ACT[2024] must never appear in EOL[2024] (tau < t and omega(0)=0).
    engine = _engine({}, distribution="deterministic", lifetime=20.0)
    act = {"Scrap-EAF": {t: 100.0 for t in range(2024, 2071)}}
    acc = engine.account(act, {t: 0.0 for t in range(2024, 2071)})
    assert acc.eol_model_mt[2024] == pytest.approx(0.0, abs=1e-9)
    # A deterministic-20 cohort produced in 2024 first EOLs in 2044.
    assert acc.eol_model_mt[2043] == pytest.approx(0.0, abs=1e-9)
    assert acc.eol_model_mt[2044] == pytest.approx(100.0, abs=1e-9)


def test_feedback_coefficient_zero_for_current_year():
    engine = _engine({}, distribution="deterministic", lifetime=20.0)
    assert engine.feedback_coefficient(2024, 2024) == 0.0
    assert engine.feedback_coefficient(2025, 2025) == 0.0


# ----------------------------------------------------------------------
# Weibull kernel
# ----------------------------------------------------------------------

def test_weibull_kernel_properties():
    kernel = LifetimeKernel(
        distribution="weibull", shape=2.5, scale=20.0, provenance="PROJECT_PROPOSAL"
    )
    # omega(0) = 0 (no same-year EOL).
    assert kernel.weight(0) == pytest.approx(0.0, abs=1e-12)
    # Mass conserves to ~1 over long horizon.
    assert kernel.total_mass(max_age=300) == pytest.approx(1.0, abs=1e-6)
    # CDF is monotone increasing and F(0)=0.
    ages = np.arange(0.0, 60.0, 1.0)
    cdf = kernel.cdf(ages)
    assert cdf[0] == 0.0
    assert np.all(np.diff(cdf) >= 0.0)
    assert cdf[-1] == pytest.approx(1.0, abs=1e-3)


def test_weibull_eol_profile_centered_on_scale():
    kernel = LifetimeKernel(
        distribution="weibull", shape=2.5, scale=20.0, provenance="PROJECT_PROPOSAL"
    )
    profile = kernel.eol_profile(horizon_years=60)
    # Peak mass near the Weibull mode (~14-16 yr for beta=2.5, eta=20).
    peak_age = max(profile, key=lambda a: profile[a])
    assert 10 <= peak_age <= 22


# ----------------------------------------------------------------------
# Vectorised vs naive agreement (Step 9 §13)
# ----------------------------------------------------------------------

def test_vectorised_matches_naive_loop():
    engine = _engine({2021: 10.0, 2022: 5.0}, distribution="weibull")
    years = list(range(2024, 2071))
    hist_years = engine.cohorts.available_years()
    vec = engine.historical_eol_series(years)

    naive = {}
    for t in years:
        total = 0.0
        for tau in hist_years:
            total += engine.cohorts.production_mt(tau) * engine.omega(t - tau)
        naive[t] = total
    for t in years:
        assert vec[t] == pytest.approx(naive[t], abs=1e-9)


def test_scrap_balance_rows_linear_in_past_act():
    # A maturity window shows NONZERO past-ACT coefficients: with a
    # deterministic 20-yr kernel, ACT[2024] first contributes to the row
    # of 2044 (age 20 -> omega=1). The rows must be built over the FULL
    # model horizon so that 2024 is iterated as a cohort year.
    engine = _engine({2021: 10.0}, distribution="deterministic", lifetime=20.0)
    rows = engine.scrap_balance_rows(list(range(2024, 2071)), ["BF-BOF"])
    by_year = {r["year"]: r for r in rows}
    assert 2044 in by_year

    r2043 = by_year[2043]
    r2044 = by_year[2044]
    # RHS: CR*PY*HistEOL (+ imports=0). Cohort 2021 EOLs at 2041, not here.
    assert r2043["ub"] == pytest.approx(0.0, abs=1e-9)
    # Coeffs: RES_scrap,t = 1; ACT[2024] enters rows with -CR*PY*omega(t-2024).
    assert r2044["coeffs"][("RES", "scrap", 2044)] == pytest.approx(1.0)
    assert r2044["coeffs"][("ACT", "BF-BOF", 2024)] == pytest.approx(
        -0.8 * 0.9 * engine.omega(20), abs=1e-9
    )
    # Current-year ACT is never in its own row (tau < t only).
    assert ("ACT", "BF-BOF", 2044) not in r2044["coeffs"]
    # ACT[2024] is absent from the 2043 row (age 19 -> omega=0).
    assert ("ACT", "BF-BOF", 2024) not in r2043["coeffs"]


# ----------------------------------------------------------------------
# Unit consistency (Step 9 §15)
# ----------------------------------------------------------------------

def test_unit_consistency_mt_steel_times_t_per_t():
    # ACT (Mt steel) x intensity (t scrap / t steel) = Mt scrap.
    from steel_model.scrap.validators import check_scrap_intensity_unit

    check_scrap_intensity_unit("t/t steel", "test")
    check_scrap_intensity_unit("t/t", "test")
    with pytest.raises(ValueError, match="kg/t"):
        check_scrap_intensity_unit("kg/t steel", "test")
    with pytest.raises(ValueError, match="mass-per-mass"):
        check_scrap_intensity_unit("Mt/MWh", "test")


def test_scrap_balance_holds():
    engine = _engine({2021: 10.0}, distribution="deterministic", lifetime=20.0)
    # No scrap demand -> slack = usable (positive), balance holds.
    acc = engine.account({}, {t: 0.0 for t in range(2024, 2071)})
    assert acc.scrap_balance_holds()
    # Add impossible demand -> slack negative -> balance fails.
    acc2 = engine.account({}, {t: 9999.0 for t in range(2024, 2071)})
    assert not acc2.scrap_balance_holds()
