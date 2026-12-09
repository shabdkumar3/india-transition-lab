# Data Dictionary and Parameter Audit

This document defines all mathematical parameters used in the model and records their strict classification following the scientific audit.

---

## 1. Parameter Classification Taxonomy
1. `[V4]`: Stated directly in NITI Aayog Sectoral Insights: Industry (Vol. 4).
2. `[TIMES]`: Stated directly in official TIMES documentation (Parts I, II, III).
3. `[DERIVED]`: Calculated deterministically from source data.
4. `[EXTERNAL - PENDING ACQUISITION]`: Required external parameter pending acquisition in `data/external/`.
5. `[PROJECT PROPOSAL]`: Proposed for enriched feasibility analysis.
6. `[UNSUPPORTED]`: Parameter introduced without defensible source evidence (Prohibited).
7. `[ML_ESTIMATED]`: Statistical/ML estimation-layer output (e.g. learning exponent $b_{elec}$, learning rate $LR_{elec}$). Recorded only via the approved modules in ML_SYSTEM_SPEC.md, with full provenance (source IDs, observation count, time span, currency basis, model form, validation results) at implementation time (Step 11). NEVER overrides Vol.4 assumptions and never sets the technology mix.

## 1A. Identifier Convention

Canonical technology IDs used across the codebase are:

- `BF-BOF`
- `Coal-DRI-EAF`
- `Coal-DRI-IF`
- `NG-DRI-EAF`
- `H2-DRI-EAF`
- `Scrap-EAF`

Legacy asset IDs such as `BF_BOF` are not treated as a second valid namespace. They are ingested only through explicit alias normalization in the asset layer.

---

## 1B. ML Estimation Layer Classification (Step 7A)

ML is an ESTIMATION LAYER. Its outputs are parameters, never decision
variables. Only the module in ML_SYSTEM_SPEC.md is approved; no ML_REQUIRED or
ML_POSSIBLE candidate exists (see FINAL_ML_DECISION_MATRIX.md).

| Parameter | Unit | Value | Classification | Source | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Learning exponent $b_{elec}$** (electrolyser, H2-DRI-EAF) | dimensionless | null (estimated Step 12) | `[ML_ESTIMATED]` | M1 OLS log-log on IRENA/IEA/DOE/Schmidt/David data (2019 USD) | Approved module (Step 7B: electrolyser-component only, Option A) — DEFERRED (dataset missing, Step 12 stop condition) |
| **Learning rate $LR_{elec}$** (= 1 − 2^(−b)) | fraction | null | `[ML_ESTIMATED]` | derived from $b_{elec}$ | Approved module (Option A) — DEFERRED (dataset missing) |
| **Diffusion coefficient / adoption speed** | per year | null | `[DEFER]` | India route-mix history (JPC) — insufficient | Re-open via 7-criteria gate |
| **Deployment ceiling / build-out rate** | fraction / year | null | `[DEFER]` | parametric first (Step 9) | Re-open via gate |
| **Scrap collection rate / processing yield (behavioural)** | fraction | null | `[DEFER]` | no empirical Indian series | Re-open via gate |
| **Coking coal intensity (BF-BOF)** | t/t steel | null (0.45–0.70 working) | `[EXTERNAL - PENDING ACQUISITION]` | JPC coke-rate primary | EXTERNAL_DATA_REQUIRED (then DERIVABLE) |
| **Non-coking coal intensity (Coal-DRI)** | t/t steel | null (1.4–1.6 working) | `[EXTERNAL - PENDING ACQUISITION]` | CEEW primary | EXTERNAL_DATA_REQUIRED (then DERIVABLE) |
| **Scrap-EAF gross scrap charge** | t/t steel | null (1.06–1.14 working) | `[EXTERNAL - PENDING ACQUISITION]` | = 1 / metallic yield (88–94%); yield anchor still pending (registry keeps it EXTERNAL_PENDING until the yield is source-confirmed) | DERIVABLE (once yield anchored) |
| **DRI ore intensity** | t/t steel | 1.40 (working) | `[EXTERNAL - PENDING ACQUISITION]` | mass balance from ore Fe grade; MIDREX/CEEW anchor | DERIVABLE (with external anchor) |

Do NOT apply ML to: steel-route learning rates, future CAPEX/OPEX series, SEC
improvement, technology lifetime, existing tech-wise capacity, asset vintages,
fuel/resource prices — all DO_NOT_USE_ML, EXTERNAL_DATA_REQUIRED, or DERIVABLE
(see decision matrix).

