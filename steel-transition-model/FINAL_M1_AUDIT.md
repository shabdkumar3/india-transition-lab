# FINAL M1 AUDIT

**Phase 25D — Final Backend Closure, updated Phase 25E (final evidence pack)**
**Repository:** `D:\niti\steel-transition-model`
**Status:** COMPLETE — M1 pairing discipline and readiness are explicitly
resolved; **final compatibility test passed (Phase 25E); M1 dataset READY,
estimator NOT FITTED (deferred).**

---

## 1. Dataset inventory

`data/external/m1/electrolyser_cost_deployment.csv` — **60 rows**, all
`M1_ANCHOR_ONLY` (no row is promoted/frozen; enforced by
`tests/test_backend_guardrails.py`).

| Component | Count | Source |
|---|---|---|
| Cost observations | 18 | 15 Nature Scientific Data 2025 (Vatankhah Ghadim et al., DOI 10.1038/s41597-025-05951-4) annual means + 3 IEA/IRENA parameter rows |
| Deployment anchors | 42 | IEA Global Hydrogen Review 2024 tracking (2020–2024 totals + ALK/PEM/Other split) + IEA GHR 2021 chart (2015–2019 technology split, extracted from the official chart data) |
| **Paired rows (cost + tech-compatible capacity)** | **18** | 15 Nature-SD point pairs + 3 IEA/IRENA |

Technology coverage: Alkaline (2015–2022 cost), PEM (2015–2023 cost), SOEC /
Other / Unknown / Total deployment anchors only.

## 1b. Phase 25E — final compatibility test (RESOLVED)

`M1_FINAL_DATASET.csv` / `M1_FINAL_AUDIT.csv` (Phase 25E) record the final
compatibility test on the four required dimensions — **technology, year, cost
boundary, capacity metric, cumulative capacity**:

| Metric | Phase 25E verdict |
|---|---|
| COST_DATASET_READY | **TRUE** — 18 cost rows; 15 Nature SD system-level USD 2024 rows verified EXACT (4dp) vs Zenodo 16417026 V2.0 |
| DEPLOYMENT_DATASET_READY | **TRUE** — 42 IEA anchors, tech-split cumulative capacity 2015–2024 |
| PAIRED_DATASET_READY | **TRUE** — 15/15 Nature SD pairs pass technology/year/cost-boundary/capacity-metric/cumulative-capacity compatibility; ≥15 threshold met |
| M1_READY | **FALSE — NOT_FITTED** — dataset meets the ≥15 compatible-pair criterion, but the estimator is NOT fitted: (a) IEA capacity-vintage break at 2020 (SC-14) affects 2/15 pairs; (b) IEEE ISGT Asia 2023 companion per-row component detail gated; (c) standing rule — no fit without a fully resolved deployment series |
| FITTED | **NOT_FITTED** — no learning-curve fit performed; M1 may affect ONLY CAPEX_electrolyser (test-enforced) |

New Phase 25E guardrails enforce: exactly 15 vetted pairs (in_fit_set=TRUE),
all 4 compatibility dimensions TRUE, base_year 2024, capacity matches IEA
anchor to 1e-6, and the 3 IEA/IRENA rows (USD 2018/2019) stay out of the fit
set.

## 2. Pairing discipline (Gap 1 — verified, not assumed)

The pairing rule — **ALK cost ↔ ALK capacity; PEM cost ↔ PEM capacity; never a
tech-specific cost with total or unrelated capacity** — is now mechanically
enforced:

- every paired row's technology is Alkaline or PEM;
- the paired capacity equals the corresponding technology-year IEA deployment
  anchor to 1e-6 (e.g. ALK 2015 cost pairs with 0.13377 GW = the ALK 2015
  anchor; PEM 2023 with 0.30 GW);
- no interpolated/extrapolated rows exist (observation_type restricted to
  historical_snapshot / historical_parameter / historical_parameter_bounds /
  deployment_anchor);
- every cost row carries currency + base year.

