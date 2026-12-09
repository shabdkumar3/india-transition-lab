# PHASE 25C — FINAL SCIENTIFIC DATA CLOSURE REPORT

**Date:** 2026-08-16
**Baseline state:** 478 tests passing (pre-25C); JPC fleet closure intact
(capacity 200.333 Mt, production 152.180 Mt, OTHER-EAF 9.323 Mt); official
Mode A baseline **506,663.08615429624 M USD** — invariant throughout.

**Integrity:** No modification to `baseline.yaml`, MILP equations, Vol.4,
frontend, web app, M1 estimator, or the official frozen parameter registry
(24 records, unchanged). **No parameter promoted to FROZEN in Phase 25C.**

---

## 1. What Phase 25C verified (primary evidence, page-level)

| # | Source | Verified content | Page/Table |
|---|---|---|---|
| 1 | **IEA GHR 2021 chart** (official IEA data-and-statistics page) | Cumulative installed electrolysis capacity by technology 2015-2020: ALK 133.77→175.76 MW, PEM 18.89→89.26 MW, SOEC 0→0.79 MW, Unknown 7.03→21.12 MW; totals 159.69→286.93 MW (chart data CSV extracted verbatim) | IEA chart page `data-chart-csv`; GHR 2021 p.116 |
| 2 | **IEA Global Hydrogen Review 2021** | 2020: 290 MW total, 61% ALK / 31% PEM, SOEC 0.8 MW (p.116); system CAPEX alkaline USD 1,000-1,400/kW, PEM USD 1,750/kW (p.117) | p.116-117 |
| 3 | **NITI Aayog 2026, Financing Needs Vol.9** (full official PDF) | Steel CAPEX table (INR million/Mt, 2025 prices): BF-BOF 73,385; Coal-DRI-EAF 69,750; NG-DRI-EAF 69,750; **Coal-DRI-IF 10,000; 100% Scrap-EAF 6,000; H2-DRI-EAF 69,750** — H2 row CONFIRMED (corrects Phase 25B SC-12) | Annexure-2, p.75 |
| 4 | **Johnson et al. 2025, Nature Communications 16:9087** | H2-DRI-EAF CAPEX **EUR 716/tCS (100% DRI)** incl. EAF + electrolyser (**EUR 0.585/W**) + reduction shaft (**EUR 308/tCS**); standalone EAF EUR 247/tCS; greenfield BF-BOF EUR 592/tCS; 20-yr EAF/H2-DRI lifetime, electrolyser 10 yr (EUR 1.17/W annualised); EUR 2022, WACC 8% | Methods — Economics (Supp. Table 9), PMC12518805 |
| 5 | **Hüttel & Lehner 2024, DIW Berlin DP 2082** | Literature medians EUR/t: DRP 299 (n=10); EAF 254 (n=11); DRP+EAF excl. electrolyser **592 (n=11)**; incl. electrolyser **886 (n=4)**; announced projects 800/467/751/1600 | table via EconStor/SSRN excerpts (full text bot-gated) |
| 6 | **Ministry of Steel, GSI Report (2025)** | Standalone IF charge mix **59% DRI / 41% scrap** (2023-24); gas DRI-EAF 85% DRI / 15% scrap (iron-to-steel 1.11); coal DRI-EAF/IF SEC **7.0 Gcal/tcs** vs theoretical 5.3; NSP route shares BF-BOF 60-65% by 2030-31 | p.30 (Fig 1.9/Table 1.2); p.181 (Fig 8.7); Fig ES5 p.7; p.176 (Fig 8.3) |
| 7 | **National Steel Policy 2017** | DR-EAF charge mix 63% DRI / 35% hot metal / 2% scrap; DR-IF 80% DRI / 20% scrap (policy projection, 2030-31) | full-document reproduction; official steel.gov.in PDF currently not retrievable (page verification pending) |
| 8 | **CEEW 2023 report** | USD 283B total near-net-zero CAPEX; USD 8.8B annual OPEX; EE-only ~USD 9.5B (BF-BOF >87%); **USD 362m claim NOT found** (reconfirmed; also absent from GSI) | ES-4 / publication page |

## 2. Evidence products created / updated

