# FINAL BACKEND CLOSURE REPORT

**Phase 25D — Final Backend Closure + Data Acquisition**
**Repository:** `D:\niti\steel-transition-model`
**Date:** 2026-08-16
**Status:** COMPLETE — all 15 audit gaps attacked; every parameter has
provenance; no undocumented unknown remains.

---

## 0. Validation baseline (re-verified this phase)

- Official Mode A baseline: **506,663.08615429624 M USD — OPTIMAL, invariant**
  (verified via `python -m steel_model.run --config configs/runs/mode_a_baseline.yaml`).
- Full test suite: **506 + 4 new Phase 25G guardrail tests = 510 tests pass**.
- `import steel_model` OK.
- JPC: capacity 200.333 Mt / production 152.180 Mt / OTHER-EAF 9.323 Mt intact.
- Freeze registry unchanged: 24 records. **No parameter promoted to FROZEN in
  Phase 25D or Phase 25E.**
- No changes to: `configs/optimization/baseline.yaml`, MILP equations, Vol.4,
  frontend, web app, M1 estimator.

---

## 1. Gap-by-gap closure (all 15 gaps from the brief)

| # | Gap | Result this phase | Status |
|---|---|---|---|
| 1 | M1 cost/deployment boundary compatibility | 18 paired rows; pairing rule now mechanically enforced (tech cost ↔ tech capacity anchor, 1e-6); blocker = per-row stack-vs-system boundary | **CONDITIONAL** (M1 DEFERRED) |
| 2 | Coal-DRI-IF charge ratio | Re-confirmed SCENARIO_ALTERNATIVES (GSI 59% DRI national IF reference, NSP-2017 80/20 policy, IBM ~40%; populations labelled; no averaging) | **SCENARIO_ALTERNATIVES** |
| 3 | Coal-DRI-EAF charge ratio | No route-specific observed data; NSP 63/35/2 is NATIONAL_POLICY_SCENARIO only | **DEFERRED** |
| 4 | Coal-DRI-EAF full economics | CAPEX anchor CANDIDATE (NITI Vol.9 69,750 INR m/Mt, 2025, page-verified); FOM/VOM/coal term pending | **PARTIALLY_CLOSED (CAPEX) / DEFERRED (full plant)** |
| 5 | H2-DRI-EAF full economics | CAPEX decomposition verified externally (Nature 2025 €716/tCS incl. EAF+electrolyser+shaft; DIW 2024 €592/886 excl./incl. electrolyser); India full-plant still pending | **EXTERNAL_PENDING (boundary-labelled)** |
| 6 | Scrap-EAF scrap intensity | 1.05 t/t FROZEN evidence (Xylia 2018 Table 2 p.1063); model input stays EXTERNAL_PENDING; 0.88/0.71 boundary-mismatch excluded | **FROZEN evidence / EXTERNAL_PENDING input** |
| 7 | Scrap availability | Explicitly unconstrained + flagged; dynamic scrap engine exists but disabled in official baseline; no synthetic supply | **EXPLICITLY UNCONSTRAINED** |
| 8 | Electricity price/scenario consistency | One IEA-2020 grid price (45 USD/MWh); grid/captive/REN split EXTERNAL_PENDING; grid factor 0.727 CEA FROZEN; no double-count in H2 chain | **PARTIAL (documented)** |
| 9 | Hydrogen cost/electricity boundary | H2 chain verified (55 MWh/t H2 V4; electrolyser 452 USD/kWe/7 USD/kWe/yr; route 0.60 MWh/t); no double count | **CLOSED (system-level)** |
| 10 | FOM/VOM completeness | 3 enabled routes FROZEN (IEA p.30); Coal-DRI CANDIDATE; H2 pending; VOM 0.0 documented absence everywhere | **CLASSIFIED** |
| 11 | Hidden None → zero | None→zero banned by existing + 13 new guardrail tests | **CLOSED (tested)** |
| 12 | Unresolved provenance | FINAL_BACKEND_PARAMETER_INVENTORY (99 params) — every parameter has source/unit/currency/base-year/boundary/population/provenance/confidence | **CLOSED** |
| 13 | Currency/base-year mismatch | Every priced parameter tagged USD-2020 (IEA) / USD-2019 (freeze) / INR-2025 (NITI) / EUR-2022 (Nature/DIW); no mixing inside a term | **CLOSED (tested)** |
| 14 | Benchmark comparability | Boundaries labelled COMPARABLE / PARTIALLY / NOT_COMPARABLE (worldsteel blended vs pure-scrap NOT_COMPARABLE; NITI CAPEX boundary-unverified CANDIDATE) | **CLOSED (labelled)** |
| 15 | Route-level fleet split | JPC national closure intact; plant vintages PARTIALLY CLOSED; mixed-producer 65.381 Mt documented, not forced | **CLOSED at national level** |

