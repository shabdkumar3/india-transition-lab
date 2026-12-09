# FINAL SCRAP AUDIT

**Phase 25D — Final Backend Closure**
**Repository:** `D:\niti\steel-transition-model`
**Status:** COMPLETE — scrap economics and availability are explicitly
classified; machine-readable rows in `FINAL_RESOURCE_INTENSITY_MATRIX.csv` and
the completeness matrix.

---

## 1. Scrap intensity (pure Scrap-EAF) — Gap 4

**Physical meaning:** t scrap charged / t crude steel out, for a 100% scrap
metallic charge (pure Scrap-EAF route). This is a *gross scrap charge* — it
includes melting losses (~95% yield) and is NOT a scrap *share* of a blended
metallic charge.

| Value | Basis | Classification |
|---|---|---|
| **1.05 t/t** | Xylia et al. 2018, Energy Efficiency (Springer) 11(5):1055–1075, **Table 2, p.1063** — direct EAF route scrap input per t crude steel; corroborated by IEA Roadmap 2020 ch.1 notes ("Metallic input of 1.05–1.2 t per t steel") | **FROZEN_EXTERNAL evidence record** |
| 1.00–1.15 t/t | Scenario test band (Step-18 uncertainty study) | SCENARIO bounds |
| 0.88 / 0.71 t/t | worldsteel blended recycled-EAF route (scrap + DRI/hot metal) | **boundary mismatch — NOT used** |
| 1.08 t/t | Diagnostic override | **invalidated / diagnostic only** |
| 1.10 t/t | Prior round value | **invalidated** |

**Model state:** the shared registry (`steel_intensities.yaml`) keeps the
Scrap-EAF scrap intensity **null / EXTERNAL_PENDING** — the model does NOT
consume the 1.05 evidence value. This is deliberate: the 1.05 is a global
process-yield parameter (FROZEN evidence), but its promotion into the official
model input would change the Scrap-EAF cost term, and no Indian route-specific
point value satisfies Rule Zero for the model input slot. The candidate config
carries the 1.05 override
(`test_phase20_candidate_has_scrap_override`).

## 1b. Phase 25D official evidence (MoS GSI Report 2025, page-verified)

