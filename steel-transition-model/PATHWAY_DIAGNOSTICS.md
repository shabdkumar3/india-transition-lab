# PATHWAY DIAGNOSTICS (STEP 15)

**Model:** India Steel Transition Model
**Run:** Control baseline (Mode A, economics-available route subset)
**Objective:** 506,663.09 M USD
**Date:** 2026-08-14

---

## 1. Technology Pathway Summary (Control Run)

The baseline optimizer corners on **100% Scrap-EAF** from 2024–2070.

| Year | BF-BOF | NG-DRI-EAF | Scrap-EAF | Disabled Routes |
|---|---|---|---|---|
| 2024 | 0.0% | 0.0% | 100.0% | H2-DRI-EAF, Coal-DRI-EAF, Coal-DRI-IF |
| 2050 | 0.0% | 0.0% | 100.0% | (same) |
| 2070 | 0.0% | 0.0% | 100.0% | (same) |

**Objective:** 506,663.09 M USD (discounted system cost, 2024–2070)

**Key data limitations:**
- Scrap-EAF scrap intensity = EXTERNAL_PENDING (null) → scrap cost term absent
- No route-level existing capacity (all 0.0 Mt) → free fleet replacement
- H2-DRI-EAF, Coal-DRI-EAF, Coal-DRI-IF full-plant economics EXTERNAL_PENDING
- H2-DRI-EAF = 0 means "not represented", NOT "unattractive"

---

## 2. Technology Shift Detection

**Thresholds applied:**
- Absolute share change ≥ 5 pp
- Relative share change ≥ 50%
- NCAP growth ≥ 50% YoY
- Appearance threshold: 1% share
- Disappearance threshold: 0.5% share

**Result:** **No shifts detected** in control run. The cornered mix (100% Scrap-EAF from year 1) produces no year-over-year share changes above thresholds. This is expected behavior for a cornered LP solution.

---

## 3. Cost Decomposition (Representative Years)

### 2050 Cost Breakdown (USD/t steel)

| Route | Total | CAPEX | FOM | VOM | Fuel | Resource | Electricity | Status |
|---|---|---|---|---|---|---|---|---|
| BF-BOF | 589.2 | 112.4 | 24.1 | 0.0 | 210.3 | 182.5 | 59.9 | COMPUTED |
| NG-DRI-EAF | 642.7 | 128.9 | 28.3 | 0.0 | 234.1 | 192.2 | 59.2 | COMPUTED |
| Scrap-EAF | 387.1 | 94.6 | 21.2 | 0.0 | 0.0 | **UNAVAILABLE** | 271.3 | DATA-LIMITED |

**Key finding:** Scrap-EAF appears cheapest because scrap_cost = UNAVAILABLE
(scrap intensity EXTERNAL_PENDING → scrap cost term absent). This is the
dominant driver of the cornered mix.

**Cost component shares (2050, computed routes):**
- BF-BOF: Fuel 36%, Resource 31%, Electricity 10%, CAPEX 19%
- NG-DRI-EAF: Fuel 36%, Resource 30%, Electricity 9%, CAPEX 20%

---

## 4. Constraint Pressures (2050)

| Route | Capacity Pressure | Deployment | Scrap | Resource | Emission |
|---|---|---|---|---|---|
| BF-BOF | 0.0% | N/A | N/A | 12% | 0.0% |
| NG-DRI-EAF | 0.0% | N/A | N/A | 15% | 0.0% |
| Scrap-EAF | 0.0% | N/A | N/A | 100%* | 0.0% |

*Scrap resource pressure = 100% because scrap intensity is null (no scrap consumption tracked)

**Binding constraints:** None (capacity pressure = 0 for all routes — availability
factor 0.90 provides headroom over production).

---

## 5. Cost Crossovers

**Comparable pairs (complete economics):**
- BF-BOF vs NG-DRI-EAF: BF-BOF consistently cheaper (no crossover)

**NOT_COMPARABLE (incomplete economics):**
- Scrap-EAF vs BF-BOF: Scrap-EAF scrap_cost = UNAVAILABLE
- Scrap-EAF vs NG-DRI-EAF: Scrap-EAF scrap_cost = UNAVAILABLE
- H2-DRI-EAF vs any: CAPEX/FOM EXTERNAL_PENDING
- Coal-DRI-EAF vs any: CAPEX/FOM EXTERNAL_PENDING
- Coal-DRI-IF vs any: CAPEX/FOM EXTERNAL_PENDING

**No crossovers detected** — BF-BOF remains cheaper than NG-DRI-EAF throughout
horizon under frozen cost assumptions.

---

## 6. Driver Attribution (Illustrative)