---

## 2. Deliverables produced this phase

**Machine-readable (new):**
- `FINAL_BACKEND_PARAMETER_INVENTORY.csv/.yaml` — 99 parameters, full provenance fields
- `FINAL_PARAMETER_READINESS_MATRIX.csv/.json` — 99 parameters, six-bucket readiness
- `FINAL_ROUTE_ECONOMICS_MATRIX.csv` — 14 cost-term rows
- `FINAL_RESOURCE_INTENSITY_MATRIX.csv` — 42 resource/emission rows
- `tests/test_backend_guardrails.py` — **17 guardrail tests**

**Evidence-acquisition pass (final):** primary sources downloaded and
page-verified — Zenodo 16417026 V2.0 (Nature SD database), Buehler & Moest
2024 IJHE supplementary (SI-1 Data Model), MoS GSI Report 2025, PNGRB 2024
Rapid Assessment, Berkeley IECC 2026; evidence CSVs created:
`M1_BOUNDARY_AUDIT.csv`, `SCRAP_EAF_EVIDENCE.csv`,
`COAL_DRI_CHARGE_EVIDENCE.csv`, `H2_DRI_ECONOMICS_EVIDENCE.csv`,
`COAL_DRI_ECONOMICS_EVIDENCE.csv`.

**Reports (new):**
- `FINAL_ROUTE_ECONOMICS_AUDIT.md`
- `FINAL_RESOURCE_AUDIT.md`
- `FINAL_SCRAP_AUDIT.md`
- `FINAL_FLEET_AUDIT.md`
- `FINAL_M1_AUDIT.md`
- `FINAL_MODE_POLICY_AUDIT.md`
- `FINAL_BACKEND_READINESS.md`
- `FINAL_BACKEND_CLOSURE_REPORT.md` (this file)

**Updated:** `FINAL_EVIDENCE_LEDGER.csv/.yaml` (Phase 25D rows),
`SOURCE_CONTRADICTIONS_FINAL.md`, `DATA_CLOSURE_GAPS.md`, `CHANGELOG.md`.

---

## 2b. Phase 25D evidence-acquisition outcomes

| Priority | Outcome | Evidence |
|---|---|---|
| M1 boundary | **RESOLVED — system-level, USD 2024** | 15/15 Nature rows exact vs Zenodo DB (4dp); boundary via paper methods + Appl. Energy 2025 CAPEX definition + Buehler DB cross-check; M1 CSV base_year corrected |
| Scrap availability | **QUANTIFIED — 100% Scrap-EAF infeasible** | GSI 2025: 33.36 MT scrap FY24, domestic 25-30 MT/yr, imports to 9.91 MT; max scrap-route ~28-38 Mt/yr (~20-26%) |
| India gas/electricity | **QUANTIFIED cross-checks** | PNGRB 2024: APM 7.3 / LNG 13 USD/mmBtu (model 6 is low-side); CERC 2023-24: IEX 3.76 INR/kWh (~45 USD/MWh) to industrial 7-10 INR/kWh |
| Coal-DRI charge | **Enriched — population-labelled** | GSI Table 1.2(b): national EAF aggregate 49/28/11/13 (HM/coal DRI/gas DRI/scrap) confirms EAFs ISP-integrated; IF 59/41; DRI coal 0.44-0.88 t/t SCENARIO range |
| Coal-DRI-EAF economics | **Boundary-labelled** | NITI 69,750 CANDIDATE; CEEW 362m = EE-measures; TERI = RETROFIT; historical 214 USD/t = HISTORICAL_CROSSCHECK only |
| H2-DRI-EAF economics | **India cross-check added** | Berkeley IECC 2026: India LCOS ~562 USD/t (2030), H2 ~3 USD/kg; full-plant CAPEX stays EXTERNAL_PENDING |

## 3. Final status table

