# EXPLAINABILITY VALIDATION (STEP 15)

**Model:** India Steel Transition Model
**Validation Date:** 2026-08-14
**Test Suite:** 54 new tests + 343 existing = **397 passed**

---

## 1. Validation Framework

The diagnostic layer is validated across 5 test modules:

| Test Module | Tests | Coverage |
|---|---|---|
| test_explainability.py | 12 | Core pipeline, pathway records, shifts, cost conservation, Vol.4 integration, ablation |
| test_driver_decomposition.py | 14 | Vocabulary enforcement, evidence rules, Scrap-EAF/H2-DRI handling, no causal claims |
| test_constraint_diagnostics.py | 10 | Slack, binding, pressure, no div/0, scrap/deployment constraints |
| test_cost_crossover.py | 7 | Detection, NOT_COMPARABLE, year range, ordering consistency |
| test_explainability_data_limits.py | 11 | Data limitation flags, no fake zeros, determinism, ablation surfacing |

**Total new tests:** 54 (all passing)

---

## 2. Invariant Checks

### 2.1 Baseline Objective Invariance
- **Expected:** 506,663.08615429624 M USD
- **Actual:** Byte-for-byte identical
- **Test:** `test_baseline_objective_invariant`

### 2.2 Deterministic Reproducibility
- Running diagnostics twice produces identical outputs
- Pathway records, cost decomposition, pressures, shifts all match
- **Test:** `test_deterministic_reproducibility`

### 2.3 No NaN/Inf in Outputs
- All diagnostic outputs free of NaN/Inf
- Cost decomposition, constraint pressures validated
- **Test:** `test_no_nan_or_inf_in_outputs`

### 2.4 Cost Decomposition Conservation
- Sum of cost components ≈ TotalEffectiveCost (within $1/t)
- Verified for all enabled routes × years
- **Test:** `test_cost_decomposition_conservation`

### 2.5 No Division by Zero
- Constraint pressures: pressure = used/available only when available > 0
- Deployment pressure: handles None and zero limits
- Scrap pressure: handles missing scrap engine
- **Tests:** `test_no_division_by_zero_in_pressures`, `test_deployment_pressure_no_division_by_zero`

### 2.5 No Fake Zero-Cost Terms
- Scrap-EAF scrap_cost_status = UNAVAILABLE (not 0)
- Disabled routes: CAPEX/FOM = None (not 0)
- **Tests:** `test_no_fake_zero_scrap_cost_in_objective`, `test_no_fake_zero_capex_for_disabled_routes`, `test_no_fake_zero_fom_for_disabled_routes`

---

## 3. Data Limitation Handling

### 3.1 Explicit Limitation Flags
All pathway records carry `data_completeness` string:

| Limitation | Routes | Verified |
|---|---|---|
| SCRAP_INTENSITY_EXTERNAL_PENDING | Scrap-EAF | `test_scrap_eaf_scrap_intensity_flagged` |
| ROUTE_DISABLED_EXTERNAL_PENDING | H2-DRI-EAF, Coal-DRI-EAF, Coal-DRI-IF | `test_h2_dri_economics_flagged`, `test_coal_dri_routes_flagged` |
| EXISTING_ROUTE_CAPACITY_UNAVAILABLE | All enabled | `test_existing_fleet_unavailable_flagged` |
| CAPEX_EXTERNAL_PENDING | Disabled routes | `test_all_data_limitations_documented` |
| FOM_EXTERNAL_PENDING | Disabled routes | `test_all_data_limitations_documented` |

### 3.2 Ablation Status Surfaces Limitations
- SCRAP: SCRAP_INTENSITY_EXTERNAL_PENDING
- DEPLOYMENT: EXISTING_ROUTE_CAPACITY_UNAVAILABLE
- LEARNING: STEEL_LEARNING_RATES_EXTERNAL_PENDING, M1_B_ELEC_DEFERRED
- M1: ELECTROLYSER_COST_DEPLOYMENT_DATA_ABSENT
- **Test:** `test_ablation_statuses_surface_limitations`

---

## 4. Driver Decomposition Validation

### 4.1 Vocabulary Enforcement
- 9 controlled drivers only
- Invalid driver → ValueError
- **Test:** `test_driver_vocabulary_enforced`

### 4.2 Confidence Levels
- Only HIGH/MEDIUM/LOW accepted
- Invalid → ValueError
- **Test:** `test_confidence_levels_enforced`

### 4.3 Evidence Requirements
- Empty/whitespace evidence → ValueError
- **Test:** `test_no_attribution_without_evidence`

### 4.4 No Causal Language
- Evidence must NOT contain: "because", "caused by", "due to", "proves"
- Evidence MUST contain: "consistent with", "associated with", "supported by", "may", "could", "suggests"
- **Test:** `test_no_causal_language_in_evidence`

