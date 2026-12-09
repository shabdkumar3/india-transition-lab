# DATA CLOSURE GAPS
## India Steel Transition Model — Gaps and Mitigations Log
**Date:** 2026-08-16 (Phase 24A JPC Fleet Closure Update)

This document is the official log of all unresolved data gaps remaining in the India Steel Transition Model. In accordance with the evidence discipline of **Rule Zero**, these gaps are explicitly documented as unresolved rather than being filled with speculative or derived estimates.

---

## 1. Unresolved High-Value Data Gaps

### 1.1 Existing Indian Steel Fleet: Route-Level Split and Vintages (GAP 1)
* **Gap Description:** Detailed route-wise crude steel capacity split (e.g., EAF feedstock breakdown and IF specific crude totals) and unit-level commissioning years (vintages) for all ~1,100 secondary sector facilities in India.
* **Status (PHASE 24A UPDATE):** **CLOSED at national route level (FROZEN_EXTERNAL, Source: JPC via MoS AR 2025-26 Annexure IV/V)** — route-level national capacity/production now source-backed (see `FINAL_JPC_FLEET_CLOSURE_REPORT.md`). **Remaining:** mixed-producer route split (65.381 Mt), EAF feedstock split, plant-level vintages (PARTIALLY CLOSED / SOURCE-LIMITED), state-wise split (gated).
* **Why Unresolved (residual):** The remaining gaps are proprietary and sit behind the paid **JPC Annual Statistics 2024-25** subscriber portal (state tables pp.42/65/67/73/75, unit-level registers). JPC's Annexure IV producer rows carry no internal BOF/EAF split for TSL/JSW/JSPL and no commissioning years.
* **Mitigation / Model Treatment:** 
  - Per-route existing capacity remains **0.0 Mt** in all baseline config files (route-level sub-gap NOT force-allocated to zeros).
  - This forces the solver to build new capacities, preventing unverified vintage/route assumptions from biasing optimization results.
  - Route-level national capacity (200.333 Mt) and production (152.180 Mt) are now FROZEN_EXTERNAL context; producer-level reconciliation gap is 0.0 Mt (Phase-20 105.954 Mt gap resolved at producer level by Annexure IV).
  - The mixed-producer route sub-gap of **65.381 MTPA** and the EAF feedstock split are reported as-is.
  - `route_transition_interpretability` remains **FALSE** at plant-vintage level (vintages still source-limited).

### 1.2 Coal-DRI Charge Ratios for Induction Furnaces and EAFs (GAP 2)
* **Gap Description:** The exact proportion of sponge iron (DRI) vs. scrap in the metallic charge of Indian induction furnaces (IF) and electric arc furnaces (EAF).
* **Status:** **UNRESOLVED / SCENARIO_ALTERNATIVES** (IF Route); **DEFERRED** (EAF Route)
* **Why Unresolved:** 
  - For IFs, there is a mismatch in scope between IBM (national average of 40% DRI / 50% scrap for *all* IF units) and CEEW (process-route-specific average of 61% DRI / 39% scrap for the DRI-IF sector).
  - For EAFs, Indian steelmakers operate with high dynamic flexibility, adjusting their charge mix from 30% to 80% DRI based on raw material market prices. No single national point value can be promoted.
* **Mitigation / Model Treatment:**
  - For IF: Kept as scenario alternatives (`DRI_IBM_LOW = 0.40`, `DRI_MARKET_HIGH = 0.59–0.70` via CEEW weighted average). Ratios 0.61/0.80 and derived values 1.2/0.92 remain invalidated and are NOT promoted.
  - For EAF: The Coal-DRI-EAF route is **DEFERRED** and excluded from baseline costed runs to prevent unverified charge mix assumptions from leaking into the model.

