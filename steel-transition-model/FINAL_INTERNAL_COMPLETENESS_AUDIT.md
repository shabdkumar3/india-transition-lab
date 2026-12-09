# FINAL INTERNAL COMPLETENESS AUDIT

**Phase 19 — Internal Scientific Completeness / Data Closure**
**Repository:** `D:\niti\steel-transition-model`
**Date:** 2026-08-15
**Status:** COMPLETE — full validation passes; official Mode A baseline invariant
**Audit module:** `src/steel_model/audit/completeness.py`
**Deliverables:** `ECONOMIC_COMPLETENESS_AUDIT.md`,
`data/completeness/PARAMETER_COMPLETENESS_MATRIX.csv/.json`,
`tests/test_internal_completeness.py`

---

## 0. Verification baseline

- Official Mode A baseline: **506,663.08615429624 M USD** (invariant, re-verified
  by the Step-18 runner before its scenario matrix: `CONTROL_CPS = CONTROL_NZS =
  506663.08615429624`).
- Full research test suite: **449 tests pass** (unchanged by Phase 19).
- Phase-19 additions: **16 new tests pass** (`tests/test_internal_completeness.py`).
- `import steel_model` works.
- No scientific module was changed for the web layer; no MILP equation, Vol.4 datum,
  or frozen parameter was modified in Phase 19.

---

## 1. Technology completeness

Per-route state (Phase K), derived from provenance, not asserted:

| Route | Optimiser state | Why |
|---|---|---|
| BF-BOF | **PARTIALLY_COMPLETE** | coking coal missing (EXTERNAL_PENDING; 0.89 only via opt-in IMC-2021 override) + iron ore 1.45 EXTERNAL_PENDING-under-allowance |
| Coal-DRI-EAF | **NOT_REPRESENTED** | full-plant economics *recorded* (freeze file), coal term unresolved |
| Coal-DRI-IF | **NOT_REPRESENTED** | full-plant economics *recorded* (freeze file), coal term unresolved |
| NG-DRI-EAF | **PARTIALLY_COMPLETE** | iron ore 1.40 EXTERNAL_PENDING-under-allowance |
| H2-DRI-EAF | **NOT_REPRESENTED** | full-plant CAPEX EXTERNAL_PENDING (electrolyser split only FROZEN) |
| Scrap-EAF | **PARTIALLY_COMPLETE** | scrap intensity EXTERNAL_PENDING |

No route silently disappears: every route carries an explicit eligibility state, and
the UI/result layer reports NOT REPRESENTED / DATA-LIMITED rather than
"unattractive". No route currently claims ECONOMICALLY_COMPLETE.

## 2. Economics completenessSee `ECONOMIC_COMPLETENESS_AUDIT.md`. Summary: two routes (NG-DRI-EAF and
H2-DRI-EAF) have all *numeric* terms present, but neither is provenance-complete:
NG-DRI-EAF is demoted because an entered intensity (iron ore 1.40) is
EXTERNAL_PENDING-under-allowance, while H2-DRI-EAF's full-plant CAPEX/FOM are
themselves EXTERNAL_PENDING. No route reports a comparable total cost. Missing
terms, required sources, and interpretation effects are itemised per route (§3 of
the economics audit). VOM is a documented EXTERNAL_PENDING absence across all
routes.

## 3. Resource completeness

- **Iron ore:** present with values for all routes; BF-BOF 1.45 and DRI-route 1.40
  enter under explicit EXTERNAL_PENDING allowance (not promoted).
- **Coking coal (BF-BOF):** EXTERNAL_PENDING in the shared registry; the 0.89 t/t
  IMC-2021 promotion is an opt-in override in the candidate config only.
- **Non-coking coal (Coal-DRI):** EXTERNAL_PENDING; per-t-DRI basis cannot be
  converted to per-t-steel without a resolved DRI charge ratio.
- **Natural gas (NG-DRI-EAF):** 10.7 GJ/t FROZEN (V4).
- **Scrap:** EXTERNAL_PENDING for Scrap-EAF (bounds 1.00–1.15 t/t scenario-tested);
  other routes carry V4 scrap shares.
- **Electricity:** present for all routes (0.05–0.70 MWh/t range), DERIVED/V4.
- **Hydrogen:** 0.055 t H2/t steel FROZEN (V4 p.65); electrolysis electricity is a
  system-level parameter (55 MWh/t H2, V4 p.65), not embedded in the route.

## 4. Scrap completeness (Phase B)

