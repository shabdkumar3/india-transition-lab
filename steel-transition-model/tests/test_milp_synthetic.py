"""
Step 8 — Synthetic MILP validation (known optimum).

A tiny 2-technology, 3-year model is built with hand-computable costs so
the optimum is known exactly. Verifies demand balance, capacity logic,
investment timing, activity, start-year blocking, availability sizing,
resource accounting, emissions accounting, and the objective value.

Synthetic set-up (all units Mt for quantity, USD/t for cost):

    Demand: 100 in each of 2024, 2025, 2026   (discount rate 0)

    Route A ("Legacy", start 2024):
      capex_annualised = 5 USD/t-capacity-year  (charged on installed CAP)
      opex (FOM+VOM)   = 10 USD/t produced
      availability     = 0.5                     -> CAP >= ACT / 0.5
      scrap intensity  = 0.5 t/t ; scrap price = 10 USD/t
      emissions: process 0.2, combustion 0.3 tCO2/t

    Route B ("New", start 2025 — blocked in 2024):
      capex_annualised = 0
      opex (FOM+VOM)   = 1 USD/t produced
      availability     = 1.0
      scrap intensity  = 0.0 ; scrap price = 10 USD/t
      emissions: process 0.0, combustion 0.1 tCO2/t

Hand-computed optimum:

    2024: only A available -> ACT_A=100, CAP_A=200 (100/0.5), NCAP_A=200.
          cost = 5*200 (capex) + 10*100 (opex) + 10*50 (scrap) = 2500
    2025: B cheaper (marginal 1 vs A marginal 10) -> NCAP_B=100, ACT_B=100.
          A capacity (200) stays idle, capex 5*200 = 1000 still charged.
          cost = 1000 (A capex) + 1*100 (B opex) = 1100
    2026: same as 2025 -> 1100

    Total objective = 2500 + 1100 + 1100 = 4700

Emissions: CO2_2024 = 100*0.5 = 50 ; CO2_2025 = 100*0.1 = 10 ; CO2_2026 = 10.
Resource:  RES_scrap_2024 = 50 ; RES_scrap_2025 = 0 ; RES_scrap_2026 = 0.
"""

import pytest

from steel_model.optimization.model import BaselineInputs, BaselineMILP
from steel_model.optimization.results import BaselineMILPResult

YEARS = [2024, 2025, 2026]
ROUTES = ["A", "B"]


def _synthetic_inputs() -> BaselineInputs:
    return BaselineInputs(
        routes=ROUTES,
        all_routes=ROUTES,
        years=YEARS,
        start_year=2024,
        demand_mt={2024: 100.0, 2025: 100.0, 2026: 100.0},
        discount_rate=0.0,
        discount_rate_provenance="TEST",
        lifetime_years=25,
        start_years={"A": 2024, "B": 2025},
        availability={"A": 0.5, "B": 1.0},
        availability_provenance="TEST",
        availability_provenance_by_route={"A": "TEST", "B": "TEST"},
        capex_annualised_usd_per_t={"A": 5.0, "B": 0.0},
        opex_fixed_usd_per_t={"A": 10.0, "B": 1.0},
        vom_usd_per_t={"A": 0.0, "B": 0.0},
        resources=["scrap"],
        resource_price_model_unit={"scrap": 10.0},
        resource_price_source_unit={"scrap": "USD/t"},
        resource_price_model_unit_name={"scrap": "USD/t"},
        resource_price_conversion_formula={"scrap": "1:1"},
        resource_price_conversion_factor={"scrap": 1.0},
        resource_price_conversion_operation={"scrap": "multiply"},
        resource_price_provenance={"scrap": "TEST"},
        resource_intensity={("A", "scrap"): 0.5, ("B", "scrap"): 0.0},
        process_emission={"A": 0.2, "B": 0.0},
        combustion_emission={"A": 0.3, "B": 0.1},
        existing_capacity_per_route_mt={"A": 0.0, "B": 0.0},
        existing_capacity_data_available=False,
        aggregate_capacity_context_mt=None,
    )


@pytest.fixture(scope="module")
def result() -> BaselineMILPResult:
    return BaselineMILP(_synthetic_inputs()).solve()


# ----------------------------------------------------------------------
# Solver / objective
# ----------------------------------------------------------------------

def test_synthetic_solver_optimal(result):
    assert result.status == 0, f"solver not optimal: {result.status_label}: {result.message}"
    assert result.status_label == "optimal"


def test_synthetic_known_optimum_objective(result):
    assert result.objective_value is not None
    assert result.objective_value == pytest.approx(4700.0, abs=1e-6)


# ----------------------------------------------------------------------
# Demand balance
# ----------------------------------------------------------------------

def test_synthetic_demand_balance(result):
    for t in YEARS:
        total = sum(result.act_mt[i][t] for i in ROUTES)
        assert total == pytest.approx(100.0, abs=1e-6), f"year {t}: {total}"


# ----------------------------------------------------------------------
# Capacity logic: CAP = CumNCAP - CumRET (+ existing = 0)
# ----------------------------------------------------------------------