| Gap | Current Status | Evidence Now Closed | Candidate Values | Officially Promotable? | Candidate-Scenario Usable? | Remaining Blocker | Exact Next Evidence |
|---|---|---|---|---|---|---|---|
| M1 dataset | CONDITIONAL / DEFERRED — boundary RESOLVED | 60-row CSV; 18 paired (15 Nature-SD + 3 IEA/IRENA); 42 IEA deployment anchors (2015–2024, tech split); 15/15 Nature rows verified EXACT vs Zenodo DB; boundary = system-level >=1 MWe, USD/kW, USD 2024 (Nature methods + Appl. Energy 2025 + Buehler DB cross-check) | all rows M1_ANCHOR_ONLY | NO (M1 not fitted) | NO (anchor evidence only) | IEEE ISGT Asia 2023 companion gated; IEA capacity-vintage break at 2020 (SC-14); base-year harmonisation of 3 IEA/IRENA rows (USD 2019 -> 2024) | page-level access to the IEEE companion paper for per-row component composition |
| Coal-DRI-IF charge | SCENARIO_ALTERNATIVES (IF) / DEFERRED (EAF) | GSI 59/41 IF national + EAF aggregate 49/28/11/13 (Table 1.2(b)) + gas DRI-EAF 85/15 + BF 91/9; NSP-2017 80/20 + 63/35/2 policy; IBM ~40%; CEEW cluster 87.5/12.5; DRI coal 1.1 t/t (PNGRB) | DRI_IBM 0.40; DRI_GSI 0.59; NSP 0.80; coal intensity 0.44-0.88 t/t (SCENARIO) | NO | YES (scenario alternatives) | population definitions differ; no standalone Coal-DRI-EAF observed charge (Indian EAFs ISP-integrated) | JPC/plant-level weighted IF charge survey with explicit population |
| Coal-DRI-EAF charge | DEFERRED | NSP-2017 63/35/2 policy (NATIONAL_POLICY_SCENARIO); no observed Indian data | NSP scenario only | NO | NO (EAF rule: no IF borrowing) | no route-specific observed charge data | Indian coal-DRI-EAF plant charge mix (DPR/EC/company data) |
| Coal-DRI-EAF economics | PARTIALLY_CLOSED (CAPEX) / DEFERRED (full) | NITI Vol.9 69,750 INR m/Mt (2025, page-verified); freeze CAPEX 82 / FOM 35 USD-2019; CEEW 362m = EE-measures (SC-13); TERI = RETROFIT; historical 214 USD/t cross-check; India gas 7.3-13 USD/mmBtu | NITI anchor; freeze CAPEX/FOM; gas range | NO | YES (candidate) | boundary undefined in NITI source; coal term EXTERNAL_PENDING (charge ratio); full-plant FOM/VOM | NITI Vol.9 boundary definition; India coal-DRI-EAF FOM/VOM study |
| H2-DRI-EAF economics | PARTIALLY_CLOSED (CAPEX) / disabled | Nature 2025 €716/tCS incl. EAF+electrolyser(€0.585/W)+shaft(€308/tCS); DIW 2024 €592/886 excl./incl. electrolyser; NITI 69,750 INR m/Mt verified; Berkeley IECC 2026 India LCOS ~562 USD/t (2030), H2 ~3 USD/kg; TERI ~1.48bn CAPEX | €716; €592/886; INR anchor; USD 562/t; USD 1.48bn | NO | YES (cross-checks) | India-specific full-plant FOM/VOM; electrolyser boundary | Indian H2-DRI-EAF DPR/EPC or CEEW/NITI route cost study |
| Scrap-EAF intensity | FROZEN evidence / EXTERNAL_PENDING input | 1.05 t/t (Xylia 2018 Table 2 p.1063; IEA 1.05–1.2 corroboration) | 1.05; bounds 1.00–1.15 | NO (input stays pending) | YES (candidate override) | Indian route-specific point value for the model input slot | Indian EAF scrap-charge survey (MoS/JPC/plant) |
| Scrap availability | **QUANTIFIED (Phase 25D)** — official baseline still unconstrained | GSI 2025: domestic 25-30 Mt/yr + imports 4.74-9.91 Mt/yr (~30-40 MT total); 33.36 MT consumed FY24; 21% of crude steel via scrap route; policy 2030 scenario 70-80 MTPA. Derived: 100% Scrap-EAF infeasible (needs ~151 MT); max scrap-route ~28-38 Mt/yr | none (bounds only) | NO (baseline remains unconstrained; bounds recorded) | YES (scenario bounds) | official future domestic scrap-supply series with collection rates | official obsolete-scrap generation + collection series (future years) |
| Route-level fleet | CLOSED at national level | JPC capacity 200.333 / production 152.180 Mt; OTHER-EAF 9.323 included | — | YES (aggregates FROZEN) | YES | plant vintages; mixed-producer 65.381 Mt route split | JPC plant-wise tables / per-plant commissioning disclosures |

