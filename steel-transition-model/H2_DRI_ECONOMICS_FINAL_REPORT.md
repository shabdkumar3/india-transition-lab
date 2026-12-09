# H2-DRI-EAF Economics — Final Evidence Report (Phase 25C)

## 1. Bottom line

**Status: PARTIALLY_CLOSED for CAPEX (verified external decomposition +
Indian official candidate); FOM/VOM/lifetime full package still
EXTERNAL_PENDING.**

| Component | Phase 25C status | Value / evidence |
|---|---|---|
| H2-DRI-EAF full CAPEX (EU/global cross-check) | EXTERNAL_BOUNDARY_CROSSCHECK | Nature Comms 2025: **EUR 716/tCS (100% DRI), EUR 2022** — includes EAF + electrolyser (EUR 0.585/W) + reduction shaft (EUR 308/tCS) |
| H2-DRI-EAF CAPEX (literature medians) | EXTERNAL_BOUNDARY_CROSSCHECK | DIW 2024 (Hüttel & Lehner): DRP+EAF excl. electrolyser **EUR 592/t (n=11)**; incl. electrolyser **EUR 886/t (n=4)** |
| H2-DRI-EAF CAPEX (India official candidate) | CANDIDATE_EXTERNAL | NITI Aayog 2026 Vol.9: **69,750 INR million/Mt, 2025 prices** (~840 USD/t) — Annexure-2 p.75; boundary undefined |
| Electrolyser CAPEX | FROZEN_EXTERNAL (unchanged) | 452 USD/kWe (IEA Iron & Steel Roadmap 2020); corroborated by GHR 2021 p.117 (ALK 1,000-1,400, PEM 1,750 USD/kW) and Nature Comms 2025 (EUR 0.585/W) |
| Electrolyser OPEX | FROZEN_EXTERNAL (unchanged) | 7 USD/kWe/yr |
| DRI shaft CAPEX | EXTERNAL (cross-check only) | EUR 308/tCS (Nature 2025); EUR 299/t DRP median (DIW 2024) |
| EAF CAPEX | EXTERNAL (cross-check only) | EUR 247/tCS standalone (Nature 2025); EUR 254/t median (DIW 2024) |
| BOP / EPC / site infrastructure | EXTERNAL_PENDING | no source-supported India value |
| FOM / VOM (route-level) | EXTERNAL_PENDING | not closed |
| Lifetime | CROSS-CHECK | 20 years EAF + H2-DRI-EAF; 10 years electrolyser (80,000 h) (Nature 2025) |

## 2. Nature Communications 2025 — component decomposition VERIFIED (page-level)

- **Source:** Johnson, Åhman, Nilsson, Li (2025), "Emerging green steel
  markets surrounding the EU emissions trading system and carbon border
  adjustment mechanism", *Nature Communications* 16:9087,
  DOI 10.1038/s41467-025-64440-9 (open access, PMC12518805).
- **Methods — Economics (verbatim, EUR 2022):**
  - "The CAPEX for brownfield and greenfield BF-BOF investments were
    **EUR 228 and EUR 592/tCS** respectively, and **EUR 247/tCS** for a
    standalone EAF."
  - "The EAF is also included in the **H2-DRI-EAF CAPEX of EUR 716/tCS
    (100% DRI)** along with the electrolyser at **EUR 0.585/W** and
    **EUR 308/tCS for the reduction shaft**."
  - "Annualised capital investment costs were calculated using a discount
    rate equivalent to the WACC of 8%, with a 19 year lifetime for ... BF-BOF
    ... and 10.5 year lifetime for relinings. **20-year lifetimes were
    selected for EAF and H2-DRI-EAF investments**, hence the CAPEX for the
    electrolyser was double counted (EUR 1.17/W) to account for the predicted
    lifetime of 10 years (80,000 operating hours)."
- **Boundary:** includes EAF + electrolyser + reduction shaft; mine /
  pelletisation NOT included; site infrastructure not itemised.
- **Use:** EXTERNAL_BOUNDARY_CROSSCHECK for the GAP 4 decomposition target.
  **Do NOT add electrolyser CAPEX on top** — it is already inside the
  EUR 716/tCS figure (boundary rule).

## 3. DIW Berlin 2024 — literature medians VERIFIED (excerpt-level)

- **Source:** Hüttel, A. & Lehner, J. (2024), "Revisiting Investment Costs
  for Green Steel", DIW Berlin Discussion Paper 2082 (EconStor 10419/295171;
  RePEc diw:diwwpp:dp2082).
- **Table (EUR/t steelmaking capacity, medians with n):**
  - DRI plant (DRP) only: **299 (n=10)**
  - EAF only: **254 (n=11)**
  - DRP + EAF **excluding electrolyser: 592 (n=11)**
  - DRP + EAF **including electrolyser: 886 (n=4)**
  - Announced green steel projects: 800/467/751/1600 (n=3/6/8/3)
- **Attribution correction (SC-15):** the Phase 25C brief's "2026 JRC
  compilation" of EUR 592/886 is actually the DIW Berlin **2024** paper —
  values match, attribution and year corrected. Full-text PDF is
  bot-gated; values captured from search-result table excerpts
  (page-level verification pending).
- **Use:** EXTERNAL_BOUNDARY_CROSSCHECK, EUR/t.

## 4. NITI Aayog 2026 — India official candidate (page-verified)

- **Source:** Financing Needs (Vol. 9), Annexure-2, **p.75**, "Investment
  cost – Million INR/Million tonnes – 2025 prices".