- `data/external/m1/electrolyser_cost_deployment.csv` — **60 rows** (18 cost +
  42 deployment anchors, all `M1_ANCHOR_ONLY`); 18 paired rows (15 Nature SD
  point pairs).
- `data/external/m1/README.md` — Phase 25C readiness section (COST=TRUE,
  DEPLOYMENT=TRUE, PAIRED=CONDITIONAL, M1=DEFERRED).
- `data/external/source_manifest.yaml` — +4 sources (IEA-GHR-2021-
  ELECTROLYSER-CHART, NATURE-COMMS-2025-GREEN-STEEL, DIW-2024-GREEN-STEEL-
  CAPEX, GSI-2025-GREENING-STEEL); NITI entry corrected to the full six-row
  table; CEEW entry updated. 21 sources total.
- New reports: `M1_PRE2020_DEPLOYMENT_REPORT.md`, `M1_PAIRED_DATASET_READINESS.md`,
  `COAL_DRI_CHARGE_FINAL_REPORT.md`, `COAL_DRI_ECONOMICS_FINAL_REPORT.md`,
  `H2_DRI_ECONOMICS_FINAL_REPORT.md`, `PHASE25C_FINAL_CLOSURE_REPORT.md`.
- `FINAL_EVIDENCE_LEDGER.csv`/`.yaml` — rebuilt 24 → **40 items** (CSV and YAML
  regenerated from one source; SC-12 correction applied).
- `FINAL_PARAMETER_CLOSURE_MATRIX.csv`/`.json` — phase **25C**; +18
  `phase25c_evidence` rows (39 CSV rows); JPC rows intact.
- `SOURCE_CONTRADICTIONS_FINAL.md` — SC-12 RESOLVED-VERIFIED, SC-13
  strengthened, +SC-14 (IEA 2020 revision), +SC-15 (DIW vs "JRC 2026"),
  +SC-16 (GSI vs IBM vs CEEW charge populations).
- `DATA_CLOSURE_GAPS.md` (§1.10 statuses updated; §1.11 Phase 25C record);
  `CHANGELOG.md` (Phase 25C entry); `tests/test_data_closure.py`
  (phase assertion strengthened to 25C + phase25c_evidence ≥ 10).

## 3. FINAL GAP TABLE (required deliverable)