def test_synthetic_capacity_evolution(result):
    for i in ROUTES:
        cum_ncap = 0.0
        cum_ret = 0.0
        for t in YEARS:
            cum_ncap += result.ncap_mt[i][t]
            cum_ret += result.ret_mt[i][t]
            assert result.cap_mt[i][t] == pytest.approx(cum_ncap - cum_ret, abs=1e-6), (
                f"{i} {t}: CAP {result.cap_mt[i][t]} != CumNCAP-CumRET {cum_ncap - cum_ret}"
            )


def test_synthetic_investment_timing(result):
    # A built in 2024 to size CAP=200; B built in 2025 (its start year).
    assert result.ncap_mt["A"][2024] == pytest.approx(200.0, abs=1e-6)
    assert result.ncap_mt["A"][2025] == pytest.approx(0.0, abs=1e-6)
    assert result.ncap_mt["B"][2025] == pytest.approx(100.0, abs=1e-6)
    assert result.ncap_mt["B"][2026] == pytest.approx(0.0, abs=1e-6)


# ----------------------------------------------------------------------
# Start-year blocking
# ----------------------------------------------------------------------

def test_synthetic_start_year_blocks_route_b(result):
    # B cannot commission or produce in 2024.
    assert result.ncap_mt["B"][2024] == pytest.approx(0.0, abs=1e-6)
    assert result.act_mt["B"][2024] == pytest.approx(0.0, abs=1e-6)
    # A must carry all 2024 demand.
    assert result.act_mt["A"][2024] == pytest.approx(100.0, abs=1e-6)


# ----------------------------------------------------------------------
# Availability sizing: ACT <= avail * CAP (binding for A)
# ----------------------------------------------------------------------

def test_synthetic_availability_binds(result):
    for i in ROUTES:
        for t in YEARS:
            assert result.act_mt[i][t] <= 1e-9 + _synthetic_inputs().availability[i] * result.cap_mt[i][t]
    # A: ACT=100 with avail 0.5 -> CAP exactly 200.
    assert result.cap_mt["A"][2024] == pytest.approx(200.0, abs=1e-6)


# ----------------------------------------------------------------------
# Activity
# ----------------------------------------------------------------------

def test_synthetic_activity_pattern(result):
    assert result.act_mt["A"][2024] == pytest.approx(100.0, abs=1e-6)
    assert result.act_mt["A"][2025] == pytest.approx(0.0, abs=1e-6)
    assert result.act_mt["B"][2025] == pytest.approx(100.0, abs=1e-6)
    assert result.act_mt["B"][2026] == pytest.approx(100.0, abs=1e-6)


# ----------------------------------------------------------------------
# Non-negativity
# ----------------------------------------------------------------------

def test_synthetic_non_negativity(result):
    for i in ROUTES:
        for t in YEARS:
            assert result.ncap_mt[i][t] >= -1e-9
            assert result.cap_mt[i][t] >= -1e-9
            assert result.act_mt[i][t] >= -1e-9
            assert result.ret_mt[i][t] >= -1e-9
    for t in YEARS:
        assert result.res_use["scrap"][t] >= -1e-9
        assert result.co2_total_mt[t] >= -1e-9


# ----------------------------------------------------------------------
# Resource accounting: RES[r,t] = sum_i ACT[i,t] * intensity[i,r]
# ----------------------------------------------------------------------

def test_synthetic_resource_accounting(result):
    assert result.res_use["scrap"][2024] == pytest.approx(100.0 * 0.5, abs=1e-6)
    assert result.res_use["scrap"][2025] == pytest.approx(0.0, abs=1e-6)
    assert result.res_use["scrap"][2026] == pytest.approx(0.0, abs=1e-6)


# ----------------------------------------------------------------------
# Emissions accounting: total = process + combustion (reconstructed split)
# ----------------------------------------------------------------------

def test_synthetic_emissions_accounting(result):
    em = result.emissions()
    assert em["total"][2024] == pytest.approx(50.0, abs=1e-6)
    assert em["total"][2025] == pytest.approx(10.0, abs=1e-6)
    assert em["total"][2026] == pytest.approx(10.0, abs=1e-6)
    # process/combustion split must sum to total, never double counted
    for t in YEARS:
        assert em["process"][t] + em["combustion"][t] == pytest.approx(em["total"][t], abs=1e-6)
    assert em["process"][2024] == pytest.approx(20.0, abs=1e-6)
    assert em["combustion"][2024] == pytest.approx(30.0, abs=1e-6)


# ----------------------------------------------------------------------
# No production/capacity confusion
# ----------------------------------------------------------------------

def test_synthetic_production_not_capacity(result):
    # ACT and CAP are separate quantities; availability < 1 forces CAP > ACT.
    assert result.act_mt["A"][2024] == pytest.approx(100.0, abs=1e-6)
    assert result.cap_mt["A"][2024] == pytest.approx(200.0, abs=1e-6)
    assert result.act_mt["A"][2024] != result.cap_mt["A"][2024]
