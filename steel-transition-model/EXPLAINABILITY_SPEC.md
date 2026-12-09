# EXPLAINABILITY SPECIFICATION (STEP 15)

**Model:** India Steel Transition Model (NITI Aayog Vol.4-preserving framework)
**Status:** COMPLETE 2026-08-14

---

## 1. Purpose

This document specifies the **Pathway Explainability & Diagnostics** layer — a
transparent diagnostic system that explains *why the optimizer chose this
pathway* from actual model results, without replacing the MILP, without
causal inference, and without ML decision-making.

**Core principle:** ML estimates parameters. OPTIMIZATION MAKES SYSTEM
DECISIONS. This layer INTERPRETS the decisions.

---

## 2. Scope

The diagnostic layer produces:

1. **Technology Pathway Record** — per technology × year machine-readable
   record of all model outputs with explicit UNAVAILABLE flags
2. **Technology Shift Detection** — documented thresholds for significant
   changes (appearance, disappearance, share change, capacity
   acceleration, retirement)
3. **Driver Decomposition** — controlled vocabulary of 9 driver categories
   with evidence and confidence levels, no causal claims
4. **Cost Diagnostics** — TotalEffectiveCost decomposition per route/year
   with Scrap-EAF scrap_cost = UNAVAILABLE
5. **Constraint Pressure** — available/used/slack/binding per constraint
   with pressure = used/available (no division by zero)
6. **Cost Crossover** — only for routes with complete economics
7. **Pathway Narrative Generator** — structured JSON explanations
8. **Vol.4 Integration** — connects benchmark differences to diagnostics
9. **Ablation Interpretation** — makes layer statuses explicit
10. **Compact Diagnostic Plots** — 6 focused figures

---

## 3. Data Structures

### 3.1 PathwayRecord (per technology × year)

| Field | Type | Status |
|---|---|---|
| technology | str | REQUIRED |
| year | int | REQUIRED |
| production_mt | float | ENABLED routes only |
| share | float | ENABLED routes only |
| installed_capacity_mt | float | ENABLED routes only |
| new_capacity_mt | float | ENABLED routes only |
| retired_capacity_mt | float | ENABLED routes only |
| effective_cost_usd_per_t | float | Where computable |
| capex_contribution_usd_per_t | float | Where computable |
| fom_contribution_usd_per_t | float | Where computable |
| vom_contribution_usd_per_t | float | Where computable |
| fuel_contribution_usd_per_t | float | Where computable |
| resource_contribution_usd_per_t | float | Where computable |
| electricity_contribution_usd_per_t | float | Where computable |
| carbon_contribution_usd_per_t | float | Where computable |
| deployment_constraint_binding | bool | Where applicable |
| scrap_constraint_binding | bool | Where applicable |
| resource_pressure | float | Where meaningful |
| emission_pressure | float | Where meaningful |
| learning_effect | float | Where applicable |
| data_completeness | str | ALWAYS populated |
| provenance | str | REQUIRED |

**Disabled routes:** production, share, capacity, cost fields = None;
data_completeness = "ROUTE_DISABLED_EXTERNAL_PENDING"

### 3.2 TechnologyShift

| Field | Type |
|---|---|
| technology | str |
| year | int |
| shift_type | APPEARANCE\|DISAPPEARANCE\|SHARE_INCREASE\|SHARE_DECREASE\|NCAP_ACCELERATION\|RETIREMENT |
| magnitude | float |
| previous_value | float |
| current_value | float |
| threshold_used | float |
| confidence | HIGH\|MEDIUM\|LOW |

### 3.3 DriverAttribution

| Field | Type |
|---|---|
| driver | From controlled vocabulary (9 categories) |
| evidence | str (non-empty, no causal claims) |
| confidence | HIGH\|MEDIUM\|LOW |
| supporting_data | Dict |

**Driver Vocabulary:**
- COST_COMPETITIVENESS
- EXISTING_ASSET_RETIREMENT
- RESOURCE_AVAILABILITY
- SCRAP_AVAILABILITY
- DEPLOYMENT_CONSTRAINT
- EMISSIONS_CONSTRAINT
- LEARNING_EFFECT
- DEMAND_GROWTH
- DATA_AVAILABILITY_LIMITATION

---

## 4. Thresholds (Documented, Not Hard-Coded)

| Threshold | Value | Rationale |
|---|---|---|
| share_change_abs | 0.05 (5 pp) | Material share change |
| share_change_rel | 0.50 (50%) | Relative change significance |
| ncap_growth_threshold | 0.50 (50%) | Capacity acceleration |
| min_share_for_appearance | 0.01 (1%) | Detect new technology |
| disappearance_threshold | 0.005 (0.5%) | Detect phase-out |

All thresholds are in `ShiftThresholds` dataclass with validation.

---

## 5. Cost Decomposition Rules

For each enabled route × year:

```
TotalEffectiveCost = CAPEX_contrib + FOM + VOM + Fuel + Resource + Electricity + Carbon
```