- Industry-confirmed pure-scrap-EAF gross charge range **1.05–1.15 t/t**.
  (The Step-18 scenario study uses a wider test band 1.00–1.15 t/t; the 1.00 low
  bound is a widened test bound, not industry evidence.)
- **No promotable point value**: worldsteel 0.88/0.71 t/t are blended recycled-EAF
  route values (boundary mismatch); the 92.5% yield derivation is not source-backed;
  the diagnostic 1.08 override remains diagnostic-only.
- Every downstream path (registry, audit matrix, Step-18 scenarios, UI) reports the
  value as EXTERNAL_PENDING — never zero, never a frozen point estimate.

## 5. Fleet completeness (Phase D)

- Aggregate context FROZEN: BF ≈ 95.8 Mt (hot-metal basis, GSI/MoS Sept-2024),
  EAF ≈ 36.61 Mt, IF ≈ 68.8 Mt (1,032 units).
- Plant-level evidence recorded for SAIL (19.676 MTPA crude; 23.07 MTPA hot metal
  across 28 BFs), RINL Vizag 7.3, Tata Steel Ltd India 20.6, JSPL 9.6 crude
  (BF 7.3 + DRI 3.12), NMDC Nagarnar 3.0; 12 BF plants carry documented vintages.
- **Route-level crude-capacity split remains a GAP**: JPC Annual Statistics 2024-25
  is gated; EAF feedstock split (gas-DRI vs coal-DRI vs scrap) is not tabulated, so
  NG_DRI_EAF / Scrap_EAF / Coal_DRI_EAF cannot be separated.
- `existing_capacity_per_route_mt` stays 0.0 in the model input with
  `existing_data_available = False`; fleet scenarios are exercised via the Step-18
  runner's scenario registry, not by editing the mathematical model.
- `route_transition_interpretability = FALSE` remains honest.
- Unknown vintages are NOT inferred.

## 6. H2-DRI completeness (Phase E)

- **Interface exists and is clean**: the electrolyser component is FROZEN separately
  (`CAPEX_H2DRI_ELECTROLYSER_LOW/HIGH`, `CAPEX_ELECTROLYSER_CENTRAL`,
  `OPEX_ELECTROLYSER`), and the full-plant CAPEX
  (`CAPEX_ANNUALISED_H2_DRI_EAF_PLANT`) is EXTERNAL_PENDING (source null,
  confidence PENDING).
- The audit computes and reports the hydrogen component (0.055 t/t × 1,900 USD/t =
  104.5 USD/t) but suppresses the total comparable cost.
- **M1 remains OFF** until this interface is scientifically sound; electrolyser
  learning must not be applied to full-plant CAPEX.

## 7. M1 data status (Phase F)

- No consolidated, source-backed historical electrolyser dataset
  (year / technology / cumulative capacity / cost / currency / base year / boundary)
  could be assembled from primary public sources. IEA/IRENA/Hydrogen-Council numbers
  are projections or partial and do not meet RULE ZERO.
- **M1 = DEFERRED.** No synthetic data, no fit. The web UI's M1 gate blocks
  activation.

## 8. Deployment completeness (Phase G)

- No defensible India-specific numerics for construction lead time, annual new
  capacity, or project pipeline were established from authoritative sources.
- Deployment parameters remain **PROJECT_PROPOSAL / DEFERRED**, exercised only inside
  Mode B deployment bounds with explicit labels.

## 9. Policy completeness (Phase H)

Verified Mode B rules are source-backed and unchanged:

- **CPS:** Coal-DRI-IF no new capacity after 2030; H2-DRI-EAF available from 2035.
- **NZS:** Coal-DRI-IF no new capacity after 2030; H2-DRI-EAF from 2030;
  NG-DRI-EAF no new capacity after 2040; BF-BOF no new capacity after 2060.
- **Not added** (no source evidence): carbon price, emissions cap, hard scrap floor,
  Coal-DRI-EAF cutoff (Gate B not approved).
- Green-electricity numeric parameters for H2 remain unresolved unless separately
  sourced; electrolysis electricity (55 MWh/t H2, V4 p.65) is the sole FROZEN input.

## 10. Provenance integrity

- The provenance gate is strict: EXTERNAL_PENDING/UNKNOWN values fail the config load
  unless explicitly allowed or overridden — never silent (verified in
  `src/steel_model/optimization/model.py` + run pipeline).
- Every matrix row carries provenance + classification from the same taxonomy
  (FROZEN_EXTERNAL | FROZEN_DERIVED | PROJECT_PROPOSAL | EXTERNAL_PENDING | UNKNOWN |
  DEFERRED); no value is promoted by the audit layer.