---

## 4. Overall counts

- **TOTAL PARAMETERS (inventory):** 99
- **FROZEN:** 56
- **CANDIDATE:** 18
- **SCENARIO:** 0 (scenario alternatives recorded as CANDIDATE/ledger entries, per prior-phase labelling)
- **PROJECT_PROPOSAL:** 8
- **EXTERNAL_PENDING:** 17
- **DEFERRED:** 0 (parameter level; route-level DEFERRED applies to Coal-DRI-EAF)

- **ECONOMICALLY_COMPLETE_ROUTES:** NONE (3 enabled routes PARTIALLY_COMPLETE; 3 non-represented) — see `FINAL_ROUTE_ECONOMIC_COMPLETENESS.csv`
- **M1_STATUS:** DATASET READY / **NOT FITTED** (Phase 25E: COST=TRUE, DEPLOYMENT=TRUE, PAIRED=TRUE, M1_READY=FALSE)
- **H2_INDIA_STATUS:** EMERGING / PILOT / NOT_YET_COMMERCIAL (MoS/MNRE, PIB PRID 2113589)
- **OVERALL_BACKEND_STATUS:** **BACKEND_READY_WITH_SCIENTIFIC_CAVEATS**

---

## 4b. Phase 25E — final evidence pack integration

**New primary source downloaded and page-verified this phase:** IEA *The
Future of Hydrogen* Assumptions Annex 2019 (official PDF stored at
`data/external/iea_future_of_hydrogen_assumptions_annex.pdf`; extract at
`data/external/extracted/iea_foh_assumptions_annex.txt`). Steel table
page-verified: H2-DRI-EAF CAPEX 945/855/755 USD/t (incl. electrolyser), OPEX
16/18/20%, electricity 14.7/13.9/13.2 GJ/t, biomass 1.9 GJ/t, H2 47–68 kg/t
DRI (midpoint used), 95% DRI charge, 25-yr life, 95% availability; BF-BOF
600 USD/t / 23%; NG-DRI-EAF 590 USD/t / 25%; water electrolysis 900/700/450
USD/kWe. Also verified MoC FY2023-24 coking coal imports 58.81 Mt (PIB/DGCIS).

**New machine-readable files (Phase 25E):**
- `M1_FINAL_DATASET.csv` — 18 rows (15 vetted Nature SD pairs + 3 excluded
  IEA/IRENA rows) with per-pair compatibility verdicts.
- `M1_FINAL_AUDIT.csv` — final compatibility-test result (COST/DEPLOYMENT/
  PAIRED = TRUE; M1_READY/FITTED = FALSE).
- `SCRAP_AVAILABILITY_SERIES.csv` — official FY series + policy 2030 +
  derived physical ceiling.
- `FINAL_MASTER_EVIDENCE_DATA.csv/.yaml` — consolidated final evidence
  (14 rows, fully provenanced).

**Updated:** `FINAL_EVIDENCE_LEDGER.csv/.yaml` (61 → 74 rows),
`H2_DRI_ECONOMICS_EVIDENCE.csv` (+5), `COAL_DRI_ECONOMICS_EVIDENCE.csv` (+4),
`SCRAP_EAF_EVIDENCE.csv` (+5), `FINAL_ROUTE_ECONOMICS_MATRIX.csv` (+3
EXTERNAL_CROSSCHECK), `FINAL_RESOURCE_INTENSITY_MATRIX.csv` (+4), and
`data/external/source_manifest.yaml` (+IEA-FOH-2019, +MOC-IMPORTS-FY2024).

**M1 final compatibility test (Phase 25E):** 15/15 Nature SD pairs pass
technology / year / cost-boundary / capacity-metric / cumulative-capacity
compatibility → **PAIRED_DATASET_READY = TRUE**. M1 remains **NOT_FITTED**
(IEA capacity-vintage break at 2020, SC-14; IEEE companion gated; no fit
performed). New guardrails (8) lock the verdict.