### 1.3 Full H2-DRI-EAF Plant Economics: Overnight CAPEX and Component Decomposition (GAP 3)
* **Gap Description:** Direct page-level primary-source capital/operating cost decomposition for the DRI shaft furnace, EAF, BOP, and EPC components of a hydrogen-based steel plant.
* **Status:** **UNRESOLVED / EXTERNAL_PENDING**
* **Why Unresolved:** While electrolyser stack costs are frozen (452/7 USD/kWe), the full-plant H2-DRI-EAF CAPEX in literature ranges from $1.1B to $1.7B overnight and suffers from inconsistent system boundaries across studies (e.g., inclusion of dedicated wind/solar, cavern storage, or compression). The previously cited overnight CAPEX of $685/t is unverified in primary extract text.
* **Mitigation / Model Treatment:**
  - `CAPEX_ANNUALISED_H2_DRI_EAF_PLANT` and `OPEX_FIXED_H2_DRI_EAF_PLANT` remain **null**.
  - The H2-DRI-EAF route remains **NOT_REPRESENTED** in official baseline runs.

### 1.4 M1 Electrolyser Learning: Real Historical Dataset
* **Gap Description:** Paired cost and cumulative capacity time-series data for alkaline/PEM electrolysers between 2000 and 2024 to fit Wright's learning curve model.
* **Status:** **DEFERRED**
* **Why Unresolved:** Historical price survey datasets (such as BloombergNEF's Electrolyzer Price Surveys) are paywalled and proprietary. Publicly available reports have inconsistent system boundaries (stack-only vs. balance-of-plant) across years.
* **Mitigation / Model Treatment:**
  - The learning curve parameter `b_elec` remains **UNKNOWN** and M1 is disabled in baseline production runs (`use_m1_electrolyser_learning: false`).

---

---

# PHASE 23 UPDATE (Deep Evidence Acquisition, 2026-08-15)

### 1.5 Phase 23 status re-assessment (all five gaps)

1. **GAP 1 (fleet/route split): PARTIAL.** JPC FY2025-26 projected total
   ~220.33 MTPA recorded as PROJECT_PROPOSAL context in the fleet register;
   broad search confirmed MoS/JPC publish only aggregate capacity — the
   route-level crude split remains a documented GAP pending gated JPC Annual
   Statistics. Reconciliation gap 105.954 Mt reported as-is.
2. **GAP 2 (Coal-DRI charge): SCENARIO_ALTERNATIVES (retained).** Four evidence
   classes now documented (IBM national avg ~40% DRI; CEEW cluster ~12.5%
   scrap; BigMint FY2025 IF 59% DRI; technical literature 70-80% DRI). They
   measure different populations → no single route-specific point value is
   promotable under Rule Zero. Coal-DRI-EAF stays DEFERRED.
3. **GAP 3 (Coal-DRI-EAF economics): DEFERRED (retained).** No page-verified
   full-plant economics beyond existing CEEW SME Steel 2026 records (CAPEX 82 /
   OPEX 35 USD/t, EXTERNAL).
4. **GAP 4 (H2-DRI economics): PARTIALLY CLOSED.** +4 FROZEN_EXTERNAL records:
   electrolyser bounds 285/1067 USD/kWe (IEA p.108), India levelised cost
   USD 500-860/t (IEA Box 3.2 p.135), Vogl 2018 electricity 3.48 MWh/t and
   production cost 361-640 EUR/t (abstract, p.736). Full-plant CAPEX
   decomposition remains EXTERNAL_PENDING; route NOT_REPRESENTED in official
   runs. Vogl component split EXTERNAL (page not verified).
5. **GAP 5 (M1 dataset): DEFERRED / NOT_READY.** data/external/m1/ created with
   verified anchors only (IRENA 2018 PEM range; IEA 452 central; IEA 285-1067
   bounds). No >=15-observation qualifying series exists publicly (BNEF
   proprietary, IRENA snapshots only). M1 remains UNTRAINED and disabled.

### 1.6 Exact evidence still required (Phase 23, honest list)
- JPC Annual Statistics 2024-25 (gated): route-wise crude capacity table.
- Official IBM/MoS route-specific (DRI-IF / coal-DRI-EAF) charge ratio table.
- Page-verified Indian coal-DRI-EAF full-plant CAPEX/FOM/VOM (DPR/EPC/peer-reviewed).
- Vogl 2018 full text (ScienceDirect) or equivalent IEA/IRENA component CAPEX table.
- IRENA 2020 appendix / BNEF historical electrolyser cost series (page-level).

---

# PHASE 25 UPDATE (Deep Evidence Acquisition II, 2026-08-16)

### 1.7 Phase 25 status re-assessment (four remaining gaps)

1. **GAP 1 (Coal-DRI charge): SCENARIO_ALTERNATIVES (retained).** Phase 25 broad
   search re-confirmed the four evidence classes (IBM national avg ~40% DRI;
   CEEW 2024 cluster survey ~12.5% scrap avg across 30 plants in Bellary/
   Raipur/Raigarh; BigMint FY2025 IF 59% DRI; technical literature 70-80% DRI).
   They measure different populations (national aggregate vs surveyed cluster vs
   trade-reported vs plant-level guidance) -> no single route-specific point
   value is promotable under Rule Zero. The CEEW 2024 "12.5 per cent scrap"
   quote is now page-located (survey summary; 30 plants) and recorded as one
   evidence class. Coal-DRI-EAF stays DEFERRED.
2. **GAP 2 (Coal-DRI-EAF economics): DEFERRED (retained).** CEEW 2024 provides
   DRI-plant-level intensities (iron ore 1.4-2.0 t/t DRI; coal 0.9-1.6 t/t DRI;
   electricity 55-65 kWh/t DRI; p.6 / Figures 5,7,9) — but these are per-tonne
   DRI, not route-level per-tonne crude steel, and the full-plant CAPEX/FOM/VOM
   remains only from uncited commercial ranges ($150-300/t) -> NOT promotable.
   Existing CEEW SME Steel 2026 records (CAPEX 82 / OPEX 35 USD/t, EXTERNAL)
   retained unchanged.
3. **GAP 3 (H2-DRI-EAF full economics): EXTERNAL_PENDING (retained).** Phase 25
   verified the Vogl 2018 abstract verbatim (Lund portal): it contains NO CAPEX
   figure — only production cost 361-640 EUR/t, electricity 3.48 MWh/t, and
   competitiveness thresholds. The ~574 EUR/t CAPEX circulating in secondary
   summaries is NOT in the abstract (full text gated) -> full-plant CAPEX stays
   EXTERNAL_PENDING (documented as SC-10). No new promotion.
4. **GAP 4 (M1 dataset): COST SIDE STRENGTHENED / STILL NOT_READY.** An
   open-access peer-reviewed historical electrolyser CAPEX series was located
   and verified: Vatankhah Ghadim et al. 2025, Scientific Data, DOI
   10.1038/s41597-025-05951-4 (Zenodo 16417026). 15 annual mean observations
   (alkaline 2015-2022, PEM 2015-2023, USD/kW, system-level) added to
   data/external/m1/electrolyser_cost_deployment.csv as M1_ANCHOR_ONLY rows.
   M1 remains DEFERRED/NOT_READY because the paired cumulative installed
   capacity (GW) deployment series is still absent from all verified public
   sources (documented as SC-11). No synthetic data; M1 not fitted.

### 1.8 Exact evidence still required after Phase 25 (honest list)
- A cumulative electrolyser installed-capacity (GW) series by year (IEA Global
  Hydrogen Review / IRENA) to pair with the Phase 25 Nature SD 2025 cost series.
- Per-row stack-vs-system boundary verification for the Nature SD 2025 rows.
- Vogl 2018 full text (ScienceDirect) for the component CAPEX table (p. verified).
- Official IBM/MoS route-specific (DRI-IF / coal-DRI-EAF) charge ratio table.
- Page-verified Indian coal-DRI-EAF full-plant CAPEX/FOM/VOM (DPR/EPC/peer-reviewed).

---

# PHASE 25B UPDATE (Evidence Closure, 2026-08-16)

### 1.9 Phase 25B status re-assessment (four remaining gaps)

1. **GAP 1 (Coal-DRI charge): SCENARIO_ALTERNATIVES (retained).** Phase 25B
   re-confirmed the four evidence classes (IBM national avg ~40% DRI; CEEW
   2024 cluster survey ~12.5% scrap; BigMint FY2025 59% DRI; technical
   literature 70-80% DRI). They measure different populations -> no single
   route-specific point value is promotable under Rule Zero. Coal-DRI-EAF
   charge stays DEFERRED (IF data NOT borrowed). See
   COAL_DRI_CHARGE_RECONCILIATION.md.
2. **GAP 2 (Coal-DRI-EAF economics): PARTIALLY_CLOSED at CAPEX-anchor level /
   FULL-PLANT DEFERRED.** NEW: NITI Aayog 2026 "Financing Needs" (Vol. 9, Feb
   2026) reports Coal-based DRI-EAF capital cost 69,750 INR million/Mt (2025
   prices, ~840 USD/t at 83 INR/USD) and BF-BOF 73,385 — official Indian
   source, classified CANDIDATE (boundary not page-verified; provenance
   "Literature & Industry consultations"), NOT FROZEN. The brief's "USD 362
   million CEEW" lead was INVALIDATED: it does NOT appear in any CEEW steel
   report (misattributed; actual CEEW EE-measures ~USD 9.5B; CEEW report is
   2023 not 2025) — SC-13. Existing CEEW SME Steel 2026 records (CAPEX 82 /
   FOM 35 USD/t) retained.
3. **GAP 3 (H2-DRI-EAF full economics): EXTERNAL_PENDING (retained).** The
   brief's claimed H2-DRI-EAF CAPEX 69,750 INR million/Mt from NITI Aayog
   Vol.9 could NOT be verified — the researcher found only BF-BOF / Coal-DRI-
   EAF / NG-DRI-EAF rows; no H2-DRI-EAF row located (SC-12). No single
   2024-2025 component-level techno-economic study located; only uncited
   ranges (electrolyser 350-600 USD/kWe, shaft 300-500 USD/t, EAF 100-150
   USD/t, storage 10-50 USD/kg) -> NOT promotable. IEA GHR 2024 electrolyser
   CAPEX boundary (global ALK/PEM average, stack/BoP/EPC/installation)
   corroborates the frozen 452 USD/kWe boundary.
4. **GAP 4 (M1 dataset): COST=READY, DEPLOYMENT=PARTIAL, PAIRED=FALSE,
   M1 STILL DEFERRED/NOT_READY.** NEW (Phase 25B): verified IEA cumulative
   installed electrolysis capacity (year-end, dedicated water electrolysis,
   excl. chlor-alkali) recorded: total 0.33/0.57/0.70/1.39 GW (2020-2023) +
   ~2.0 GW (2024); technology split 2020-2023 (ALK 200/370/400/840 MW; PEM
   110/150/240/300 MW; Other 20/50/60/250 MW) sums match totals exactly (GHR
   2024 verbatim: "Installed water electrolyser capacity reached 1.4 GW by the
   end of 2023"). 17 deployment anchors added to
   data/external/m1/electrolyser_cost_deployment.csv (35 rows total); the 7
   technology-compatible cost rows now carry their tech-specific cumulative
   capacity. 7 compatible pairs < 15 -> PAIRED_DATASET_READY=FALSE. M1 NOT
   fitted; use_m1_electrolyser_learning=false. See
   M1_DEPLOYMENT_EVIDENCE_REPORT.md.

### 1.10 Exact evidence still required after Phase 25B (honest list — status after Phase 25C)
- ~~**Pre-2020 technology-specific cumulative capacity (2015-2019)**~~
  **RESOLVED in Phase 25C**: official IEA GHR 2021 chart data (2015-2020,
  ALK/PEM/SOEC/Unknown) extracted verbatim from the IEA chart page CSV; 25
  deployment anchors added; 15 Nature SD point pairs now formed.
- **Per-row stack-vs-system boundary verification for the Nature SD 2025 rows**
  -> THE remaining blocker for M1_READY (PAIRED_DATASET_READY = CONDITIONAL).
- ~~**NITI Aayog 2026 Vol.9 full PDF page verification ... H2-DRI-EAF row**~~
  **RESOLVED in Phase 25C**: full official PDF page-verified (Annexure-2,
  p.75); the H2-DRI-EAF row EXISTS at 69,750 INR million/Mt (SC-12 corrected);
  Coal-DRI-IF 10,000 and 100% Scrap-EAF 6,000 rows also captured. CAPEX
  boundary semantics still undefined by the source.
- Vogl 2018 full text (ScienceDirect) Tables 1/2 component CAPEX.
- ~~**Official IBM/MoS route-specific (DRI-IF / coal-DRI-EAF) charge ratio table**~~
  **PARTIALLY RESOLVED in Phase 25C**: official MoS GSI Report p.30 gives the
  national standalone-IF charge mix (59% DRI / 41% scrap, 2023-24); FROZEN
  withheld due to the IBM (~40% DRI) conflict (SC-16); coal-DRI-EAF still
  DEFERRED.
- Page-verified Indian coal-DRI-EAF full-plant CAPEX/FOM/VOM (DPR/EPC/peer-reviewed)
  -> PARTIALLY CLOSED in Phase 25C (NITI Aayog CAPEX candidate); FOM/VOM/lifetime
  still EXTERNAL_PENDING.

### 1.11 Phase 25C closure record (2026-08-16)
1. **GAP 4 (M1): PRE-2020 DEPLOYMENT CLOSED; M1 STILL DEFERRED.** Official
   IEA GHR 2021 chart (2015-2020) extracted verbatim from the IEA chart page
   CSV: ALK 133.77->175.76 MW, PEM 18.89->89.26 MW, SOEC 0->0.79 MW, Unknown
   7.03->21.12 MW; consistent with GHR 2021 p.116 text (290 MW, 61% ALK,
   31% PEM, SOEC 0.8 MW) and p.117 CAPEX (ALK 1,000-1,400, PEM 1,750
   USD/kW). 25 anchors added -> 42 deployment anchors; 60 CSV rows; 18 paired
   rows (15 Nature SD points). Readiness: COST=TRUE, DEPLOYMENT=TRUE,
   PAIRED=CONDITIONAL (boundary unverified + IEA vintage break, SC-14),
   M1=FALSE. See M1_PRE2020_DEPLOYMENT_REPORT.md and
   M1_PAIRED_DATASET_READINESS.md.
2. **GAP 2 (Coal-DRI charge): OFFICIAL NATIONAL IF REFERENCE IDENTIFIED.**
   MoS GSI Report 2025 p.30: standalone IF charge mix 59% DRI / 41% scrap
   (2023-24); gas DRI-EAF 85/15 (p.181, NG route). NSP 2017 policy scenario
   (DR-EAF 63/35/2, DR-IF 80/20) recorded as NATIONAL_POLICY_SCENARIO. FROZEN
   withheld (SC-16); Coal-DRI-EAF stays DEFERRED.
3. **GAP 2/3 (Coal-DRI-EAF economics): PARTIALLY CLOSED (CAPEX).** NITI
   Aayog Vol.9 Annexure-2 p.75 page-verified: Coal-DRI-EAF 69,750, Coal-DRI-IF
   10,000, Scrap-EAF 6,000 INR million/Mt (2025) as CANDIDATE_EXTERNAL; GSI
   SEC 7.0 Gcal/tcs; FOM/VOM/lifetime EXTERNAL_PENDING; USD 362m EE lead
   reconfirmed INVALIDATED (SC-13).
4. **GAP 3 (H2-DRI-EAF economics): CAPEX DECOMPOSITION VERIFIED.** Nature
   Comms 2025: EUR 716/tCS (100% DRI) incl. EAF + electrolyser (0.585 EUR/W)
   + shaft (308 EUR/tCS), EUR 2022, 20-yr lifetime; DIW 2024 medians 592/886
   EUR/t (attribution corrected, SC-15); NITI Aayog H2 row 69,750 verified
   (SC-12 corrected). CANDIDATE_EXTERNAL / cross-check only; FOM/VOM still
   EXTERNAL_PENDING. M1 interface unchanged.
5. **NO PARAMETER PROMOTED TO FROZEN in Phase 25C.** Freeze registry
   unchanged at 24 records. Official baseline untouched at
   506,663.08615429624 M USD.

### 1.11 PHASE 25D status re-assessment (Final Backend Closure, 2026-08-16)

1. **PROVENANCE & READINESS NOW MACHINE-READABLE (GAP 21/23).**
   `FINAL_BACKEND_PARAMETER_INVENTORY.csv/.yaml` (99 parameters) records
   source/unit/currency/base-year/boundary/population/provenance/confidence
   for every MILP-entering parameter; `FINAL_PARAMETER_READINESS_MATRIX`
   classifies each as FROZEN (56) / CANDIDATE (18) / PROJECT_PROPOSAL (8) /
   EXTERNAL_PENDING (17). No undocumented unknown remains.
2. **GUARDRAILS STRENGTHENED (GAP 22).** 13 new tests
   (`tests/test_backend_guardrails.py`): M1 pairing discipline (tech cost
   only with tech capacity, 1e-6 anchor equality), inventory completeness,
   pending-stays-null (never zero), priced-parameter currency/base-year,
   readiness taxonomy, and official-baseline immutability snapshots
   (economics + resource prices) to block candidate→official leakage.
3. **SCRAP AVAILABILITY STAYS EXPLICITLY UNCONSTRAINED (GAP 5/16).**
   `dynamic_scrap.enabled = false` in the official baseline; ScrapEngine is
   tested but inactive; no synthetic future scrap. Any Scrap-EAF
   lowest-cost statement carries the incomplete-parameterization qualifier.
4. **NO PARAMETER PROMOTED TO FROZEN in Phase 25D.** Freeze registry
   unchanged at 24 records (H2 full-plant capex status promoted to CANDIDATE).
   Official baseline untouched at 506,663.08615429624 M USD; 495 tests pass.

### 1.12 PHASE 25D evidence acquisition (final pass, 2026-08-16)

Primary sources downloaded and page-verified this pass:

1. **M1 boundary RESOLVED (Gap 1).** Nature Scientific Data 2025 cost rows
   verified EXACT against the Zenodo 16417026 V2.0 database (downloaded);
   boundary confirmed SYSTEM-level (>=1 MWe, USD/kW, USD 2024) via the paper
   methods + authors' Appl. Energy 2025 CAPEX definition + Buehler & Moest
   2024 IJHE supplementary database (downloaded, 549 CAPEX entries with
   Stack/System/Plant tags). M1 CSV base_year corrected to 2024; M1 remains
   DEFERRED (IEEE companion gated; IEA capacity-vintage break SC-14).
2. **Scrap availability QUANTIFIED & LEGISLATED (Gaps 5/16).** MoS GSI Report 2025:
   scrap consumption 33.36 MT FY24, domestic 25-30 MT/yr, imports 4.74-9.91 MT/yr.
   Ministry of Steel Rajya Sabha Answer (27 March 2026) reconfirmed these figures:
   national scrap consumption increased from 25.58 Mt in FY2019 to 33.36 Mt in FY2024;
   national EAF capacity grew to 43.99 Mt in FY2025-26. Derived: 100% Scrap-EAF NOT
   physically feasible (needs ~151 MT scrap); max scrap-route output ~23.8-31.8 Mt/yr.
3. **India fuel prices QUANTIFIED (Gaps 8/9).** PNGRB 2024: APM gas 7.3 to
   LNG 13 USD/mmBtu (model 6 USD/MBtu is low-side); CERC 2023-24: IEX
   open-access ~3.76 INR/kWh (~45 USD/MWh, matches model) to industrial
   7-10 INR/kWh. Recorded as EXTERNAL_CROSSCHECK scenario candidates.
4. **Coal-DRI charge enriched (Gap 2).** GSI Table 1.2(b): national EAF
   aggregate 49% hot metal / 28% coal DRI / 11% gas DRI / 13% scrap —
   confirms Indian EAFs are ISP-integrated and supports Coal-DRI-EAF
   DEFERRED. DRI coal intensity derivable as 0.44-0.88 t/t SCENARIO range
   (PNGRB 1.1 t coal/t DRI x charge shares); model input stays
   EXTERNAL_PENDING.
5. **H2-DRI India economics and plant CAPEX updated (Gap 4).** NITI Aayog 2026 Vol 9 p.75
   released candidate overnight CAPEX cost of 69,750 INR million/Mt (2025 prices).
   Berkeley IECC 2026: India H2-DRI-EAF baseline CAPEX ~USD 670/tpy (sensitivity 500-800),
   baseline LCOS ~USD 562/t (2030), H2 ~3 USD/kg. TERI Green Steel 2030: implied greenfield
   H2-DRI-EAF capex is ~USD 1.48bn based on 50% subsidy of USD 740m (INR 6,150 crore).
   This reduces the pending count from 18 to 17 by promoting `CAPEX_ANNUALISED_H2_DRI_EAF_PLANT`
   to CANDIDATE status in the freeze registry/readiness matrix (baseline stays null).
6. **Tata Steel Ludhiana EAF Project Registered (Punjab, March 2026):**
   0.75 MTPA 100% scrap-based greenfield EAF commissioned Punjab March 2026. Total investment
   ₹3,200 crore (implied unit CAPEX ~514 USD/t capacity). Supplied via Rohtak scrap recycling
   facility (40%). Registered as a localized project CAPEX anchor (CANDIDATE_EXTERNAL).
7. **CEEW 2023 USD 362 million correction:** Reconfirmed that the USD 362 million figure represents the
   CAPEX required for energy-efficiency measures (e.g. EAF charge preheating) for coal DRI-EAF, not
   greenfield route CAPEX. Registered as `CEEW_2023_COAL_DRI_EAF_EE_CAPEX` (CANDIDATE_EXTERNAL).
8. **Freeze registry count is 24 records; baseline untouched.** Evidence recorded in
   M1_BOUNDARY_AUDIT.csv, SCRAP_EAF_EVIDENCE.csv, COAL_DRI_CHARGE_EVIDENCE.csv,
   H2_DRI_ECONOMICS_EVIDENCE.csv, COAL_DRI_ECONOMICS_EVIDENCE.csv and the ledger (57 rows).

---

## 1.11 Phase 25E — final evidence pack (2026-08-16)

1. **M1 — final compatibility test PASSED (dataset READY, estimator NOT FITTED).**
   `M1_FINAL_DATASET.csv` (18 rows: 15 vetted Nature SD pairs + 3 excluded
   IEA/IRENA rows) and `M1_FINAL_AUDIT.csv` record 15/15 pairs compatible on
   technology / year / cost-boundary / capacity-metric / cumulative-capacity.
   COST=TRUE, DEPLOYMENT=TRUE, PAIRED=TRUE, **M1_READY=FALSE (NOT_FITTED)** —
   IEA capacity-vintage break at 2020 (SC-14, 2 pairs) and IEEE ISGT Asia 2023
   companion gated. No fit performed (guardrail-tested).
2. **H2-DRI-EAF economics — IEA-FOH 2019 cross-check integrated.** Official IEA
   *The Future of Hydrogen* Assumptions Annex downloaded and page-verified:
   H2-DRI-EAF CAPEX 945/855/755 USD/t **incl. electrolyser**, OPEX 16/18/20%,
   electricity 14.7/13.9/13.2 GJ/t, biomass 1.9 GJ/t, H2 47–68 kg/t DRI, 95%
   DRI charge, 25-yr life, 95% availability. All EXTERNAL_CROSSCHECK;
   electrolyser never added on top. Full-plant CAPEX stays CANDIDATE/EXTERNAL_PENDING.
3. **Scrap — official series + policy + project evidence.** `SCRAP_AVAILABILITY_SERIES.csv`:
   consumption 25.58→33.36 Mt (FY19→24), domestic 25–30 Mt/yr, imports
   4.74–9.91 Mt/yr, SSR Policy 2019 70–80 MTPA (SCENARIO), derived max
   scrap-route steel ~28–38 Mt/yr. EAF SEC 420–775 (avg ~480) kWh/t and EAF
   scrap charge share 40–80% (charge, not t/t) added to `SCRAP_EAF_EVIDENCE.csv`.
   Tata Ludhiana derived ₹4,267 crore/Mtpa recorded (PROJECT_SPECIFIC).
4. **Coal import benchmarks (MoC/DGCIS FY2023-24).** Coking 58.81 Mt
   (~USD 272/t) and non-coking 205.72 Mt (~USD 104/t) import-average unit
   values recorded as IMPORT_BENCHMARK; freeze prices unchanged (SC-21).
5. **New master evidence + manifest.** `FINAL_MASTER_EVIDENCE_DATA.csv/.yaml`
   (14 fully-provenanced rows); `source_manifest.yaml` += IEA-FOH-2019,
   MOC-IMPORTS-FY2024. Evidence ledger 61 → 74 rows. Matrices += labelled
   EXTERNAL_CROSSCHECK rows. **No parameter promoted; baseline invariant.**

---

## 1.12 Phase 25F — final closure (2026-08-16)

1. **H2_STATUS closed as EMERGING / PILOT / NOT_YET_COMMERCIAL (India).**
   MoS/MNRE green-hydrogen steel pilot scheme: Rs 455 crore till FY2029-30,
   7 pilots (2 Scheme A 100% H2 DRI / 2 Scheme B H2 BF injection / 3
   Scheme C partial shaft substitution) — PIB PRID 2113589. Pilot capacity
   is NOT fleet capacity (guardrail-tested). MNRE SIGHT awarded green-H2
   production 412,000 t/yr (cumulative 862,000 t/yr per PIB PRID 2204464,
   Dec 2025) recorded as HYDROGEN_SUPPLY_SIDE_CONTEXT only.
2. **FINAL_ROUTE_ECONOMIC_COMPLETENESS.csv created.** All 6 routes marked
   economically_complete = FALSE with exact missing components (VOM, coal
   intensity + price basis, scrap intensity model input, charge ratios,
   H2 full-plant FOM/VOM). Solver running is never treated as completeness.
3. Evidence ledger 74 → 76 rows; master evidence data 14 → 16 rows;
   `H2_DRI_ECONOMICS_EVIDENCE.csv` 17 → 19 rows; source manifest += 
   MOS-H2-PILOTS-2024, MNRE-NGHM-SIGHT. +3 guardrail tests (28 in module).
4. **No parameter promoted; official baseline invariant.**

---

## 1.13 Phase 25G — final one-shot (2026-08-17)

1. **Scrap-EAF intensity — CANDIDATE_DERIVED anchor added.** CEEW 2023
   material-balance conversion factors (1 t crude steel = 1.25 coal-DRI /
   1.10 gas-DRI / 1.10 scrap / 1.10 hot metal) recorded as
   DERIVED_METHODOLOGY_ANCHOR. The 1.10 t scrap/t is the candidate for the
   Scrap-EAF model input slot — NOT a frozen observed Indian fact
   (guardrail-tested). Physical ceilings at 1.10: 22.73 / 27.27 / 30.33 Mt
   steel-equivalent added to `SCRAP_AVAILABILITY_SERIES.csv` as
   CANDIDATE_DERIVED bounds.
2. **GSI 2025 page-verified SEC (download now stored):** EAF SEC 420–775
   (avg ~480) kWh/t; **EIF SEC avg ~680 (range 580–800)** kWh/t (p.119,
   extract line 4020); EAF scrap utilisation limited to 40–80% by scrap
   availability.
3. **India H2 pilot CAPEX (Gensol/Matrix):** 50 TPD 100% green-H2 DRI,
   Rs 321 crore, 50% govt support — INDIA_H2_PILOT_CAPEX /
   PROJECT_SPECIFIC_EXTERNAL; never extrapolated to commercial scale.
4. **Global plant-level CAPEX cross-check (2025):** Scrap-EAF ~581 /
   BF-BOF ~561 / DRI-EAF ~501 USD/t; scrap feed ~400 USD/t —
   GLOBAL_CROSSCHECK only. **TERI SNAPFI** USD 9.3094bn BAT retrofit across
   223 DRI plants — RETROFIT_CAPEX, not greenfield.
5. Ledger 76 → 81 rows; master evidence 16 → 21 rows; source manifest += 3
   sources (29 → 32). +4 guardrail tests (32 in module). **No parameter
   promoted; official baseline invariant.**

---

## 2. Risk Assessment of Gaps

> [!WARNING]
> Citations of model pathways must explicitly state these data limitations. Projections for the transition from Coal-DRI-IF and the introduction of H2-DRI-EAF after 2030 are qualitative by-products of Vol.4 policy windows, not mathematical outputs of fully parameterized economics.