New primary-source evidence extracted this phase (MoS "Greening the Steel
Sector in India", 2025):

- **National scrap consumption FY2023-24: 33.36 Mt** (Table 1.1, p.30) —
  ~0.23 t scrap/t crude steel national average across ALL routes (NOT the
  pure Scrap-EAF intensity).
- **Domestic scrap availability stable at ~25-30 Mt/yr** (Fig 1.7 + §7.4.2,
  FY2018-24); imports 4.74-9.91 Mt/yr (FY2024: ~9.91 Mt; 25% of scrap used
  is imported).
- **21% of FY2023-24 crude steel (~30 Mt of 144 Mt) produced via the ferrous
  scrap route** (§7.4.2).
- **Policy scenario:** Steel Scrap Recycling Policy 2019 projects 70-80 MTPA
  scrap needed for 250 MTPA steel by 2030 (§7.4.2) — SCENARIO, not observed.

## 1c. 2026 Legislative Updates & Real Indian Project CAPEX Anchor

New primary-source evidence registered this phase:

- **Ministry of Steel Rajya Sabha Answer (27 March 2026):**
  - Official national scrap consumption increased from **25.58 Mt in FY2019** to **33.36 Mt in FY2024**.
  - Domestic scrap generation grew by 5.65 Mt, and imports increased by 2.13 Mt over this period.
  - National EAF capacity reached **43.99 Mt in FY2025-26** (up from 40.51 Mt in FY2019-20).
- **Tata Steel Ludhiana EAF Project (Punjab, Commissioned March 2026):**
  - Represents the first major **100% scrap-based greenfield EAF** commissioned in Ludhiana, Punjab.
  - Capacity: **0.75 MTPA**, total capital investment: **₹3,200 crore (INR 32,000 million)**.
  - Implied unit CAPEX: **₹4,267 crore per Mtpa (INR 42,667/t capacity)** ≈ **514 USD/t capacity** (or ~48 USD/t annualised).
  - Sourcing: Tata's Rohtak scrap recycling facility supplies approximately **40%** of the Ludhiana plant's scrap feed, with the remainder from other domestic/imported channels.
  - *Mitigation:* This is a localized project CAPEX anchor (PROJECT_EXTERNAL / CANDIDATE_EXTERNAL) and must NOT be generalized to the national route.

**Derived feasibility bound (Phase 25D, updated):** at the frozen 1.05
 t/t scrap intensity:
 - The ~33.36 Mt/yr historical scrap consumption bounds maximum EAF output to **~31.8 Mt steel/yr**.
 - The ~25-30 Mt/yr domestic scrap availability bounds output to **~23.8-28.6 Mt steel/yr**.
 - **100% Scrap-EAF (needs ~151 Mt scrap for 144 Mt steel) is NOT physically feasible under any evidence-based scrap supply bound.** This is now a source-backed, quantitative answer to the availability question (recorded in SCRAP_EAF_EVIDENCE.csv).

## 2. Scrap availability / physical constraint — Gap 5

**Model state:** the official baseline has `dynamic_scrap.enabled = false`.
The ScrapEngine (`src/steel_model/scrap/scrap_engine.py`) and cohort machinery
exist and are unit-tested (test_scrap_engine.py, test_scrap_cohort.py), but the
physical scrap-supply constraint is **not active in the official baseline**.
The 100% Scrap-EAF result under the unconstrained parameterization is therefore
a **least-cost upper bound**, not a physical feasibility statement.

**Evidence base:**
- IEA Roadmap 2020 (ch.1, p.63): scrap availability is limited by end-of-life
  steel stock and collection/sorting effectiveness; ~700 Mt/yr global obsolete
  scrap context.
- Ministry of Steel GSI Report (2025): Indian scrap generation and import
  dependence documented (route-level aggregates; secondary steel is scrap- and
  DRI-fed).
- No official year-by-year Indian domestic scrap-supply series is integrated;
  constructing one from steel-stock cohorts requires the retired-stock engine
  to be enabled with source-backed collection rates (EXTERNAL_PENDING).

**Consequence (interpretability rule, Gap 20):** wherever Scrap-EAF appears
lowest-cost, the result must be phrased as *"appears lowest-cost under the
current incomplete economic parameterization (scrap price 250 USD/t IEA-2020;
scrap availability unconstrained)"* — never as a physical feasibility claim.
This is enforced in the audit/explainability layer (FINAL_MODEL_
INTERPRETABILITY_REPORT.md).

## 3. Scrap price

250 USD/t (IEA Roadmap 2020 p.30, range 200–300; USD 2020; FROZEN_EXTERNAL,
volatile commodity flagged MEDIUM confidence). Used for Scrap-EAF scrap cost
and for the scrap component of other routes' charge where V4 shares apply.

## 4. Scrap in other routes (V4 shares)

BF-BOF 0.15, Coal-DRI-EAF 0.20, Coal-DRI-IF 0.15, NG-DRI-EAF 0.20, H2-DRI-EAF
0.20 t/t steel (V4 p.15, FROZEN). These are *scrap-to-route* intensities,
distinct from the pure-scrap Scrap-EAF charge.

## 5. Conclusions

1. **Scrap intensity:** the 1.05 t/t evidence is FROZEN (page-verified); the
   model input stays EXTERNAL_PENDING with candidate override — no silent
   promotion, no boundary mismatch. Independent 2024 EAF review (~1.038 t/t)
   corroborates magnitude.
2. **Scrap availability:** officially bounded by evidence — domestic
   ~25-30 Mt/yr + imports ~5-10 Mt/yr (~30-40 Mt total, FY2024); 21% of
   crude steel currently via scrap route; recycling-policy 2030 scenario
   70-80 MTPA. 100% Scrap-EAF is NOT physically feasible (needs ~4-5x the
   available scrap). The official baseline's unconstrained Scrap-EAF result
   is therefore a documented least-cost upper bound only.
3. The phrase "Scrap-EAF is cheapest" is never emitted without the incomplete-
   parameterization qualifier (Gap 20 satisfied).

## 6. Phase 25E — final evidence pack additions

New rows in `SCRAP_EAF_EVIDENCE.csv`, `SCRAP_AVAILABILITY_SERIES.csv` and
`FINAL_MASTER_EVIDENCE_DATA.csv` (Phase 25E):

- **Indian EAF SEC: 420–775 kWh/t liquid steel (avg ~480)** — MoS GSI 2025
  (34 EAFs, 36.61 Mt installed, 28.20 Mt production 2022-23, ~77% utilisation).
  Cross-check: freeze `INTENSITY_LIVE_ELECTRICITY_ROUTE_Scrap_EAF` (0.4 MWh/t =
  400 kWh/t) sits at the low end of this official range.
- **Indian EAF scrap charge share 40–80% of metallic charge** — CHARGE SHARE,
  NOT t/t steel; explicitly not convertible without yield evidence. The pure
  Scrap-EAF intensity (1.05 t/t) remains the frozen evidence.
- **Rajya Sabha 2026 series (MoS, 27-03-2026):** scrap consumption 25.58 Mt
  (FY2019) → 33.36 Mt (FY2024); domestic +5.65 Mt, imports +2.13 Mt; EAF
  capacity 40.51 Mt (FY2020) → 43.99 Mt (FY2025-26); 134 RVSFs across 22
  States/UTs; 465,393 vehicles scrapped. EAF capacity ≠ pure Scrap-EAF
  capacity (Indian EAFs are ISP-integrated).
- **Tata Steel Ludhiana (derived):** ₹3,200 crore / 0.75 MTPA ≈ ₹4,267
  crore/Mtpa (~USD 514/t capacity) — 100%-scrap EAF commissioned March 2026,
  ~50% renewable, CO₂ <0.3 t/t. PROJECT_SPECIFIC evidence that pure Scrap-EAF
  is commercially real in India; NOT generalised to national CAPEX.
- **SSR Policy 2019:** 70–80 MTPA scrap required for 250 MTPA steel by 2030 —
  SCENARIO_ALTERNATIVE (policy), never FROZEN observed availability.

`SCRAP_AVAILABILITY_SERIES.csv` now carries the full official series + policy
scenario + derived physical ceiling (max scrap-route steel ~28–38 Mt/yr),
each row with source and status (guardrail-tested).

## 7. Phase 25G — CEEW methodology anchor + IF SEC + 1.10-derived ceilings

- **CEEW 2023 material-balance conversion factors** (methodology anchor, NOT
  direct observed plant intensity): 1 t crude steel = 1.25 t coal-DRI,
  1.10 t gas-DRI, **1.10 t scrap**, 1.10 t hot metal. Status:
  `DERIVED_METHODOLOGY_ANCHOR`; the 1.10 t scrap/t factor is the
  **CANDIDATE_DERIVED** anchor for the Scrap-EAF model input slot — never a
  frozen observed Indian fact (guardrail-tested).
- **Indian EIF SEC (observed, GSI 2025 p.119):** ~1032 EIF units, 68.8 Mt
  installed, 50.4 Mt production (73% CU); SEC avg **~680 kWh/t liquid steel**,
  range **580–800**. Freeze Coal-DRI-IF electricity 0.7 MWh/t falls inside.
- **Physical Scrap-EAF ceilings at 1.10 t/t (CANDIDATE_DERIVED bounds):**
  25/1.10 ≈ 22.73 Mt (domestic low), 30/1.10 ≈ 27.27 Mt (domestic high),
  33.36/1.10 ≈ 30.33 Mt (FY2024 actual consumption). Recorded in
  `SCRAP_AVAILABILITY_SERIES.csv` as candidate bounds — never as official
  baseline hard constraints.
- **Global plant-level CAPEX cross-check (2025):** capacity-weighted
  Scrap-EAF ~581 / BF-BOF ~561 / DRI-EAF ~501 USD/t; scrap feed cost
  contribution ~400 USD/t. GLOBAL_CROSSCHECK only — not India frozen.