**Phase 25F — final closure additions:** (1) MoS/MNRE green-hydrogen steel
pilot status integrated — **H2_STATUS = EMERGING / PILOT / NOT_YET_COMMERCIAL**
(Rs 455 crore till FY2029-30; 7 pilots 2A+2B+3C; PIB PRID 2113589) — H2
pilots are NOT fleet capacity; (2) MNRE SIGHT awarded green-H2 capacity
412,000 t/yr (cumulative 862,000 t/yr per PIB Dec 2025) recorded as
HYDROGEN_SUPPLY_SIDE_CONTEXT; (3) `FINAL_ROUTE_ECONOMIC_COMPLETENESS.csv`
created — all 6 routes explicitly **FALSE** for economic completeness with
documented missing components; (4) ledger 74→76 rows; master evidence 14→16
rows; source manifest += MOS-H2-PILOTS-2024, MNRE-NGHM-SIGHT; +3 guardrail
tests (28 in module).

**Phase 25G — final one-shot additions:** (1) Gensol/Matrix 50 TPD 100%
green-H2 DRI pilot (Rs 321 crore, 50% govt support) recorded as
INDIA_H2_PILOT_CAPEX / PROJECT_SPECIFIC_EXTERNAL (never extrapolated to
commercial scale); (2) CEEW 2023 material-balance conversion factors
(1.25 coal-DRI / 1.10 gas-DRI / 1.10 scrap / 1.10 hot metal per t crude
steel) recorded as DERIVED_METHODOLOGY_ANCHOR — the 1.10 t scrap/t is the
CANDIDATE_DERIVED anchor for the Scrap-EAF model slot, not a frozen
observation; (3) GSI 2025 page-verified EIF SEC (avg ~680, range 580–800
kWh/t) and EAF scrap-use constraint (40–80%) added; (4) global
plant-level CAPEX cross-check (Scrap-EAF ~581 / BF-BOF ~561 / DRI-EAF
~501 USD/t, scrap feed ~400 USD/t) recorded as GLOBAL_CROSSCHECK; (5) TERI
SNAPFI retrofit evidence (USD 9.3094bn BAT integration across 223 DRI
plants; USD 220m per ~1 Mt coal→NG conversion) classified RETROFIT_CAPEX;
(6) SCRAP_AVAILABILITY_SERIES extended with 1.10-derived ceilings
(22.73 / 27.27 / 30.33 Mt steel-equivalent, CANDIDATE_DERIVED); (7) ledger
76→81 rows; master evidence 16→21 rows; source manifest += GENSOL-MATRIX-
H2PILOT-2024, CEEW-2023-CONVERSION-METHODOLOGY, GLOBAL-PLANT-LEVEL-CAPEX-
2025; +4 guardrail tests (32 in module).

## 4c. FINAL DECISION TABLE (Phase 25E)

