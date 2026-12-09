# Validation Plan & Testing Framework

This document presents the multi-tiered validation framework enforcing mathematical, scientific, and data provenance rules.

---

## 1. Six-Level Validation Framework

### Level 1: Source & Data Validation
- Enforces 6-tier provenance classification on all parameters.
- Rejects `[UNSUPPORTED]` parameters.
- Validates that CSV demand data contains no duplicates, non-negative values, and matches published anchor points (2024=144.29, 2050=624.00, 2070=821.00).

### Level 2: Machine Learning Gating & Validation
- Ensures all ML targets are DEFERRED until external datasets are acquired.
- Validates out-of-sample performance metrics ($R^2$, RMSE) if ML is activated.

### Level 3: Physical & Stoichiometric Consistency
- Steel mass balance: $\sum_i ACT_{i,t} = Demand_t$.
- Steel hydrogen balance: $Elec_{H2,steel,t} = H2AllocatedToSteel_t \times 55$ MWh/t.
- Cohort EOL scrap accounting: ensures no double-counting of starting stock.

### Level 4: Optimization Engine Feasibility
- Solver exit status: `OPTIMAL`.
- Non-negativity bounds for $ACT_{i,t}, CAP_{i,t}, NCAP_{i,t}, RCAP_{i,t}$.
- Outer sequential learning loop convergence ($|CAPEX^{(k+1)} - CAPEX^{(k)}| < \epsilon$).

### Level 5: Economic Sanity
- Sizing investment cost expansions using 80% PLF scaling factor in objective function.
- Diagnostic Levelized Cost of Steel (LCOS) sanity bounds check (USD 350 – 950 / t steel).

### Level 6: Vol. 4 Benchmark Consistency
- Diagnostic share deviation slacks ($Shortfall_{i,t}, Overshoot_{i,t}$).
- Comparison against published Vol. 4 technology shares.

---

## 3. Step 14 Vol.4 Benchmark Validation (2026-08-13)

The benchmark adds a second, explicit consistency layer: every model-vs-Vol.4
quantity is classified with a documented threshold AFTER definition
harmonization (see `src/steel_model/benchmark/definitions.py`).

| Check | Rule | Failure condition |
| :--- | :--- | :--- |
| **Demand anchors** | loader reproduces 144.29 / 624 / 821 Mt exactly | any anchor mismatch |
| **Route SEC** | tech cards carry 27.3 (BF-BOF) / 1.4 (Scrap-EAF) GJ/t from p.15 Fig 2.8 | SEC deviation |
| **H2 = 0 semantics** | H2-DRI-EAF absence is NOT_COMPARABLE, labelled "not represented, NOT 'unattractive'" | claiming H2 = 0 means unattractive |
| **CCUS boundary** | NZS BF-BOF row NOT_COMPARABLE (no CCUS in model) | numeric CPS/NZS comparison of CCS share |
| **Thresholds** | MATCH ≤1%, CLOSE ≤10%, MATERIAL >10%, applied only after harmonization | arbitrary classification |
| **Attribution** | every MATERIAL_DIFFERENCE carries driver + evidence + confidence | unattributed numeric claim |
| **No reconciliation** | engine never mutates model coefficients to match Vol.4 | silent coefficient forcing |

Automated tests: `test_v4_benchmark.py`, `test_definition_harmonization.py`,
`test_benchmark_status.py`, `test_difference_attribution.py` (59 tests). Full
suite: **334 passed**.

---

## 2. Automated Test Checklist

| Test Target | Validation Rule | Failure Condition |
| :--- | :--- | :--- |
| **Population Year Alignment** | 1,621M is 2075 population | Claiming 1,621M is 2070 population in source data |
| **Yield Factor Provenance** | 0.888 yield is `PROJECT_PROPOSAL` or `EXTERNAL_PENDING` | Claiming 0.888 yield is a `[V4]` source fact |
| **Saturation Parameter** | $S_o = 450.0$ kg/capita refers to finished steel | Overwriting $S_o = 450$ with 550 as a `[V4]` parameter |
| **Intermediate Demand** | Baseline loader loads raw anchors only | Claiming official Vol. 4 annual demand file exists |
| **S-Curve Overwriting** | Diagnostic outputs do not modify CSV | Diagnostic modifying `data/processed/steel_demand.csv` |
| **Technology Card PLF** | `plf_cost_scaling` = 0.80 separate from `availability_factor` | Setting availability_factor = 0.80 as V4 fact |
| **Technology ID mapping** | Legacy asset aliases normalize explicitly to canonical route IDs | Asset layer silently inventing or accepting route aliases |
| **Mode boundary** | Mode A rejects dynamic scrap and endogenous learning | Mode A configuration accepts Mode B-only switches |
| **Technology-card resource entries** | Technology-card resource entries match the Step 5 registry where both exist | Conflicting values or provenance across config layers |
| **Uncertainty Bounds** | Registry loader enforces lower_bound <= upper_bound | Allowing lower_bound > upper_bound in registry |
| **BASE Scenario Invariance** | BASE scenario reproduces exact 506,663.0862 M USD objective | BASE scenario deviates from deterministic baseline |
| **M1 Exclusivity** | use_m1_electrolyser_learning and use_exogenous_electrolyser_cost_curve are mutually exclusive | Enabling both learning curves in configuration |
| **Explainability Invariance** | Diagnostic queries do not alter optimization variables | Running explainability modifies baseline objective value |
| **None Propagation** | Unresolved cost parameters return None rather than being replaced by zero | Scrap-EAF scrap cost or H2-DRI-EAF capex resolved to 0.0 |
| **Zero Denominator Protection** | Pressures divide by zero safely when available capacity is zero | Program crashes with ZeroDivisionError when capacity = 0.0 |
| **M1 Non-Leakage** | Explainability records do not contain synthetic b_elec coefficients | Synthetic learning rates leak into baseline diagnostics |
| **Reproducibility** | Two sequential runs of identical configs yield byte-for-byte identical outcomes | Outputs or objective value deviate between runs |
| **JSON/CSV Consistency** | results.json and results.csv contain exactly matching row counts and values | Value mismatch or truncation between JSON and CSV formats |
| **Batch Runner Resilience** | Batch executor safely survives and records individual scenario run failures | Batch crashes and halts execution on solver errors |
| **Gated Inputs Protection** | Rejects Coal-DRI/H2-DRI in enabled_routes without diagnostic overrides | Silently parametrizing pending routes |