### 4.5 Scrap-EAF / H2-DRI Handling
- SCRAP_AVAILABILITY driver checks scrap_pressure
- COST_COMPETITIVENESS checks cost structure
- DATA_AVAILABILITY_LIMITATION always added when gaps exist
- **Tests:** `test_scrap_eaf_missing_cost_handling`, `test_h2_dri_not_represented`, `test_data_availability_limitation_driver_always_present`

---

## 5. Constraint Diagnostics Validation

| Check | Test |
|---|---|
| All routes×years present | `test_all_routes_years_present` |
| Capacity pressure = used/available | `test_capacity_pressure_valid` |
| Binding when slack ≤ 1e-6 | `test_capacity_binding_status` |
| Deployment pressure no div/0 | `test_deployment_pressure_no_division_by_zero` |
| Deployment binding logic | `test_deployment_binding` |
| Scrap pressure in MODE A (None) | `test_scrap_pressure_when_scrap_engine_active` |
| Resource pressure bounded [0,1] | `test_resource_pressure_bounded` |
| Emission pressure bounded | `test_emission_pressure_bounded` |
| Disabled routes = None | `test_disabled_routes_have_none_pressures` |
| Slack non-negative | `test_constraint_slack_non_negative` |

---

## 6. Cost Crossover Validation

| Check | Test |
|---|---|
| Detection runs | `test_crossover_detection_runs` |
| Structure valid | `test_crossover_structure` |
| Scrap-EAF → NOT_COMPARABLE | `test_not_comparable_for_scrap_eaf` |
| Disabled routes not compared | `test_not_comparable_for_disabled_routes` |
| Crossover year in range | `test_crossover_year_in_range` |
| Ordering actually flips | `test_cost_ordering_consistency` |
| No crossover when costs equal | `test_no_crossover_when_costs_equal` |

---

## 7. Shift Detection Validation

| Check | Test |
|---|---|
| Runs without error | `test_shift_detection_runs` |
| Thresholds documented | `test_shift_thresholds_documented` |
| No shifts in cornered mix (correct) | Manual verification |

**Thresholds (explicit, not hard-coded):**
- share_change_abs = 0.05 (5 pp)
- share_change_rel = 0.50 (50%)
- ncap_growth_threshold = 0.50 (50%)
- min_share_for_appearance = 0.01 (1%)
- disappearance_threshold = 0.005 (0.5%)

---

## 8. Vol.4 Integration Validation

| Check | Test |
|---|---|
| Links produced for MATERIAL/NOT_COMPARABLE | `test_vol4_integration` |
| Each link has interpretation | `test_vol4_integration` |
| Status propagated | `test_vol4_integration` |

---

## 9. Ablation Interpretation Validation

| Layer | Expected Status | Test |
|---|---|---|
| CONTROL | functional | `test_ablation_interpretation` |
| SCRAP | vacuous (VACUOUS) | `test_ablation_interpretation` |
| DEPLOYMENT | infeasible (INFEASIBLE) | `test_ablation_interpretation` |
| LEARNING | deferred (DEFERRED) | `test_ablation_interpretation` |
| M1 | data absent (REAL DATA ABSENT) | `test_ablation_interpretation` |
| Limiting factors surfaced | SCRAP/DEPLOY/LEARN/M1 | `test_ablation_statuses_surface_limitations` |

---

## 10. Narrative Generation Validation

| Check | Test |
|---|---|
| Runs without error | `test_narrative_generation` |
| Interpretation status in {INTERPRETABLE, DIAGNOSTIC, DATA_LIMITED, NOT_COMPARABLE} | `test_narrative_generation` |

---

## 11. Full Suite Results

```
397 passed in 23.25s
```

Breakdown:
- 343 pre-existing tests (Steps 1-14)
- 54 new Step 15 tests
- All passing

---

## 12. Scientific Status Preservation

The diagnostic layer **does not upgrade** scientific status:

| Output | Pre-Step15 Status | Post-Step15 Status | Note |
|---|---|---|---|
| Technology mix | D | D | Diagnostics explain corner but don't fix it |
| System cost | C | C | Cost decomposition still incomplete |
| CO2/electricity | C | C | Derived from degenerate mix |
| H2 = 0 | B | B | Still "not represented" |
| Shift detection | — | A | New: thresholds documented, working |

**Rule enforced:** Do not upgrade D/C to A simply because diagnostics exist.

---

## 13. Final Validation Checklist

- [x] `python -m pytest -q` → 397 passed
- [x] `python -c "import steel_model"` → imports cleanly
- [x] Baseline run → objective 506,663.0862 M USD
- [x] Mode B run → objective 506,663.0862 M USD
- [x] Diagnostic run → objective 1,377,757.03 M USD
- [x] Deployment ablation → infeasible
- [x] `scripts/step15_diagnostics.py` → generates all outputs
- [x] No NaN/Inf in any diagnostic output
- [x] No fake zero-cost terms from missing data
- [x] No unsupported causal narratives in evidence
- [x] No change to baseline objective
- [x] Deterministic output (verified 2×)
- [x] All missing-data statuses preserved in records
- [x] STEP15_COMPLETION_REPORT.md written