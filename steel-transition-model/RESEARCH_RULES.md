# Scientific & Engineering Rules

This document records the mandatory engineering, scientific, and coding rules governing the project.

---

## 1. Source Provenance & Data Integrity
1.  **Strict 6-Tier Taxonomy**: Every model parameter must have exactly one provenance class (`[V4]`, `[TIMES]`, `[DERIVED]`, `[EXTERNAL - PENDING ACQUISITION]`, `[PROJECT PROPOSAL]`, `[UNKNOWN]`).
2.  **No Unsupported Values**: No parameter marked `[UNSUPPORTED]` may enter production model code.
3.  **Preserve Vol. 4 Boundary**: Published Vol. 4 macroeconomic, demand, energy, SEC, and emission boundaries are fixed. Do not silently modify them.

---

## 2. Demand Modeling Rules
1.  **Authoritative Baseline**: Published Vol. 4 anchor points (2024 = 144.29 Mt, 2050 = 624.00 Mt, 2070 = 821.00 Mt) are authoritative `[V4]` bounds.
2.  **No Silent Annual Interpolation**: The baseline `DemandLoader` returns strictly raw published anchor points. Intermediate annual data is absent in Vol. 4 tables.
3.  **S-Curve Parameter Separation**: The 450 kg/capita saturation limit refers to finished steel consumption per capita ($S_{\text{finished},t}$). Crude steel production per capita ($S_{\text{crude},t}$) is higher due to rolling and casting yield losses. The conversion requires an explicit crude-to-finished yield factor ($\sim 0.888$), which is classified as a `[PROJECT PROPOSAL]`.
4.  **Diagnostic S-Curve Scope**: S-curve reconstruction is strictly diagnostic (`[DERIVED_DIAGNOSTIC]`). S-curve outputs must **never** overwrite baseline demand data or `data/processed/steel_demand.csv`.

---

## 3. Technology & Energy Rules
1.  **Intensity Separation**: Energy SEC ($EnergySEC_{i,t}$, GJ/t) and physical Resource Intensities ($ResourceIntensity_{i,r,t}$, t/t or MWh/t) must remain separate parameters.
2.  **PLF vs Availability**: Uniform 80% PLF ($0.80$) is stored under `plf_cost_scaling` for capacity-to-cost calculations. Physical operating bounds ($AvailabilityFactor_i$) are stored separately.
3.  **Hydrogen Scope**: Steel route hydrogen demand ($H2Steel_t$) and electrolysis electricity ($Elec_{H2,steel,t} = H2AllocatedToSteel_t \times 55$ MWh/t) are calculated strictly on hydrogen allocated to the steel sector.
4.  **Technology ID Namespace**: Canonical route IDs are `BF-BOF`, `Coal-DRI-EAF`, `Coal-DRI-IF`, `NG-DRI-EAF`, `H2-DRI-EAF`, and `Scrap-EAF`. Legacy asset aliases may be ingested only through explicit mapping.

---

## 4. Optimization & Learning Rules
1.  **Linear MILP Preservation**: Outer Sequential Iteration is used to update CAPEX between linear MILP runs ($CAPEX_{i,t}^{(k+1)} = CAPEX_{i,0} \cdot (CumCap / Baseline)^{-b}$).
2.  **No Double Counting**: Exogenous CAPEX decline curves and endogenous learning must not be applied simultaneously to the same parameter.
3.  **Mode A Boundary**: Mode A must not enable dynamic scrap or endogenous learning.

---

## 5. ML / Statistical Estimation Rules (Step 7A)

ML is an ESTIMATION LAYER. The MILP remains the DECISION ENGINE. ML output is
ALWAYS a downstream parameter, never the final technology mix.

1.  **Seven-Criteria Gate**: A candidate may be estimated only if ALL hold:
    (1) genuinely needed, (2) not provided by Vol.4/TIMES, (3) not reliably
    derivable, (4) authoritative external data exhausted, (5) sufficient
    historical data, (6) target scientifically identifiable, (7) temporal
    validation possible.
2.  **Approved Modules Only**: Only modules in ML_SYSTEM_SPEC.md may be
    implemented (currently exactly one: M1 electrolyser learning-curve
    estimator, statistical OLS log-log). However, M1 fitting implementation is deferred due to the
    lack of a primary historical dataset in Step 12. No neural networks or training code are active.
3.  **Minimum-Model Principle**: Prefer, in order: baseline deterministic
    method → simple statistical model → ML. Choose ML only when it produces a
    meaningful improvement that matters to the downstream optimization.
4.  **Temporal Validation Mandatory**: All time-dependent estimation must use
    temporal train/validation/test or walk-forward. NEVER random-shuffle
    future observations into training. Document leakage risks.
5.  **No Double Counting**: Never combine an ML CAPEX prediction with
    endogenous learning on the same quantity. If exogenous cost curves are
    active, M1 is disabled.
6.  **No ML for Acquisition Problems**: Tech-wise capacity, asset vintages,
    and primary intensities (coking coal, coal-DRI coal) are data-acquisition
    problems — EXTERNAL_DATA_REQUIRED, never ML. Physical scrap generation is
    stock-flow (DERIVABLE), never ML.
7.  **Re-opening Gate**: A DEFER candidate may be re-opened only by storing
    new data under `data/external/` with a manifest entry, re-scoring in
    FINAL_ML_DECISION_MATRIX.md, and writing a new module spec.
