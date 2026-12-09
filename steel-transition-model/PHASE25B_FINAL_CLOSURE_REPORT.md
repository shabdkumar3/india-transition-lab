# PHASE 25B FINAL CLOSURE REPORT
## India Steel Transition Model — Evidence-Based Closure
**Date:** 2026-08-16

**Phase 24A baseline (verified, unchanged):** 478 tests pass; `import steel_model`
OK; official Mode A baseline **506,663.08615429624 M USD** (invariant); JPC
capacity 200.333 Mt / production 152.180 Mt / OTHER-EAF 9.323 Mt.

Phase 25B is an **evidence closure exercise** — no parameter was promoted to
FROZEN. Scientific status was made maximally informative for each gap.

---

## 1. Final status table

| Gap | Status | What is now known | What remains | Exact next evidence |
|---|---|---|---|---|
| 1. Coal-DRI charge (IF) | **SCENARIO_ALTERNATIVES** | Four verified evidence classes: IBM national avg ~40% DRI; CEEW 2024 cluster ~12.5% scrap (30 plants, Bellary/Raipur/Raigarh); BigMint FY2025 59% DRI; technical lit 70-80% DRI. Different populations — no single route-specific point promotable | A route-specific per-tonne-crude-steel charge-ratio table with the model boundary; plant-level charge-mix disclosures | Official IBM/MoS route-specific (DRI-IF / coal-DRI-EAF) charge table; 2-3 compatible plant charge-mix disclosures for a source-backed weighted range |
| 1b. Coal-DRI charge (EAF) | **DEFERRED** | No defensible EAF-specific DRI charge ratio exists | Route cannot be costed with a charge basis | EAF-specific charge studies; IF data NOT borrowed (rule applied) |
| 2. Coal-DRI-EAF economics | **PARTIALLY_CLOSED (CAPEX anchor) / FULL-PLANT DEFERRED** | NEW: NITI Aayog 2026 "Financing Needs" (Vol.9, Feb 2026) Coal-based DRI-EAF capital cost **69,750 INR million/Mt** (2025 prices, ~840 USD/t) + BF-BOF 73,385 — official Indian source, CANDIDATE (not frozen; boundary unverified). CEEW 2023 aggregate figures recorded as context (USD 283B CAPEX / 8.8B OPEX / 9.5B EE-measures). Brief's "USD 362m" lead INVALIDATED (SC-13) | Full-plant FOM/VOM with exact boundary; route-level ore/coal intensities; page-verified overnight vs annualised boundary | NITI Aayog Vol.9 full PDF page verification; Indian DRI-EAF DPR/EPC/peer-reviewed CAPEX with boundary |
| 3. H2-DRI-EAF full economics | **EXTERNAL_PENDING** | Claimed H2-DRI-EAF 69,750 INR/Mt from NITI Aayog **NOT verified** (only BF-BOF/Coal-DRI-EAF/NG-DRI-EAF rows located — SC-12). No single 2024-2025 component-level study located; only uncited ranges (electrolyser 350-600 USD/kWe; shaft 300-500 USD/t; EAF 100-150 USD/t; storage 10-50 USD/kg). IEA GHR 2024 electrolyser CAPEX boundary corroborates frozen 452 USD/kWe. Electrolyser CAPEX/OPEX stay FROZEN (IEA p.108); full-plant remains null | Full-plant overnight CAPEX, FOM, VOM component split; H2 storage/conditioning bounds | Vogl 2018 full text Tables 1/2; IEA/IRENA component CAPEX table with single boundary; NITI Aayog Vol.9 confirmation whether an H2-DRI-EAF row exists at all |
| 4. M1 electrolyser dataset | **DEFERRED / NOT_READY** (deployment side materially strengthened) | **COST_DATASET_READY = TRUE** (15 Nature SD 2025 annual means, 2015-2023). **DEPLOYMENT_DATASET_READY = PARTIAL**: verified IEA cumulative installed capacity (year-end, dedicated water electrolysis excl. chlor-alkali) — total 0.33/0.57/0.70/1.39 GW (2020-2023) + ~2.0 GW (2024); technology split 2020-2023 (ALK 200/370/400/840 MW; PEM 110/150/240/300 MW; Other 20/50/60/250 MW) sums match totals exactly. **PAIRED_DATASET_READY = FALSE**: 7 technology-compatible pairs (ALK 2020-22, PEM 2020-23) < 15. 17 deployment anchors added to the M1 CSV (18 -> 35 rows); 7 cost rows now carry tech-specific capacity. M1 NOT fitted; use_m1_electrolyser_learning=false; no synthetic data | 8 pre-2020 Nature SD cost observations unpaired (2015-2019); per-row stack-vs-system boundary; single currency/base-year normalization | Pre-2020 technology-specific cumulative capacity (IEA GHR 2021/2022 technology tables, IRENA deployment stats, or a peer-reviewed experience-curve paper reproducing the 2015-2019 ALK/PEM split) |

## 2. Scientific conclusions (robustness re-check)