- Source, page/table, boundary and confidence are preserved where recorded; missing
  provenance renders as UNKNOWN, never inferred.

## 11. Null/zero audit (Phase I)

Searched for `None → 0`, `missing → 0`, `EXTERNAL_PENDING → 0`, `UNKNOWN → 0`, and
implicit PLF conversions (`Production/0.80`, capacity-from-production):

- The only intended `0.0` substitution is **VOM**, which is a documented
  EXTERNAL_PENDING absence flagged in the registry and the audit (`vom_status`).
- The `0.80` PLF appears in the engine only as (a) an explicit **rejection** —
  `asset_validator.py` raises on any asset record whose notes contain
  "0.80 plf derivation" (capacity-from-production via 0.80 is an unsupported
  derivation); (b) a documented conceptual distinction
  (`technologies/validator.py` note: PLF investment scaling vs physical
  availability); (c) the schema's `plf_cost_scaling` config field (investment cost
  scaling, not capacity-from-production); and (d) the DRI charge-ratio conflict
  comment in `uncertainty/pathway.py` (0.61 vs 0.80). **No `Production/0.80`
  capacity derivation is applied anywhere.**
- Three `or 0.0` fallbacks exist in reporting layers only, and are acceptable:
  `benchmark/plots.py` (Vol.4 comparison bars, chart titled DATA-LIMITED),
  `diagnostics/driver_decomposition.py` (cost-component decomposition of a solved
  run, where every component is populated by the solve), and the audit module's own
  guarded carbon/total arithmetic (inside `is not None` guards or a
  `complete=True` branch no route currently reaches). None touches the parameter
  registry.
- Phase-19 test `test_no_missing_value_reported_as_zero` proves at the deliverable
  level that the set of missing values in memory equals the set of `null` values in
  the exported JSON — no coercion anywhere in the export path.

## 12. Mode A/B consistency (Phase J)

- Single source of truth: `configs/optimization/baseline.yaml` economics +
  `configs/resources/steel_intensities.yaml` + `configs/technologies/*.yaml` tech
  cards + `data/external/external_parameter_freeze.yaml`. Mode A, Mode B CPS/NZS, and
  all Step-18 uncertainty scenarios load the same canonical registries; scenario
  differences enter only through explicit overrides.
- Stale `configs/resources/steel_intensities_data_closed.yaml` exists on disk as a
  documented round-1 artifact but is **never referenced by the engine or audit
  module** (verified by grep and by a Phase-19 test scanning `src/`). The candidate
  `baseline_data_closed.yaml` / `mode_a_data_closed.yaml` configs are opt-in only and
  inject the 0.89 coking-coal override explicitly via `intensity_overrides`.

## 13. Scenario consistency (Phase L)

Step-18 runner re-executed the full uncertainty-bounded matrix:

- 24 valid scenarios + 2 controls (CPS × NZS; 2 scrap × 2 DRI × 3 fleet).
- **Feasibility rate 1.0** (24/24 feasible).
- Controls reproduce the official baseline byte-for-byte
  (506,663.08615429624 M USD).
- All scenarios recorded in `data/uncertainty/pathway_scenarios.csv/.json` with
  solver status, objective, technology mix, H2, electricity, scrap, coal, gas, CO2,
  investment, data completeness and interpretability fields.

## 14. Current robust conclusions (Phase M)

Re-answered A–F from the regenerated study (fraction-of-tested-scenarios language):

- **A — Scrap-EAF dominance:** does NOT survive defensible scrap-intensity bounds
  (mean 2050 share 0.000 across tested scenarios; previously 100% in the baseline
  corner due to the missing scrap-cost term).
- **B — Coal-DRI-IF dominance:** CONDITIONALLY_ROBUST — mean 2050 share 0.251
  (min −0.000, max 0.527) across tested scenarios (DRI charge alternatives + CEEW
  economics). Scenario result, NOT a frozen parameter conclusion.
- **C — Fleet effect:** materially moves system cost — within-family objective spread
  8.2–10.6 % (FLEET_ALTERNATIVE 8.2 %, FLEET_CENTRAL 8.9 %, FLEET_CONSERVATIVE
  10.6 %).
- **D — CPS-stable:** BF-BOF ROBUST (presence 1.00, mean share 0.749, min 0.473,
  max 1.000).