## 3. Boundary audit (stack vs system) — RESOLVED (Phase 25D)

The Phase 25D evidence-acquisition pass closed this gap with primary sources:

1. **Exact value verification.** All 15 Nature-SD rows were verified to 4
   decimal places against the official database (Zenodo record 16417026 V2.0,
   "coding-friendly cost database V1.0", CAPEX-Alkaline/PEM Electrolysis
   sheets, `Actual_CAPEX_mean` rows) — downloaded and checked this phase.
2. **Boundary definition (Nature SD 2025 methods, page-verified).** "all cost
   values are expressed in USD per kW (for CAPEX)… and are inflation-adjusted
   to 2024 USD"; scope = ALK/PEM electrolysers of capacity ≥1 MWe.
3. **CAPEX = full system** (authors' companion methodology, Appl. Energy
   2025): includes equipment + infrastructure + installation (engineering,
   startup, commissioning) + electrical interconnection — i.e. SYSTEM-level,
   not stack-only.
4. **Independent cross-check — Bühler & Möst 2024** (IJHE 89:105-116; the
   supplementary database was downloaded this phase: SI-1 Data Model, 549
   CAPEX entries with explicit Stack/System/Plant level tags). System-level
   AEL/PEM CAPEX for the same years match the Nature actuals in magnitude
   (e.g. AEL 2020 USD 750-1200 vs Nature 984; PEM 2020 USD 1000-1750 vs
   Nature 1217; PEM 2022 USD 1000-1450 vs Nature 1235).

**Base-year correction applied:** the 15 Nature rows previously stored
`base_year` = observation year; the database standardises all values to
**USD 2024**, so the M1 CSV rows now carry `base_year = 2024` (corrected this
phase; confidence HIGH). `M1_BOUNDARY_AUDIT.csv` records the per-row
classification (18 rows).

Residual (non-blocking for boundary): the IEEE ISGT Asia 2023 companion paper
(the source of the Actual_CAPEX series) is gated, so per-row component
composition is not independently page-verified; the boundary is confirmed by
the 3 converging lines of evidence above.

## 4. Readiness (exact, not inflated)

| Metric | State |
|---|---|
| COST_DATASET_READY | TRUE (18 obs., currency + base-year tagged) |
| DEPLOYMENT_DATASET_READY | TRUE (42 anchors, tech-split 2015–2023, IEA source) |
| PAIRED_DATASET_READY | **CONDITIONAL** (18 pairs ≥ 15 numeric threshold; boundary verified system-level USD 2024 for the 15 Nature pairs — Phase 25D; residual: IEEE companion gated + IEA capacity vintage break at 2020, SC-14) |
| M1_READY | **FALSE — M1 DEFERRED, NOT FITTED** |

The M1 estimator (`src/steel_model/ml/`) remains inert: `test_m1_guardrails.py`
enforces that M1 cannot activate in Mode A, cannot run without the learning
loop, cannot modify full H2-DRI plant CAPEX, and cannot run on synthetic data.
No M1 fit is performed in this phase.

## 5. What remains to declare M1 ready

- The IEEE ISGT Asia 2023 companion paper (page-verification of the per-row
  component composition of the Actual_CAPEX series).
- Explicit handling of the IEA capacity-vintage break at 2020 (SC-14).
- Base-year harmonisation of the 3 IEA/IRENA rows (USD 2019) to USD 2024 if
  they are included in a future fit.
- No fit is performed this phase. The M1 learning parameter may then affect
  **only** CAPEX_electrolyser — never the DRI shaft, EAF, BOP, or full plant
  CAPEX (interface rule enforced by
  `test_m1_cannot_modify_full_h2dri_capex_directly`).

## 6. Conclusions

1. The deployment metric is now verified from official IEA chart data (no
   pixel-reading; CSV extracted from the official page).
2. Pairing discipline is mechanically guarded.
3. M1 remains honestly DEFERRED on the boundary-audit blocker; the next
   evidence required is the per-row cost-boundary confirmation.