8.  **Provenance**: Every estimated value is recorded with source IDs,
    observation count, time span, currency basis, model form, and validation
    results (as `[ML_ESTIMATED]` rows) at implementation time. Since M1 is deferred,
    its parameters remain `null` and are classified `EXTERNAL_PENDING`.
9.  **M1 Electrolyser-Component Scope (Step 7B)**: M1 is approved ONLY as
    electrolyser-component learning (Option A) — it modifies only
    $CAPEX_{elec,t}$, never H2 production cost, H2-DRI plant CAPEX, or steel
    cost. Cross-technology learning transfer is prohibited without explicit
    evidence (M1_TRANSFERABILITY_AUDIT.md).
10. **Transfer Provenance**: Global learning applied to an India scenario is
    labelled GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO; it must
    never be silently relabelled "Indian learning rate".
11. **M1/Exogenous-Curve Exclusivity (Config-Enforced)**: M1 electrolyser
    learning and the exogenous electrolyser cost curve are mutually exclusive
    — `use_m1_electrolyser_learning` and
    `use_exogenous_electrolyser_cost_curve` cannot both be True
    (schema/config.py).
12. **M1 Requires the Learning Loop**: `use_m1_electrolyser_learning=True`
    requires `use_endogenous_learning=True` (b_elec is consumed only by the
    outer sequential learning loop). Mode A blocks both M1 and the exogenous
    electrolyser cost curve, preserving the frozen 452 USD/kWe (2019)
    cross-section.

## 6. Uncertainty & Sensitivity Rules (Step 13)
1. **Copy-on-Write Isolation**: Parameter sensitivity overrides must always be applied in-memory using deep copies of baseline inputs. Baseline configuration files must never be overwritten by sensitivity runners.
2. **Defensible Bounds Only**: Parameter ranges must be derived from authoritative sources (e.g. IEA 2020 p.30/109). If a range is unavailable, the parameter must be marked `EXTERNAL_PENDING` or `DEFERRED`. Under no circumstances may fake bounds or probability distributions be invented.
3. **M1 Deferred Status**: Under sensitivity and scenario combination runs, `b_elec` remains strictly `null` and marked `DEFERRED` until real cost-deployment data is available. No synthetic rates (e.g. $b \approx 0.30$) may leak into production runs.
4. **Feasibility and Status Logging**: The solver status and label must be captured for every sensitivity run to ensure optimization failures are logged, not hidden.

## 7. Vol.4 Benchmark Rules (Step 14)
1. **Register as Single Source of Truth**: Every Vol.4-side comparison value must come from `configs/benchmark/vol4_register.yaml`; only published quantities are registered, derivations are marked and documented.
2. **Harmonize Before Comparing**: crude steel is never compared to finished steel; production is never compared to capacity; annualised CAPEX is never compared to overnight CAPEX; scenarios must match. Thresholds apply only after harmonization.
3. **No Silent Reconciliation**: differences are reported with a comparison status and, where MATERIAL, an attribution (driver + evidence + confidence). The benchmark engine never mutates model coefficients to force agreement with Vol.4.
4. **H2 = 0 Means Not Represented**: an absent H2-DRI-EAF route (economics EXTERNAL_PENDING, M1 deferred) must be labelled NOT_COMPARABLE with "not represented", never "unattractive".
5. **No Fabricated Benchmark Data**: H2-DRI economics, route-level existing capacity, coal intensities and learning rates are never invented to close a gap; a gap is UNRESOLVED / DATA-LIMITED until real data exists.
6. **Hard Stop**: Do not implement Step 15; do not modify Vol.4; do not add data merely to force agreement. Re-run `scripts/step14_benchmark.py` and re-classify only when the registered data gaps are filled.

## 8. Pathway Explainability & Diagnostics Rules (Step 15)
1. **Passive Consumer Isolation**: The explainability and diagnostic layer must be strictly non-modifying. It must query solver results without modifying variables, bounds, constraints, or coefficients.
2. **Propagate None for Data Gating**: Incomplete cost or resource components (such as Scrap-EAF scrap cost or H2-DRI economics) must be propagated as `None` (UNAVAILABLE). They must never be silently converted to 0.0.
3. **Protect Against Division by Zero**: Pressure calculations ($Used / Available$) must check for zero availability and return `None` (UNAVAILABLE) to prevent raising numeric errors or returning infinity.
4. **No Synthetic M1 Leakage**: Synthetic learning rates (e.g. b=0.30) must remain strictly isolated. Diagnostics must report `learning_enabled=False` for baseline runs unless real learning data is active.

## 9. Reproducible Results & Experiment Pipeline Rules (Step 16)
1. **No External Dependencies**: Executing any configuration must be completely self-contained and reproducible solely from its CLI command, configuration YAMLs, data files, and explicit random seeds.
2. **Validate Configuration Boundaries**: Rejections of invalid configurations (e.g. Mode A + endogenous learning, M1 + exogenous curves, and enabling pending routes without diagnostic overrides) must be strictly enforced via Pydantic schemas.
3. **Never Overwrite Previous Runs**: Run folders must be saved under deterministic timestamps and config hashes (`<date>_<config_name>_<hash>`) to prevent accidental local overrides.
4. **Resilient Batch Runner**: The batch executor must validate all scenario files prior to run time and continue safely upon individual solver failures (e.g. infeasible runs), logging outcomes in a final summary report.


