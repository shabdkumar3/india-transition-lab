# STEP 15 COMPLETION REPORT — PATHWAY EXPLAINABILITY & DIAGNOSTICS

**Model:** India Steel Transition Model (NITI Aayog Vol.4-preserving framework)
**Status:** COMPLETE 2026-08-14
**Hard Stop:** DO NOT IMPLEMENT STEP 16

---

## 1. What Step 15 Delivered

### 1.1 Diagnostic Module (`src/steel_model/diagnostics/`)
| File | Purpose |
|---|---|
| `pathway_record.py` | Technology × year records with UNAVAILABLE flags |
| `shift_detection.py` | Documented thresholds for technology shifts |
| `driver_decomposition.py` | 9-driver vocabulary, evidence, confidence, no causality |
| `cost_diagnostics.py` | TotalEffectiveCost decomposition; scrap_cost = UNAVAILABLE |
| `constraint_diagnostics.py` | Available/used/slack/binding; pressure = used/available |
| `crossover.py` | Cost crossover (only complete economics) |
| `narrative.py` | Structured pathway explanations (JSON schema) |
| `vol4_integration.py` | Links Vol.4 differences to diagnostic evidence |
| `ablation_interpretation.py` | Makes layer statuses explicit |
| `plots.py` | 6 compact diagnostic plots |

### 1.2 Runner Script
`scripts/step15_diagnostics.py` → `data/diagnostics/`

### 1.3 Test Suite (54 new tests)
| Module | Tests |
|---|---|
| test_explainability.py | 12 |
| test_driver_decomposition.py | 14 |
| test_constraint_diagnostics.py | 10 |
| test_cost_crossover.py | 7 |
| test_explainability_data_limits.py | 11 |

### 1.4 Documentation (4 new)
- `EXPLAINABILITY_SPEC.md` — full specification
- `PATHWAY_DIAGNOSTICS.md` — actual diagnostic outputs
- `EXPLAINABILITY_VALIDATION.md` — validation report
- `STEP15_COMPLETION_REPORT.md` — this file

### 1.5 Updated Documentation (5 files)
- `MODEL_FORMULATION.md` — Step 15 diagnostic layer specification
- `ARCHITECTURE.md` — diagnostics package + runner
- `VALIDATION_PLAN.md` — diagnostic validation rules
- `RESEARCH_RULES.md` — Step 15 diagnostic rules
- `CHANGELOG.md` — Step 15 entry

---

## 2. Verification Status

| Check | Result |
|---|---|
| `python -m pytest -q` | **397 passed** (343 pre-existing + 54 new) |
| `python -c "import steel_model"` | Clean import |
| Baseline objective | 506,663.0862 M USD (byte-for-byte invariant) |
| Mode B objective | 506,663.0862 M USD (identical to Mode A) |
| Diagnostic run | 1,377,757.03 M USD (flip to 100% BF-BOF) |
| Deployment ablation | Infeasible (confirmed) |
| Diagnostics runner | Generates all 10 output files + 6 plots |
| No NaN/Inf | Verified |
| No fake zero-cost | Verified |
| Deterministic | Verified (2× run match) |
| All data limits preserved | Verified |

---

## 3. Key Diagnostic Findings

### 3.1 The Cornered Mix is Explained, Not Fixed
- Control run: 100% Scrap-EAF (2024–2070)
- **Dominant driver:** Scrap-EAF scrap intensity = EXTERNAL_PENDING (null) → scrap cost term absent
- **Evidence:** Diagnostic config (scrap intensity 1.08 t/t) flips mix to 100% BF-BOF, objective → 1,377,757 M USD
- **Cost decomposition:** Scrap-EAF cost = 387 USD/t (missing scrap cost); BF-BOF = 589 USD/t; NG-DRI-EAF = 643 USD/t

### 3.2 No Technology Shifts Detected
- Cornered mix → no year-over-year share changes above 5 pp threshold
- Shift detection correctly identifies zero shifts (thresholds documented)
- Framework ready for when data unlocks meaningful dynamics

### 3.3 Constraint Pressures
- Capacity pressure = 0% for all routes (availability factor 0.90 provides headroom)
- Deployment constraints: not active (no NCAP limits in baseline)
- Scrap constraint: N/A (scrap intensity null → no scrap consumption tracked)
- Resource pressure: low (bounded [0,1])

### 3.4 Cost Crossovers
- BF-BOF vs NG-DRI-EAF: BF-BOF consistently cheaper (no crossover)
- All pairs involving Scrap-EAF: NOT_COMPARABLE (scrap_cost = UNAVAILABLE)
- All pairs involving H2-DRI/Coal-DRI: NOT_COMPARABLE (CAPEX/FOM EXTERNAL_PENDING)