- **H2-DRI-EAF: 69,750 INR million/Mt (2025 prices)** — VERIFIED IN THE FULL
  OFFICIAL DOCUMENT (corrects Phase 25B's SC-12 finding that the row could
  not be verified; the row exists and equals the Coal/NG-DRI-EAF value).
- **Boundary audit:** undefined in the source (see
  COAL_DRI_ECONOMICS_FINAL_REPORT.md section 2) — no electrolyser-inclusion
  statement, no overnight/annualised statement.
- **Classification: CANDIDATE_EXTERNAL.** NOT FROZEN.

## 5. Cross-source boundary reconciliation

| Figure | Boundary | Includes electrolyser? |
|---|---|---|
| Nature 2025 EUR 716/tCS | EAF + shaft + electrolyser | YES |
| DIW 2024 EUR 592/t | DRP + EAF | NO |
| DIW 2024 EUR 886/t | DRP + EAF | YES |
| NITI Aayog INR 69,750 m/Mt | undefined | UNKNOWN |

The Nature and DIW figures bracket the "with/without electrolyser" question
(716 vs 592 + electrolyser). The NITI Aayog figure cannot be reconciled
until its boundary is stated.

## 6. M1 interface (unchanged)

- M1 may influence ONLY the electrolyser CAPEX component. The EUR 716/tCS
  full-plant figure must never be scaled by M1.
- M1 is not fitted in Phase 25C (M1_PAIRED_DATASET_READINESS.md).

## 6b. Phase 25E — IEA Future of Hydrogen cross-check set (page-verified)

Official IEA *The Future of Hydrogen* Assumptions Annex 2019 (downloaded,
`data/external/iea_future_of_hydrogen_assumptions_annex.pdf`; extract
`data/external/extracted/iea_foh_assumptions_annex.txt`) Steel table:

- **H2-DRI-EAF CAPEX 945 / 855 / 755 USD/t crude steel** (today / 2030 /
  long term), **explicitly includes electrolyser costs**; annual OPEX
  16 / 18 / 20% of CAPEX; electricity 14.7 / 13.9 / 13.2 GJ/t; biomass
  1.9 GJ/t; **H2 47–68 kg/t DRI** (midpoint used); **95% DRI charge**;
  25-yr lifetime; 95% availability.
- BF-BOF 600 USD/t / 23% OPEX; NG-DRI-EAF 590 USD/t / 25% OPEX (cross-check
  rows in `FINAL_ROUTE_ECONOMICS_MATRIX.csv`).
- Water electrolysis CAPEX 900 / 700 / 450 USD/kWe, OPEX 1.5%, LHV
  efficiency 64 / 69 / 74%.

Classification: **EXTERNAL_CROSSCHECK** (2019 USD; global). Never add
lelectrolyser on top of these CAPEX values. Guardrail-tested
(`test_master_evidence_no_electrolyser_double_count`).

## 6c. Phase 25G — first Indian H2-DRI pilot CAPEX (PROJECT_SPECIFIC)

**Gensol Engineering + Matrix Gas & Renewables (Oct 2024):** India's first
100% green-H2 steel facility pilot — vertical-shaft DRI, **50 TPD capacity,
total CAPEX Rs 321 crore (~USD 38m), 50% government CAPEX support** under
the National Green Hydrogen Mission. Classification:

- `INDIA_H2_PILOT_CAPEX` / `PROJECT_SPECIFIC_EXTERNAL` (ledger
  `GENSOL_MATRIX_H2_PILOT_2024`, evidence CSV `H2_INDIA_GENSOL_PILOT_CAPEX`).
- Do NOT extrapolate pilot CAPEX to a commercial 1 Mt/yr plant (pilot scale
  economics are not representative; guardrail-tested).
- Supports H2_STATUS = EMERGING / PILOT / NOT_YET_COMMERCIAL (India).

## 6d. Phase 25F — India H2 steelmaking status (official)

- **H2_STATUS = EMERGING / PILOT / NOT_YET_COMMERCIAL (India).** MoS/MNRE
  green-hydrogen steel pilot scheme: **Rs 455 crore till FY2029-30; 7 pilots
  awarded** (2 Scheme A: 100% H2 DRI; 2 Scheme B: H2 blast-furnace injection;
  3 Scheme C: partial shaft-furnace substitution). Ministry states
  hydrogen-based green steel is NOT yet commercially viable in India
  (PIB PRID 2113589; `MOS-H2-PILOTS-2024` in source manifest).
- **MNRE supply-side context:** National Green Hydrogen Mission SIGHT
  Mode-1 awarded 412,000 t/yr green-H2 production capacity (SECI portal;
  cumulative 862,000 t/yr per PIB PRID 2204464, Dec 2025) —
  HYDROGEN_SUPPLY_SIDE_CONTEXT only, not steel-sector demand.
- Consequence: H2-DRI must NOT be represented as an already-commercial
  Indian route, and pilot capacity must NOT enter the existing fleet.
  Guardrail-tested (`test_h2_steel_status_is_emerging_pilot_not_commercial`).

## 7. Status

- **CAPEX decomposition target: PARTIALLY CLOSED** (verified external
  components + Indian official candidate + IEA-FOH cross-check set).
- **FOM / VOM / full plant package: EXTERNAL_PENDING.**
- **India H2 route status: EMERGING / PILOT / NOT_YET_COMMERCIAL.**
- **Promotion: none.** All new values are CANDIDATE_EXTERNAL /
  EXTERNAL_BOUNDARY_CROSSCHECK / EXTERNAL_CROSSCHECK.