Where:
- CAPEX_contrib = discount_factor × annualised_CAPEX
- FOM+VOM = discount_factor × (FOM + VOM)
- Fuel = Σ resource_price × res_use for {coking_coal, non_coking_coal, natural_gas}
- Resource = Σ resource_price × res_use for {iron_ore, scrap, ...}
- Electricity = electricity_route price × res_use
- Carbon = 0 (baseline has no carbon price)

**Scrap-EAF special handling:** scrap_cost_status = UNAVAILABLE (scrap
intensity is EXTERNAL_PENDING). Never silently treated as zero.

**Disabled routes:** All cost fields = None; status = UNAVAILABLE.

---

## 6. Constraint Pressure Rules

For each constraint type:

```
pressure = used / available   (only if available > 0)
slack = available - used
binding = (slack <= 1e-6 and available > 0)
```

Constraints monitored:
- Capacity-activity: ACT <= availability × CAP
- Deployment: NCAP <= NCAPLimit (if set)
- Scrap balance: RES_scrap <= usable_scrap (Step 9 only)
- Resource: aggregate pressure (bounded [0,1])
- Emissions: intensity pressure relative to base 2.54 tCO2/t

**No division by zero:** Returns None when denominator <= 0.

---

## 7. Cost Crossover Rules

Only compare routes when:
- Both enabled in baseline
- Same cost basis (annualised CAPEX + FOM+VOM + resource)
- Same units (USD/t)
- Complete economics (no EXTERNAL_PENDING)

If incomplete → NOT_COMPARABLE with documented limitation.

---

## 8. Evidence & Language Rules

**MANDATORY:**
- Every MATERIAL driver attribution must have non-empty evidence
- Evidence must NOT contain: "because", "caused by", "due to", "proves"
- Evidence MUST use: "consistent with", "associated with", "supported by", "may", "could", "suggests"
- Confidence levels: HIGH (reproducible counterfactual), MEDIUM (documented mechanism), LOW (hypothesis)

**NO CAUSAL CLAIMS** — this is an interpretation layer, not causal inference.

---

## 9. Data Limitation Handling

The following limitations are explicitly surfaced in every record:

| Limitation | Affected Routes | data_completeness Flag |
|---|---|---|
| SCRAP_INTENSITY_EXTERNAL_PENDING | Scrap-EAF | �� |
| CAPEX_EXTERNAL_PENDING | H2-DRI-EAF, Coal-DRI-EAF, Coal-DRI-IF | �� |
| FOM_EXTERNAL_PENDING | H2-DRI-EAF, Coal-DRI-EAF, Coal-DRI-IF | �� |
| EXISTING_ROUTE_CAPACITY_UNAVAILABLE | All enabled routes | �� |
| ROUTE_DISABLED_EXTERNAL_PENDING | H2-DRI-EAF, Coal-DRI-EAF, Coal-DRI-IF | �� |

No fake zero-cost terms from missing data. Missing = UNAVAILABLE.

---

## 10. Vol.4 Integration

For each MATERIAL_DIFFERENCE or NOT_COMPARABLE row in Step 14 benchmark:
- Identify associated drivers from diagnostics
- List limiting data
- Note active constraints
- Produce structured interpretation linking model config → source inputs → missing inputs → constraints → definition differences

---

## 11. Ablation Statuses

| Layer | Status | Functional? | Key Limitation |
|---|---|---|---|
| CONTROL | Implemented | Yes | SCRAP_INTENSITY_EXTERNAL_PENDING, EXISTING_ROUTE_CAPACITY_UNAVAILABLE |
| SCRAP | Implemented | No (vacuous) | SCRAP_INTENSITY_EXTERNAL_PENDING |
| DEPLOYMENT | Implemented | No (infeasible) | EXISTING_ROUTE_CAPACITY_UNAVAILABLE |
| LEARNING | Implemented | No (deferred) | STEEL_LEARNING_RATES_EXTERNAL_PENDING, M1_B_ELEC_DEFERRED |
| M1 | Implemented | No (data absent) | ELECTROLYSER_COST_DEPLOYMENT_DATA_ABSENT |

---

## 12. Output Files (data/diagnostics/)

| File | Content |
|---|---|
| pathway_records.csv/.json | 282 records (6 routes × 47 years) |
| technology_shifts.csv/.json | Detected shifts with thresholds |
| driver_attributions.csv/.json | Evidence-backed drivers |
| cost_decomposition.csv/.json | Cost components per route/year |
| constraint_pressures.csv/.json | Available/used/slack/binding |
| crossovers.csv/.json | Cost crossover detection |
| narratives.csv/.json | Structured pathway explanations |
| vol4_difference_links.csv/.json | Vol.4 differences → diagnostics |
| ablation_status.csv/.json | Ablation layer interpretation |
| plots/*.png | 6 compact diagnostic plots |

---

## 13. Reproducibility

All diagnostics are deterministic:
- Same inputs → identical pathway records, cost decomposition, pressures, shifts, narratives
- Verified by test_deterministic_reproducibility
- No stochastic elements in diagnostic layer