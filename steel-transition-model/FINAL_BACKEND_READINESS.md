# FINAL BACKEND READINESS

**Phase 25D — Final Backend Closure**
**Repository:** `D:\niti\steel-transition-model`
**Status:** COMPLETE — backend readiness classified per module with exact
blockers; machine-readable in `FINAL_PARAMETER_READINESS_MATRIX.csv/.json`
(99 parameters).

---

## 1. Readiness taxonomy (six buckets, enforced)

| Bucket | Count (99 parameters) |
|---|---|
| FROZEN | 56 |
| CANDIDATE | 18 |
| SCENARIO | 0 |
| PROJECT_PROPOSAL | 8 |
| EXTERNAL_PENDING | 17 |
| DEFERRED | 0 |

Notes:
- "SCENARIO" bucket currently empty because scenario alternatives (scrap
  bounds, electrolyser bounds, NITI anchors) are classified CANDIDATE /
  recorded in the evidence ledger rather than as model-input scenarios —
  consistent with prior phases' labelling.
- "DEFERRED" is a route-level label (Coal-DRI-EAF), not a parameter-level one;
  it is documented in the completeness matrix and route reports.

## 2. Module-by-module readiness

| Module | Status | Blockers (exact) |
|---|---|---|
| **MILP / optimizer** | READY (frozen, deterministic) | none — equations frozen; HiGHS |
| **Official Mode A** | READY — objective 506,663.08615429624 M USD OPTIMAL | none |
| **Mode B policy (CPS/NZS)** | READY (config-traceable) | green-electricity numeric EXTERNAL_PENDING |
| **Resource prices** | READY (IEA-2020 frozen, USD) | India-specific electricity/gas price split EXTERNAL_PENDING |
| **Route economics (3 enabled)** | READY (FROZEN) | VOM absence documented |
| **Coal-DRI-EAF economics** | CANDIDATE (CAPEX anchor) / DEFERRED (full plant) | coal term EXTERNAL_PENDING; charge ratio DEFERRED |
| **H2-DRI-EAF economics** | CANDIDATE (CAPEX anchor) / disabled — **India H2_STATUS = EMERGING / PILOT / NOT_YET_COMMERCIAL** (MoS 7 pilots, Rs 455 crore till FY2029-30; PIB PRID 2113589) | full-plant FOM/VOM; no commercial Indian H2 plant fleet; pilot capacity excluded from fleet |
| **Scrap intensity** | FROZEN evidence (1.05) / model input EXTERNAL_PENDING | Indian route-specific point value |
| **Scrap availability** | EXPLICITLY UNCONSTRAINED + flagged | collection-rate / supply series |
| **Fleet (JPC aggregates)** | CLOSED (200.333 / 152.180 Mt) | plant vintages + mixed-producer route split |
| **M1** | **DATASET READY / NOT FITTED (Phase 25E)** — 15/15 Nature SD pairs pass the final compatibility test (tech/year/cost-boundary/capacity-metric); boundary = system-level >=1 MWe, USD/kW, USD 2024; 3 IEA/IRENA rows (USD 2018/2019) excluded from fit set | estimator NOT fitted: IEA capacity-vintage break at 2020 (SC-14) affects 2/15 pairs; IEEE ISGT Asia 2023 companion gated |
| **Emissions** | READY (V4 + CEA 0.727) | none (carbon price = 0 documented non-rule) |
| **Provenance layer** | READY (strict gate) | none |
| **Benchmark / Vol.4** | READY (boundary-labelled) | India-specific CAPEX/FOM studies |

## 3. Parameter-level readiness (from FINAL_PARAMETER_READINESS_MATRIX.json)

- **FROZEN (56):** official route economics (9), resource prices (7),
  V4/DERIVED intensities and emissions (~33), JPC fleet (10), electrolyser
  CAPEX/OPEX (2), grid factor + Vogl electricity (2) etc.
- **CANDIDATE (18):** coking coal 0.89 t/t (IMC-2021), scrap 1.05 t/t
  (Xylia-2018), Coal-DRI CAPEX/FOM (freeze), electrolyser India VRE 2035,
  H2 storage bounds, NITI Aayog CAPEX anchors (ledger), H2-DRI-EAF plant CAPEX.
- **PROJECT_PROPOSAL (8):** discount rate 8%, availability 0.9 ×3, lifetime
  25 yr, start years ×3.
- **EXTERNAL_PENDING (17):** DRI coal intensities (×2), ore intensities
  (under allowance, ×3 + live rows), scrap model input, VOM (documented
  absence), H2-DRI full-plant FOM, levelised H2-DRI cost, Vogl
  production cost, etc.

Every CANDIDATE and EXTERNAL_PENDING parameter carries an explicit blocker
string in the readiness matrix — no undocumented unknown exists.

## 4. Economically complete routes

**None.** No route passes the strict provenance-complete economics test
(Phase-19/20 conclusion, unchanged). The three enabled routes are
PARTIALLY_COMPLETE (frozen economics + pending-under-allowance intensities);
the three non-represented routes are NOT_REPRESENTED / CANDIDATE.

## 5. Overall backend status

**BACKEND_READY_WITH_SCIENTIFIC_CAVEATS.**

Rationale:
- The model is deterministic, reproducible, fully tested, and the official
  baseline is frozen and invariant — it is ready to *run* and to *interpret
  with stated caveats*.
- It is NOT BACKEND_READY_FOR_PRODUCTIZATION because three routes are not
  economically comparable (Coal-DRI-EAF full economics, H2-DRI-EAF full
  economics, Scrap-EAF scrap input), and M1 is not fitted.
- **Phase 25D improvements:** the M1 cost-boundary blocker is resolved
  (system-level, USD 2024, verified against the actual databases); scrap
  availability is now physically quantified (100% Scrap-EAF infeasible;
  scrap-route bounded ~20-26% of production); India fuel price ranges are
  quantified as scenario cross-checks; DRI coal intensity derivable as a
  0.44-0.88 t/t SCENARIO range.
- Every caveat is explicit, classified, and machine-readable — nothing is
  silently missing.