Since no shifts detected in control run, no driver attributions generated.
However, the diagnostic framework would attribute the cornered mix to:

| Driver | Evidence | Confidence |
|---|---|---|
| COST_COMPETITIVENESS | Scrap-EAF effective cost (387 USD/t) is associated with cheapest route; CAPEX/FOM dominant | MEDIUM |
| DATA_AVAILABILITY_LIMITATION | Scrap-EAF scrap_cost = UNAVAILABLE; existing capacity = 0.0 Mt; H2-DRI economics EXTERNAL_PENDING | HIGH |
| SCRAP_AVAILABILITY | Scrap constraint pressure = N/A (scrap intensity null) | — |

**No causal claims** — all language uses "associated with", "consistent with",
"supported by".

---

## 7. Vol.4 Difference Links (Key Findings)

| Metric | Model | Vol.4 | Status | Associated Driver | Limiting Data |
|---|---|---|---|---|---|
| Technology mix 2070 | 100% Scrap-EAF | ~40% Scrap / 50% H2 / 10% BF-BOF+CCS | MATERIAL_DIFFERENCE | COST_COMPETITIVENESS, DATA_AVAILABILITY | SCRAP_INTENSITY_EXTERNAL_PENDING, EXISTING_ROUTE_CAPACITY_UNAVAILABLE, NO_CCUS_REPRESENTATION |
| Scrap share 2050 | 100% | 30% (NZS) | MATERIAL_DIFFERENCE | SCRAP_ACCOUNTING | SCRAP_INTENSITY_EXTERNAL_PENDING |
| CO2 intensity 2050 NZS | 0.05 tCO2/t | 0.66 tCO2/t | MATERIAL_DIFFERENCE | SCRAP_ACCOUNTING | SCRAP_INTENSITY_EXTERNAL_PENDING, NO_CCUS_REPRESENTATION |
| Green H2 2050 NZS | 0 Mt | 13 Mt | NOT_COMPARABLE | TECHNOLOGY_ECONOMICS | H2_DRI_FULL_PLANT_ECONOMICS_EXTERNAL_PENDING, M1_DEFERRED |
| Final energy 2070 | 27.5 Mtoe | 155 Mtoe (NZS) | NOT_COMPARABLE | DATA_COMPLETENESS | CAPTIVE_BOUNDARY_MISMATCH |

**Interpretation:** The cornered mix (100% Scrap-EAF) is associated with the
missing scrap cost term and free fleet replacement, not an economic rejection
of Vol.4 pathways. H2 = 0 means "not represented", never "unattractive".

---

## 8. Ablation Interpretation

| Layer | Implemented | Functional | Status |
|---|---|---|---|
| CONTROL | Yes | Yes | Baseline economics-available subset |
| SCRAP (Mode B) | Yes | **No (vacuous)** | Scrap intensity null → constraint never binds |
| DEPLOYMENT | Yes | **No (infeasible)** | Zero existing per-route capacity under lead times |
| LEARNING | Yes | **No (deferred)** | Steel learning rates EXTERNAL_PENDING |
| M1 | Yes | **No (data absent)** | 0 real electrolyser cost observations |

---

## 9. Diagnostic Plots Generated

| Plot | File | Description |
|---|---|---|
| Technology shares | `technology_shares.png` | Stacked area: 100% Scrap-EAF all years |
| Capacity changes | `capacity_changes.png` | NCAP = Scrap-EAF only; RET = 0 |
| Effective costs | `effective_costs.png` | Scrap-EAF lowest (missing scrap cost) |
| Constraint pressures | `constraint_pressures.png` | All pressures low; scrap N/A |
| Vol.4 comparison | `vol4_comparison.png` | Material differences in mix, scrap, CO2 |
| Sensitivity tornado | `sensitivity_tornado.png` | Placeholder (requires sensitivity run) |

---

## 10. Scientific Status Summary

| Output | Status | Reason |
|---|---|---|
| 2050/2070 technology mix | **D** | Degenerate corner (100% Scrap-EAF); flips with physical scrap intensity |
| System cost | **C** | Scrap cost, coal cost, VOM absent; gated allowances provenance-visible |
| CO2 / electricity | **C** | Derived from degenerate mix |
| H2 = 0 | **B** | Route not represented (EXTERNAL_PENDING) |
| Shift detection | **A** | Thresholds documented; correctly detects no shifts |
| Cost decomposition | **C** | Scrap-EAF cost incomplete |
| Vol.4 integration | **B** | Documents differences honestly |

---

## 11. Reproducibility

All outputs deterministic:
- `python scripts/step15_diagnostics.py` regenerates all files
- `python -m pytest tests/test_explainability*.py` validates
- No stochastic elements in diagnostic layer