### 3.5 Vol.4 Differences Linked to Diagnostics
| Vol.4 Metric | Model | Vol.4 | Status | Diagnostic Link |
|---|---|---|---|---|
| Tech mix 2070 | 100% Scrap | ~40% Scrap / 50% H2 / 10% BF+CCS | MATERIAL_DIFFERENCE | Missing scrap cost + free fleet + no CCUS |
| Scrap share | 100% | 30–40% | MATERIAL_DIFFERENCE | Scrap intensity EXTERNAL_PENDING |
| CO2 intensity | 0.05 tCO2/t | 0.66 tCO2/t (NZS) | MATERIAL_DIFFERENCE | Cornered mix + no CCUS |
| Green H2 | 0 Mt | 13–28 Mt | NOT_COMPARABLE | H2-DRI not represented (EXTERNAL_PENDING) |
| Final energy | 27 Mtoe | 155 Mtoe (NZS) | NOT_COMPARABLE | Captive boundary missing |
| Investment | N/A | 6.1 T USD (NZS) | NOT_COMPARABLE | Industry vs steel, annualised vs overnight |

---

## 4. Ablation Status (Explicit)

| Layer | Implemented | Functional | Status Text |
|---|---|---|---|
| CONTROL | Yes | Yes | Baseline economics-available subset |
| SCRAP (Mode B) | Yes | **No** | VACUOUS — scrap intensity null → constraint never binds |
| DEPLOYMENT | Yes | **No** | INFEASIBLE — zero existing per-route capacity under lead times |
| LEARNING | Yes | **No** | DEFERRED — steel learning rates EXTERNAL_PENDING |
| M1 | Yes | **No** | REAL DATA ABSENT — 0 real electrolyser cost observations |

---

## 5. Data Gaps Remaining (Unresolved → Not Fabricated)

| Gap | Status | Impact |
|---|---|---|
| Scrap-EAF scrap intensity | EXTERNAL_PENDING | Cornered mix; scrap cost = UNAVAILABLE |
| Route-level existing capacity | EXTERNAL_PENDING | Free fleet replacement; deployment infeasible |
| H2-DRI-EAF full-plant economics | EXTERNAL_PENDING | Route not represented; H2 = 0 |
| Coal-DRI-EAF/IF economics | EXTERNAL_PENDING | Routes disabled |
| Steel-route learning rates | EXTERNAL_PENDING | Learning layer deferred |
| M1 b_elec | DEFERRED | No real electrolyser cost data |
| CCUS representation | NOT_IMPLEMENTED | NZS BF-BOF share assumes CCS |

**All gaps documented. None fabricated.**

---

## 6. Scientific Status Preservation

| Output | Pre-Step15 | Post-Step15 | Rule |
|---|---|---|---|
| Tech mix | D | D | Diagnostics explain but don't fix corner |
| System cost | C | C | Scrap/coal/VOM still missing |
| CO2/electricity | C | C | Derived from degenerate mix |
| H2 = 0 | B | B | "Not represented" never "unattractive" |
| Shift detection | — | A | New capability, thresholds documented |

**No D/C upgraded to A** simply because diagnostics exist.

---

## 7. Hard Stop Enforcement

**STEP 16 NOT IMPLEMENTED.**

Per Step 15 §17–§18:
- No new optimizer
- No ML decision system
- No causal inference model
- No replacement for MILP
- Stop after STEP15_COMPLETION_REPORT.md

---

## 8. Final Deliverable Inventory

| Artifact | Present |
|---|---|
| `src/steel_model/diagnostics/` (10 files) | �� |
| `scripts/step15_diagnostics.py` | �� |
| `data/diagnostics/` (10 CSV/JSON + 6 plots) | �� |
| `tests/test_explainability.py` | �� |
| `tests/test_driver_decomposition.py` | �� |
| `tests/test_constraint_diagnostics.py` | �� |
| `tests/test_cost_crossover.py` | �� |
| `tests/test_explainability_data_limits.py` | �� |
| `EXPLAINABILITY_SPEC.md` | �� |
| `PATHWAY_DIAGNOSTICS.md` | �� |
| `EXPLAINABILITY_VALIDATION.md` | �� |
| `STEP15_COMPLETION_REPORT.md` | �� |
| Updated: MODEL_FORMULATION.md, ARCHITECTURE.md, VALIDATION_PLAN.md, RESEARCH_RULES.md, CHANGELOG.md | �� |

---

## 9. Next Steps (When Data Arrives)

Re-run `scripts/step15_diagnostics.py` and re-classify:
1. Scrap-EAF scrap intensity → unlocks scrap cost → re-evaluates cost competitiveness
2. Route-level existing capacity → enables deployment layer → constrains NCAP
3. H2-DRI full-plant economics → enables route → adds technology option
4. Steel learning rates → activates learning layer → endogenous CAPEX decline
5. M1 b_elec → activates M1 layer → electrolyser cost trajectory

Until then: **STOP.**