---

## 2. Scientific Audit & Acquisition Status of Disputed Parameters

| Disputed Parameter | Specification Value | Original Class | Correct Classification | Status / Action |
| :--- | :--- | :--- | :--- | :--- |
| **H2 Electrolysis Intensity** | 55 MWh / t $\text{H}_2$ | `[V4]` | `[V4]` | **Retain**: Stated in Vol. 4 p. 104. |
| **Steel H2 System Scope** | Steel-specific $H2Steel_t$ | `[PROJECT PROPOSAL]` | `[PROJECT PROPOSAL]` | **Scoped**: Restrict electrolysis power to steel-allocated hydrogen ($Elec_{H2,steel,t} = H2AllocatedToSteel_t \times 55$). |
| **Plant Load Factor (PLF)** | 80% uniform | `[V4]` | `[V4]` (Mode A) / `[PROJECT PROPOSAL]` (Mode B) | **Retain for Mode A**: Investment capacity scaling assumption per Vol. 4 p. 108. |
| **S-Curve Demand Saturation**| 450 kg finished steel/capita | `[V4]` | `[V4]` | **Preserved**: Stated saturation ceiling for finished steel consumption. |
| **Crude-to-Finished Yield** | Null / Configurable | `[V4]` | `[PROJECT PROPOSAL / EXTERNAL PENDING]` | **Source-Data Gap**: Not stated anywhere in Vol. 4. |
| **Pre-2024 Steel Stock** | 1.8 Gt | `[PROJECT PROPOSAL]` | `[PROJECT PROPOSAL]` | **Sensitivity Check**: Excluded from core EOL scrap equations; retained only as optional sensitivity check. |
| **Steel EOL Scrap Formulation**| Pure Cohort Integration | `[PROJECT PROPOSAL]` | `[PROJECT PROPOSAL]` | **Core Equation**: EOL scrap generated from 1990–2023 cohorts plus post-2024 cohorts. |
| **Mode A Naming** | Benchmark Consistency Diagnostic Mode | `[PROJECT PROPOSAL]` | `[PROJECT PROPOSAL]` | **Renamed**: Named "Benchmark consistency / constrained diagnostic mode". |
| **TIMES Model Wording** | Inspired by TIMES | `[TIMES]` | `[TIMES]` | **Updated**: "Multi-period MILP formulation inspired by TIMES structure." |
| **H2-DRI-EAF CAPEX** | USD 850 / t | `[EXTERNAL]` | `[EXTERNAL - PENDING ACQUISITION]` | **Pending**: Pending acquisition of IEA/CEEW dataset files in `data/external/`. |
| **BF-BOF CAPEX** | USD 650 / t | `[EXTERNAL]` | `[EXTERNAL - PENDING ACQUISITION]` | **Pending**: Pending acquisition of IEA dataset files in `data/external/`. |

---

## 3. Core Parameter Registry

### 3.1 Macroeconomic and Demand Boundaries

| Parameter | Unit | Scenario | Year | Value | Classification | Source Reference |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Population** | Million | All | 2020 | 1,347 | `[V4]` | Vol. 4, Annexure I |
| **Population** | Million | All | 2025 | 1,411 | `[V4]` | Vol. 4, Annexure I |
| **Population** | Million | All | 2050 | 1,596 | `[V4]` | Vol. 4, Annexure I |
| **Population** | Million | All | 2075 | 1,621 | `[V4]` | Vol. 4, Annexure I |
| **Population (2070)** | Million | All | 2070 | 1,616 | `[DERIVED]` | Interpolated (Not [V4]) |
| **Real GDP Growth** | % | All | 2025–50 | 7.0 (avg) | `[V4]` | Vol. 4, Annexure I |
| **Real GDP Growth** | % | All | 2050–70 | 3.6 (avg) | `[V4]` | Vol. 4, Annexure I |
| **Crude Steel Demand** | Mt | CPS & NZS | 2024 | 144.29 | `[V4]` | Vol. 4, p. 64 |
| **Crude Steel Demand** | Mt | CPS & NZS | 2050 | 624.00 | `[V4]` | Vol. 4, p. 63 Table 3.1 |
| **Crude Steel Demand** | Mt | CPS & NZS | 2070 | 821.00 | `[V4]` | Vol. 4, p. 63 Table 3.1 |