| GAP | STATUS | BEST VERIFIED DATA | SOURCE | BOUNDARY | OFFICIAL/CANDIDATE/SCENARIO | INTEGRATED? | EXACT REMAINING BLOCKER |
|---|---|---|---|---|---|---|---|
| M1 cost/deployment pairing | **DATASET READY / NOT FITTED** | 15/15 Nature SD pairs compatible; system-level, >=1 MWe, USD 2024; 42 IEA deployment anchors 2015–2024 | Nature SD 2025 + Zenodo 16417026 V2.0 + IEA GHR 2021 chart + GHR 2024 | system CAPEX USD/kW 2024; cumulative tech-specific capacity | M1_ANCHOR_ONLY (evidence) | YES (M1_FINAL_DATASET.csv + tests) | IEA capacity-vintage break at 2020 (SC-14, 2 pairs); IEEE ISGT Asia 2023 companion gated → no fit |
| Coal-DRI-IF charge | SCENARIO_ALTERNATIVES | GSI 59/41 (2023-24 national IF); NSP-2017 80/20 policy; IBM ~40%; plant EC ~79/21 | MoS GSI 2025; NSP 2017; IBM; EC docs | % of metallic charge; population-labelled | SCENARIO | YES (evidence files) | population contradiction (SC-16) unresolved; no weighted plant survey |
| Coal-DRI-EAF charge | DEFERRED | NSP 63/35/2 policy only; national EAF aggregate 49/28/11/13 (HM/coalDRI/gasDRI/scrap) | NSP 2017; MoS GSI 2025 Table 1.2(b) | % of metallic charge | SCENARIO (policy) | YES | no observed standalone Coal-DRI-EAF charge in India |
| Coal-DRI-EAF economics | PARTIALLY_CLOSED (CAPEX) | NITI 69,750 INR m/Mt (2025); CEEW 362m = EE retrofit; TERI = retrofit; IEA-FOH NG-DRI-EAF 590 USD/t cross-check; MoC import coal benchmarks | NITI Vol.9 p.75; CEEW 2023; TERI; IEA-FOH 2019; MoC/DGCIS | CANDIDATE (NITI boundary undefined) | CANDIDATE | YES (candidate + crosschecks) | full-plant FOM/VOM; coal price-basis term; charge ratio |
| H2-DRI-EAF economics | EXTERNAL_PENDING (boundary-labelled) — **India status EMERGING/PILOT/NOT_YET_COMMERCIAL** | IEA-FOH 945/855/755 USD/t incl. electrolyser; Nature €716/tCS incl. electrolyser; DIW €592/886 excl./incl.; NITI 69,750 INR m/Mt; Berkeley LCOS ~562 USD/t; MoS 7 H2 pilots (Rs 455 crore till FY2029-30); MNRE SIGHT 412,000 t H2/yr awarded (supply context) | IEA-FOH 2019 (downloaded); Nature 2025; DIW 2024; NITI; Berkeley IECC; MoS/MNRE (PIB PRID 2113589); SECI | incl./excl. electrolyser; 2019 USD / EUR 2022 / INR 2025 | CANDIDATE (cross-checks) / CONTEXT_ONLY (status) | YES (evidence + tests) | India full-plant FOM/VOM; electrolyser boundary in NITI; never add electrolyser on top; no commercial Indian H2 plant fleet |
| Scrap-EAF intensity | FROZEN evidence / EXTERNAL_PENDING input | 1.05 t/t (Xylia 2018 p.1063; IEA 1.05–1.2); EAF review ~1.038; EAF charge share 40–80% (charge, not t/t) | Xylia 2018; IEA 2020; Abadi 2024; MoS GSI 2025 | t scrap / t crude steel (pure Scrap-EAF) | FROZEN evidence / CANDIDATE override | YES (candidate override) | Indian route-specific point value for the model input slot |
| Scrap availability | QUANTIFIED — baseline unconstrained | consumption 25.58→33.36 Mt (FY19→24); domestic 25–30 Mt/yr; imports 4.74–9.91 Mt/yr; policy 2030: 70–80 MTPA; derived max scrap-route steel ~28–38 Mt/yr | MoS GSI 2025; Rajya Sabha 2026; SSR Policy 2019 | national physical supply | SCENARIO (bounds) | YES (SCRAP_AVAILABILITY_SERIES.csv) | official future obsolete-scrap generation series with collection rates |
| Electricity/gas prices | CROSSCHECKED (baseline unchanged) | India gas APM 7.3 / LNG 13 USD/mmBtu (PNGRB 2024); electricity ₹3.76/kWh (IEX) to ₹7–10/kWh (industrial); MoC import coal benchmarks | PNGRB; CERC; MoC/DGCIS | India delivered vs IEA global | SCENARIO/CROSSCHECK | YES (evidence) | India delivered series for scenario use |
| Route-level fleet | CLOSED at national level | JPC 200.333 / 152.180 Mt; OTHER-EAF 9.323 | JPC via MoS AR 2025-26 | national aggregates | FROZEN | YES | plant vintages; mixed-producer 65.381 Mt split |

---

## 5. Hard-stop verification

1. ✅ every parameter has provenance (inventory, 99 rows, tested)
2. ✅ every material missing cost is explicitly classified (VOM absence; H2 CAPEX/FOM pending; DRI coal pending)
3. ✅ every missing data point has an exact reason (blocker strings in readiness matrix)
4. ✅ every candidate value has a boundary (CANDIDATE rows carry boundary_scope + blocker)
5. ✅ every route has an economic completeness status (completeness matrix, 6 routes)
6. ✅ scrap economics explicitly resolved or bounded (1.05 evidence; input pending; availability flagged)
7. ✅ M1 pairing explicitly resolved (Phase 25E: 15/15 compatible pairs; dataset READY, estimator NOT FITTED)
8. ✅ Coal-DRI charge ratios population-labelled (GSI/IBM/NSP/plant distinct)
9. ✅ H2 economics boundary-labelled (€716 incl. electrolyser; €592/886 excl./incl.; NITI anchor)
10. ✅ fleet limitations explicit (65.381 Mt mixed-producer gap documented)
11. ✅ Mode A/B reproducible (deterministic CLI; run-pipeline tests)
12. ✅ Vol.4 mechanisms traceable (V4 provenance in every intensity/emission record)
13. ✅ no silent zero (tested: pending stays null; VOM zero only with documented-absence note)
14. ✅ all tests pass (510)
15. ✅ baseline exactly invariant (506,663.08615429624 M USD)

**STOP — final backend closure complete.**