| Gap | Current Status | Evidence Now Closed | Candidate Values | Officially Promotable? | Candidate-Scenario Usable? | Remaining Blocker | Exact Next Evidence |
|---|---|---|---|---|---|---|---|
| **M1 electrolyser learning dataset** | DEFERRED / NOT_READY (cost + deployment both recorded; paired set numeric-threshold met) | Cost series (18 rows, 15 Nature SD points, 2015-2023); deployment series (42 official IEA anchors, 2015-2024, ALK/PEM/SOEC/Unknown); 15 technology-compatible point pairs | Nature SD means (ALK 978-1164, PEM 992-2622 USD/kW); IEA capacity (ALK 133.77→840 MW, PEM 18.89→300 MW); GHR 2021 CAPEX ranges (ALK 1,000-1,400; PEM 1,750 USD/kW) | NO (M1 is a fitted ML parameter, not a frozen value; dataset only) | YES for dataset construction (M1_ANCHOR_ONLY anchors) | Per-row cost boundary (stack vs system) not verified; currency/base-year normalization not applied; IEA capacity-vintage break at 2020 (SC-14) | Per-row boundary audit of Nature SD 2025 rows (or a boundary-fixing normalization decision); a single canonical currency/base-year conversion; optional BNEF cross-check |
| **Coal-DRI charge ratio** | SCENARIO_ALTERNATIVES — official national IF reference now identified (PARTIALLY_CLOSED at reference level) | GSI/MoS 2025: standalone IF **59% DRI / 41% scrap** (2023-24, p.30); gas DRI-EAF 85/15 (NG, p.181); NSP 2017 policy scenario (DR-EAF 63/35/2; DR-IF 80/20) | GSI 59/41 (official reference); IBM 40/50/10; CEEW cluster ~87.5/12.5; policy 80/20 (route range DRI 40-80%) | NO — FROZEN fails Rule Zero criterion 8 (IBM ~40% DRI unresolved for the same population label; SC-16) | YES — GSI 59/41 as the official reference scenario; IBM/policy as alternatives | IBM-vs-GSI national discrepancy; coal-DRI-EAF charge ratio (none found — DEFERRED) | IBM sponge-iron yearbook methodology note or JPC charge-mix table; a coal-DRI-EAF-specific plant charge disclosure |
| **Coal-DRI-EAF economics** | PARTIALLY_CLOSED (CAPEX candidate) / full-plant DEFERRED | NITI Aayog Vol.9 Annexure-2 p.75 page-verified (full PDF); GSI SEC 7.0 Gcal/tcs; CEEW aggregates (USD 283B / 8.8B); USD 362m EE lead INVALIDATED (SC-13) | Coal-DRI-EAF 69,750 INR m/Mt (2025) ~840 USD/t; Coal-DRI-IF 10,000; Scrap-EAF 6,000 | NO — CAPEX boundary undefined in source (overnight/annualised, greenfield/brownfield, EAF inclusion) | YES as CANDIDATE_EXTERNAL scenario CAPEX (with boundary caveat) | Route-level FOM/VOM/lifetime; CAPEX boundary semantics | Page-verified Indian coal-DRI-EAF DPR/EPC or peer-reviewed CAPEX+FOM/VOM with defined boundary |
| **H2-DRI-EAF economics** | PARTIALLY_CLOSED (CAPEX decomposition verified externally + India candidate) | Nature Comms 2025 decomposition (EUR 716/tCS incl. EAF + electrolyser + shaft; EUR 2022); DIW 2024 medians (592/886 EUR/t); NITI Aayog H2 row 69,750 verified (SC-12 corrected) | EUR 716/tCS (incl. electrolyser); EUR 592/886/t (excl./incl.); 69,750 INR m/Mt (2025); electrolyser 0.585 EUR/W vs frozen 452 USD/kWe | NO — external values are EU/global scope, not India-specific; NITI value boundary undefined | YES as EXTERNAL_BOUNDARY_CROSSCHECK / CANDIDATE_EXTERNAL (never add electrolyser on top of the 716 figure) | India-specific full-plant CAPEX with defined boundary; FOM/VOM; electrolyser-vs-shaft-vs-EAF India decomposition | Indian H2-DRI-EAF DPR/EPC or CEEW/NITI detailed route cost study; MoS green-steel cost study with electrolyser boundary |

## 4. Robustness re-check (Phase 25C status)

- **Scrap-EAF dominance:** unchanged — no new scrap-intensity promotion; the
  Phase 23/25 finding (baseline dominance was a null-scrap-cost artifact)
  stands.
- **Coal-DRI-IF competitiveness:** the official GSI 59/41 charge reference is
  consistent with the previously retained HIGH-DRI scenario (0.59-0.70) —
  no change to scenario usage.
- **H2-DRI interpretability:** improved but not complete — a verified external
  CAPEX decomposition and an Indian official candidate now exist; FOM/VOM and
  India-specific boundary remain open.
- **M1:** dataset materially strengthened (deployment half closed); M1 stays
  DEFERRED (boundary + normalization blockers).

## 5. Validation (Phase 25C gate)

- `python -m pytest -q` — **478+ pass** (incl. updated closure-matrix test).
- `python -c "import steel_model"` — OK.
- Official Mode A baseline via `python -m steel_model.run --config
  configs/runs/mode_a_baseline.yaml` — **506,663.08615429624 M USD** (invariant).
- JPC reconciliation untouched (200.333 Mt capacity / 152.180 Mt production /
  9.323 Mt OTHER-EAF).
- No parameter promoted; freeze registry at 24 records.

## 6. Honest conclusion

Four gaps were re-assessed against primary evidence. **Two gained material,
verifiable closure** (M1 deployment half; Coal-DRI-IF charge official
reference; H2-DRI CAPEX decomposition; Coal-DRI CAPEX candidate), **no gap was
forced to green**, and two unverified brief claims were disproven or corrected
(USD 362m; "2026 JRC" attribution; H2-DRI-EAF 69,750 row — the latter was
actually confirmed present). The official baseline, the freeze registry, and
all model code remain untouched.