- **E — NZS-stable:** BF-BOF ROBUST (identical stats under NZS).
- **F — Unresolved-dependent:** H2-DRI-EAF, Coal-DRI-EAF, route-level fleet split
  (`route_transition_interpretability` stays FALSE), Coal-DRI-IF full-plant economics
  (CEEW EXTERNAL, scenario-exercised, not frozen), scrap availability (dynamic scrap
  parameters PROJECT_PROPOSAL).

Classifications (overall): BF-BOF **ROBUST**; Coal-DRI-IF **CONDITIONALLY_ROBUST**;
Coal-DRI-EAF, NG-DRI-EAF, H2-DRI-EAF, Scrap-EAF **UNRESOLVED**. No "probability"
language is used anywhere — only "fraction of tested scenarios".

## 15. Current unresolved conclusions

1. Scrap-EAF scrap intensity — pure-route point value unpromotable (bounds only).
2. DRI charge ratio (IBM vs CEEW conflict) — no additional primary source resolved it.
3. Route-level fleet split (EAF feedstock; IF DRI share) — JPC FY25 gated.
4. H2-DRI-EAF full-plant economics — electrolyser split only is FROZEN.
5. Coal-DRI-IF/EAF full-plant economics — recorded EXTERNAL, not optimisation-eligible.
6. M1 learning (b_elec) — no real historical electrolyser dataset.
7. India-specific deployment dynamics — PROJECT_PROPOSAL/DEFERRED.
8. Green-electricity numeric parameters for H2 — unresolved unless sourced.
9. Dynamic scrap parameters — PROJECT_PROPOSAL.

## 16. Exact remaining external evidence needed

| # | Evidence | Source type | What it unlocks |
|---|---|---|---|
| 1 | Pure-scrap-EAF gross scrap charge / metallic yield (India or comparable) | Primary plant/worldsteel route-specific | Promote Scrap-EAF scrap intensity |
| 2 | DRI share of IF metallic charge + EAF feedstock split | JPC Annual Statistics 2024-25; IBM IMYB; CEEW | Resolve IBM-vs-CEEW conflict; per-t-steel coal intensity |
| 3 | JPC FY25 route-level crude capacity split | JPC (gated portal) | Close fleet split; interpretability → TRUE |
| 4 | H2-DRI full-plant CAPEX/FOM (shaft + EAF + BOP/EPC) | Vendor/EIA/engineering estimate with boundary | H2-DRI-EAF costed; expose electrolyser-vs-plant cleanly |
| 5 | Historical electrolyser cost vs cumulative GW (actuals) | IEA GHR / IRENA / OEM disclosures | M1 fit (b_elec) |
| 6 | India-specific construction lead time / annual capacity additions | MoS/JPC/company ARs | Deployment bounds |
| 7 | Green electricity price for India H2 | NITI/IEA/CERC filings | H2 cost corner |
| 8 | Dynamic scrap availability (EOL, collection, yield) | CEEW/worldsteel/TERI | Scrap supply constraints |

---

## Appendix A — Phase-19 test inventory (`tests/test_internal_completeness.py`, 16 tests)

- Matrix construction (dimensions, taxonomy, provenance equality)
- No missing→zero (deliverable-level set equality; Scrap-EAF scrap; BF-BOF coal;
  VOM documented absence; H2-DRI CAPEX not promoted)
- Route eligibility (states; no disappearance; no ECONOMICALLY_COMPLETE claimed)
- Economic completeness consistency (flag ↔ eligibility; total suppression;
  hydrogen component computed while total suppressed; prices from config)
- Stale-config guardrails (no `*_data_closed.yaml` in `src/`; live registry is the
  source of truth; stale artifact unused)
- Export deliverables (CSV + JSON written; JSON structure)

Baseline invariance, M1 gating, EXTERNAL_PENDING gating, Mode A invariance, and
scenario reproducibility are covered by the pre-existing suite (449 tests).

## Appendix B — Deliverables

| Deliverable | Path |
|---|---|
| Completeness audit module | `src/steel_model/audit/completeness.py`, `__init__.py` |
| Parameter completeness matrix | `data/completeness/PARAMETER_COMPLETENESS_MATRIX.csv` |
| Parameter completeness matrix (JSON) | `data/completeness/PARAMETER_COMPLETENESS_MATRIX.json` |
| Economic completeness audit | `ECONOMIC_COMPLETENESS_AUDIT.md` |
| Phase-19 tests | `tests/test_internal_completeness.py` |
| Uncertainty study outputs (re-run) | `data/uncertainty/pathway_scenarios.csv/.json`, `robustness_metrics.json`, `plots/` |