- **A. Scrap-EAF:** unaffected in Phase 25B; the 1.05 t/t FROZEN_EXTERNAL
  scrap intensity (Xylia et al. 2018, Table 2 p.1063) remains. No scrap-floor,
  no carbon price added.
- **B. Coal-DRI-IF:** remains CONDITIONALLY_ROBUST under the retained
  scenario alternatives (DRI_IBM 0.40 / DRI_CEEW 0.875). No single charge
  point promotable; scenarios unchanged.
- **C. Route-level fleet:** Phase 24A closure untouched — national route
  capacity/production source-backed (JPC via MoS AR 2025-26 Annexure IV/V);
  plant-level vintages remain PARTIALLY CLOSED/SOURCE-LIMITED.
- **D. H2-DRI:** remains NOT_REPRESENTED in official runs; full-plant
  economics still EXTERNAL_PENDING. The NITI Aayog H2-DRI-EAF figure was
  **disproven as stated** (SC-12) — the route cannot yet be interpreted
  economically.
- **E. CPS / F. NZS:** no policy-layer change; Mode B runs remain as
  previously validated. Phase 25B changed no parameter the solver consumes.

## 3. New evidence artifacts

| Artifact | Content |
|---|---|
| `M1_DEPLOYMENT_EVIDENCE_REPORT.md` | IEA deployment series, pairing analysis, readiness flags |
| `H2_DRI_ECONOMICS_EVIDENCE_REPORT.md` | NITI Aayog H2 claim verification failure (SC-12), component statuses |
| `COAL_DRI_ECONOMICS_EVIDENCE_REPORT.md` | NITI Aayog Coal-DRI-EAF CAPEX candidate, CEEW 2023 context, USD 362m invalidation (SC-13) |
| `COAL_DRI_CHARGE_RECONCILIATION.md` | Four evidence classes, harmonisation, status per route |
| `FINAL_EVIDENCE_LEDGER.csv` / `.yaml` | Machine-readable ledger of all 24 evidence items |
| `FINAL_PARAMETER_CLOSURE_MATRIX.csv` / `.json` | 12 new Phase 25B rows appended; phase updated to 25B |
| `data/completeness/PARAMETER_COMPLETENESS_MATRIX.csv` / `.json` | M1 learning notes synchronized (6 routes) |
| `data/external/m1/electrolyser_cost_deployment.csv` | 18 -> 35 rows (+17 IEA deployment anchors; 7 paired capacity values) |
| `data/external/m1/README.md` | Phase 25B readiness section |
| `data/external/source_manifest.yaml` | +3 sources (IEA-GHR-2024-ELECTROLYSER-DEPLOYMENT, NITI-AAYOG-2026-FINANCING-NEEDS, CEEW-2023-NETZERO-STEEL) |
| `SOURCE_CONTRADICTIONS_FINAL.md` | +SC-12 (H2-DRI-EAF CAPEX misattribution), +SC-13 (USD 362m invalidation) |
| `DATA_CLOSURE_GAPS.md` | 1.9/1.10 (Phase 25B status + remaining evidence) |
| `CHANGELOG.md` | Phase 25B entry |

## 4. Rule Zero discipline — what was NOT promoted

- NITI Aayog 69,750 (Coal-DRI-EAF / NG-DRI-EAF): **CANDIDATE only** — boundary
  (overnight vs annualised, EAF inclusion, annual-capacity basis) not
  page-verified; provenance "Literature & Industry consultations".
- NITI Aayog H2-DRI-EAF 69,750: **NOT VERIFIED** — misattributed (SC-12).
- CEEW USD 362m: **INVALIDATED** (SC-13) — not entered as plant CAPEX.
- 2025 H2-DRI component ranges: **NOT PROMOTED** — uncited.
- IEA deployment series: **M1_ANCHOR_ONLY** — recorded, not a qualifying
  dataset, not a parameter promotion.

No modification to: `configs/optimization/baseline.yaml`, MILP equations,
Vol.4, the frontend/web app, or the official parameter freeze registry
(24 records retained).

## 5. Validation

- `python -m pytest -q` → **478 passed** (full suite)
- `python -c "import steel_model"` → OK
- Official Mode A baseline → **506,663.08615429624 M USD** (invariant)
- M1 CSV parses (35 rows, all M1_ANCHOR_ONLY); source manifest parses
  (17 sources); closure matrix CSV/JSON consistent; completeness matrices
  synchronized.

## 6. Final statement

Phase 25B closes Phase 25's remaining evidence gap on the **M1 deployment
metric** (verified IEA cumulative capacity series now recorded) and
**invalidates two unverified brief claims** (H2-DRI-EAF CAPEX, CEEW 362m).
The two economics gaps (Coal-DRI-EAF full-plant, H2-DRI-EAF full-plant) and
the Coal-DRI charge ratio remain honestly documented as PARTIALLY_CLOSED /
DEFERRED / SCENARIO_ALTERNATIVES / EXTERNAL_PENDING — **no fabricated
closure**. M1 stays DEFERRED until a ≥15-observation paired dataset exists.

STOP — no further feature work in this phase.
