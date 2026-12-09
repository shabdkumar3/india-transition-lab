# BASELINE MILP VALIDATION (Step 8)

**Document:** BASELINE_MILP_VALIDATION.md
**Status:** PASSING
**Command:** `python -m pytest tests/ -v` → **161 passed** (incl. synthetic + baseline suites)

---

## 1. Validation strategy

The baseline MILP is validated in two stages, in strict order:

1. **Synthetic known-optimum test** (`tests/test_milp_synthetic.py`) —
   a tiny 2-technology, 3-year model with a hand-computed optimum,
   verifying the LP machinery independently of any real-world data.
2. **Real steel baseline test** (`tests/test_milp_baseline.py`) — the
   economics-available route subset run against the frozen control
   configuration, verifying every invariant in Step 8 §20.

## 2. Synthetic model (known optimum = 4700)

Set-up: routes A (start 2024, avail 0.5) and B (start 2025, avail 1.0);
demand 100 in 2024/2025/2026; discount 0; A: capex 5, opex 10, scrap
intensity 0.5 @ 10 USD/t; B: capex 0, opex 1, scrap 0; emissions A
0.2/0.3, B 0.0/0.1.

Hand-computed optimum:

| Year | Action | Cost |
|---|---|---|
| 2024 | A only (B blocked): ACT=100, CAP=200, NCAP=200 | 5·200 + 10·100 + 10·50 = **2500** |
| 2025 | B cheaper: NCAP=100, ACT_B=100; A idles (capex 1000) | 1000 + 1·100 = **1100** |
| 2026 | same as 2025 | **1100** |
| **Total** | | **4700** |

Verified assertions: solver optimal; objective = 4700; demand balance
(Σ ACT = 100 each year); capacity evolution (CAP = CumNCAP − CumRET);
investment timing (NCAP_A,2024 = 200; NCAP_B,2025 = 100); start-year
blocking (no B before 2025); availability sizing (CAP_A = ACT/0.5 = 200);
resource accounting (RES_scrap 50/0/0); emissions accounting (50/10/10,
process+combustion split consistent); non-negativity; ACT ≠ CAP.

## 3. Real baseline run — headline results

| Quantity | Value |
|---|---|
| Solver | HiGHS (scipy.optimize.milp), status **optimal** |
| Objective | ≈ **506 663 M USD** (discounted system cost, 8% proposal rate) |
| Enabled routes | BF-BOF, NG-DRI-EAF, Scrap-EAF |
| Production mix | 100% Scrap-EAF over the horizon (see §4 interpretation) |
| Total capacity | 160.3 Mt (2024) → 912.2 Mt (2070) |
| Emissions (2070) | 41.05 Mt CO2 (combustion; process = 0 on Scrap-EAF) |
| Resource use (2070) | electricity 328.4 (MWh-basis); others 0 (see §5) |

> NOTE: The all-Scrap-EAF mix is driven by the frozen economics plus the
> fact that Scrap-EAF's scrap intensity is EXTERNAL_PENDING (entered as
> 0 cost) — see BASELINE_DATA_LIMITATIONS.md. It is a control-run
> artefact of missing data, not a policy conclusion.

## 4. Invariant checks (Step 8 §20) — all passing

| # | Invariant | Test |
|---|---|---|
| 1 | Demand balance | `test_baseline_demand_balance` |
| 2 | Capacity balance (CAP = CumNCAP − CumRET) | `test_baseline_capacity_balance` |
| 3 | Retirement limited by vintage | `test_baseline_retirement_limited_by_vintage` |
| 4 | Non-negativity | `test_baseline_non_negativity` |
| 5 | Start year (no early NCAP/ACT) | `test_baseline_start_year_no_early_ncap` |
| 6 | Availability (ACT ≤ avail·CAP) | `test_baseline_availability_holds` |
| 7 | Objective (positive; discounted < undiscounted; recomputed match) | `test_baseline_objective_*` |
| 8 | Resource accounting (RES = Σ ACT·intensity) | `test_baseline_resource_accounting` |
| 9 | Emissions accounting (total = process + combustion) | `test_baseline_emissions_accounting`, `test_baseline_emissions_separate_components` |
| 10 | Disabled-route diagnostics | `test_disabled_routes_flagged`, `test_disabled_routes_zero_production` |
| 11 | No production/capacity confusion | `test_production_and_capacity_are_distinct` |
| 12 | Gas-price conversion (USD/MBtu → USD/GJ, 1.055) | `test_gas_price_conversion*` |
| 13 | Discount-rate provenance (0.08 PROJECT_PROPOSAL) | `test_discount_rate_provenance` |
| 14 | M1 disabled in baseline | `test_m1_disabled_in_baseline`, `test_objective_excludes_learning_and_penalties` |
| 15 | Dynamic scrap disabled | `test_m1_disabled_in_baseline` |
| 16 | Synthetic known optimum | whole `test_milp_synthetic.py` |
| 17 | Existing-capacity data limitation surfaced | `test_existing_capacity_data_unavailable`, `test_existing_capacity_zero_is_documented` |
| 18 | No production/PLF capacity derivation | `test_no_plf_capacity_derivation` |
| 19 | Gas conversion is CONFIG-DRIVEN (factor/operation applied verbatim; missing metadata fails loudly) | `test_gas_conversion_is_config_driven`, `test_missing_conversion_metadata_fails_loudly`, `test_conversion_metadata_exposed` |
| 20 | Provenance read from config records and retained on results | `test_discount_rate_provenance_from_config`, `test_availability_provenance_per_route_from_config`, `test_result_retains_provenance` |
| 21 | Availability is the physical bound; 0.80 PLF is NOT (matrix coefficient = configured avail; utilisation > 0.80) | `test_availability_coefficient_is_configured_not_plf`, `test_utilization_exceeds_plf_0_80` |

## 5. Interpretation rule compliance (Step 8 §19)

The result object carries `interpretation` lines stating, for every
disabled route, that zero production is a **data availability
limitation** (`EXTERNAL_PENDING_FULL_PLANT_ECONOMICS`), that the route
is **not represented** in this baseline, and **never** that it is
economically unattractive. `test_disabled_zero_is_data_limitation_not_cost_conclusion`
asserts the forbidden phrase is absent.

## 6. Import check

`python -c "import steel_model"` and
`from steel_model.optimization import BaselineMILP, load_baseline_inputs`
both succeed.

## 7. Boundaries honoured (Step 8 §22 hard stop)

NOT implemented in this step: M1, training, endogenous learning, dynamic
scrap, deployment dynamics, uncertainty simulation, spatial model.
These remain explicitly disabled and excluded from the objective.
