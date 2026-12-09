# FINAL ROUTE ECONOMICS AUDIT

**Phase 25D — Final Backend Closure**
**Repository:** `D:\niti\steel-transition-model`
**Status:** COMPLETE — every route's economic state is classified; no undocumented cost term exists.

---

## 1. Scope and method

Every cost term entering the MILP objective was audited against its source
record in `PARAMETER_SOURCE_OF_TRUTH.md`, the external freeze registry
(`data/external/external_parameter_freeze.yaml`, 24 records), and the live
configs (`configs/optimization/baseline.yaml`, `configs/technologies/*.yaml`).
The machine-readable result is `FINAL_ROUTE_ECONOMICS_MATRIX.csv` (14 rows) and
`FINAL_BACKEND_PARAMETER_INVENTORY.csv` (99 rows).

Cost terms are: **CAPEX (annualised, USD/t)**, **FOM (fixed O&M, USD/t)**,
**VOM (variable O&M, USD/t)**. Overnight vs annualised is never mixed: the
official model consumes *annualised* CAPEX only; overnight CAPEX appears only
in the freeze registry with explicit unit labels.

## 2. Per-route economics (official baseline, frozen)

| Route | CAPEX (USD/t, ann.) | FOM (USD/t) | VOM (USD/t) | Status |
|---|---|---|---|---|
| BF-BOF | 73.0 | 68.0 | 0.0 (documented absence) | FROZEN (IEA Roadmap 2020 p.30) |
| NG-DRI-EAF | 95.0 | 87.0 | 0.0 (documented absence) | FROZEN (IEA Roadmap 2020 p.30) |
| Scrap-EAF | 46.0 | 43.0 | 0.0 (documented absence) | FROZEN (IEA Roadmap 2020 p.30) |

All three official values are IEA Iron & Steel Technology Roadmap 2020
main-case regional values (USD, base year 2020). VOM = 0.0 across all routes is
a **documented EXTERNAL_PENDING absence** (never a frozen fact; the source data
does not separate VOM from combined OPEX). This is enforced by
`tests/test_internal_completeness.py::test_vom_zero_is_documented_absence` and
the new `tests/test_backend_guardrails.py`.

## 3. Non-represented routes (freeze-registry economics, NOT in official baseline)

| Route | CAPEX (USD/t, ann.) | FOM (USD/t) | Status | Boundary caveat |
|---|---|---|---|---|
| Coal-DRI-EAF | 82.0 | 35.0 | CANDIDATE | USD 2019 basis (freeze); NOT injected into official baseline |
| Coal-DRI-IF | 61.5 | 26.0 | CANDIDATE | USD 2019 basis (freeze); NOT injected into official baseline |
| H2-DRI-EAF | None (full plant) | None | CANDIDATE | NITI Vol 9 CAPEX 69,750 INR million/Mt (2025 prices) candidate cost; baseline stays null; route disabled |

Coal-DRI and H2-DRI economics are recorded in the freeze registry but are
**not** part of the official Mode A costed space — this is the intended
Phase-19/20 "NOT_REPRESENTED" design, not an omission. The candidate NITI Aayog
Vol.9 CAPEX anchors (page-verified in Vol.9 Annexure-2) are recorded as
CANDIDATE, pending boundary verification:

| Route | NITI Vol.9 anchor (INR m/Mt, 2025) | ~USD/t at 83 INR/USD | Status |
|---|---|---|---|
| Coal-DRI-EAF | 69,750 | ~840 | CANDIDATE (boundary undefined) |
| H2-DRI-EAF | 69,750 | ~840 | CANDIDATE (boundary undefined) |
| Coal-DRI-IF | 10,000 | ~120 | CANDIDATE (boundary undefined) |
| 100% Scrap-EAF | 6,000 | ~72 | CANDIDATE (boundary undefined) |
| BF-BOF | 73,385 | ~884 | CANDIDATE cross-check vs IEA 73 USD/t annualised (not directly comparable) |

Phase 25D/Phase 25 also verified the following candidate/cross-check values:
- **CEEW 2023 Energy Efficiency CAPEX:** The USD 362 million figure represents the CAPEX required for energy-efficiency measures (retrofit/abatement, e.g. EAF charge preheating) for the coal DRI-EAF pathway, not greenfield plant CAPEX.
- **TERI Green Steel 2030 (Greenfield 2 Mt HRC plant):** Greenfield H2-DRI-EAF total CAPEX is implied at ~USD 1.48 billion (INR 12,300 crore) based on a 50% capital subsidy of USD 740 million (INR 6,150 crore).
- **Berkeley IECC 2026 (Techno-economic model):** India H2-DRI-EAF baseline CAPEX ≈ USD 670/tpy (sensitivity USD 500-800/tpy); baseline Levelised Cost of Steel (LCOS) ≈ USD 562/t.
- **Tata Steel Ludhiana EAF ( पंजाब / Punjab):** Greenfield 0.75 MTPA 100% scrap-based EAF commissioned March 2026. Total investment is ₹3,200 crore (implied ₹4,267 crore per Mtpa or ~514 USD/t capacity). Sourced locally via Rohtak scrap recycling facility (40%). Localized project-specific anchor (PROJECT_EXTERNAL / CANDIDATE_EXTERNAL), must not be generalized.

## 4. FOM/VOM provenance audit (Gap 12)

- The **4% of CAPEX as FOM convention is NOT used** in the official baseline:
  BF-BOF 68/73, NG-DRI-EAF 87/95, Scrap-EAF 43/46 are direct IEA table values
  (FROZEN_EXTERNAL), not percentage-derived.
- Coal-DRI / H2-DRI FOM (35/26 and None) come from the freeze registry as
  CANDIDATE_EXTERNAL / EXTERNAL_PENDING — no percentage shortcut.
- VOM is uniformly 0.0 **documented absence** — no route claims a sourced VOM.

## 5. Hidden None → zero check

`tests/test_internal_completeness.py` and the new guardrail
`test_inventory_pending_values_stay_null_never_zero` verify that no pending
cost term is silently converted to zero in the audit outputs or the inventory:
EXTERNAL_PENDING CAPEX/FOM remain null; VOM zero is only permitted with the
explicit documented-absence note.

## 6. Currency / base-year audit (Gaps 14)

| Term | Currency | Base year | Source |
|---|---|---|---|
| Official CAPEX/FOM | USD | 2020 | IEA Roadmap 2020 p.30 |
| Coal-DRI CAPEX/FOM (freeze) | USD | 2019 | freeze registry (IEA Roadmap 2020 basis) |
| Electrolyser CAPEX/OPEX | USD | 2019 | IEA Roadmap 2020 p.108 (Fig 2.12 notes) |
| NITI CAPEX anchors (candidate) | INR | 2025 | NITI Aayog Vol.9 Annexure-2 |
| H2-DRI CAPEX benchmark (Nature 2025) | EUR | 2022 | Johnson et al., Nat. Comms. 2025 (€716/tCS incl. EAF + electrolyser €0.585/W + shaft €308/tCS) |
| H2-DRI CAPEX benchmark (DIW 2024) | EUR | 2022 | Hüttel & Lehner, DIW DP 2082 (€592 excl. / €886 incl. electrolyser) |

No currency mixing occurs inside any single cost term. The inventory records
currency + base year for every priced parameter
(`test_inventory_priced_parameters_have_currency_and_base_year`).

## 7. Economic completeness by route

| Route | economically_complete | Interpretation |
|---|---|---|
| BF-BOF | no | CAPEX/FOM FROZEN; coking coal + ore intensities EXTERNAL_PENDING-under-allowance |
| NG-DRI-EAF | no | CAPEX/FOM FROZEN; ore 1.40 EXTERNAL_PENDING-under-allowance |
| Scrap-EAF | no | CAPEX/FOM FROZEN; scrap intensity EXTERNAL_PENDING in shared registry (1.05 FROZEN evidence record, not model input) |
| Coal-DRI-EAF | no | full-plant economics CANDIDATE_EXTERNAL, coal term EXTERNAL_PENDING |
| Coal-DRI-IF | no | full-plant economics CANDIDATE_EXTERNAL, coal term EXTERNAL_PENDING |
| H2-DRI-EAF | no | full-plant CAPEX/FOM EXTERNAL_PENDING |

**No route claims ECONOMICALLY_COMPLETE** — this is the honest Phase-19/20
conclusion and remains true after this audit.

## 8. Conclusions

1. All three official routes carry page-verified frozen economics (IEA 2020).
2. VOM absence is explicit and tested, never silent.
3. Coal-DRI/H2-DRI economics are correctly quarantined in the freeze registry /
   candidate namespace and never injected into the official baseline
   (`test_official_baseline_economics_snapshot_unchanged`).
4. The single remaining economics blocker for full route comparability is the
   H2-DRI-EAF full-plant CAPEX/FOM (EXTERNAL_PENDING) plus the coal-DRI coal
   price-basis term.

## 9. Phase 25E — IEA Future of Hydrogen route cross-checks

`FINAL_ROUTE_ECONOMICS_MATRIX.csv` gained three explicitly-labelled
EXTERNAL_CROSSCHECK rows (Phase 25E, from the downloaded and page-verified
IEA *The Future of Hydrogen* Assumptions Annex 2019, Steel table):

| Route | Gross CAPEX (USD/t capacity) | Annual OPEX (% CAPEX) | Notes |
|---|---|---|---|
| BF-BOF | 600 (all periods) | 23 | electricity 0.7 / coal 18.0 / gas 1.0 GJ/t |
| NG-DRI-EAF | 590 (all periods) | 25 | electricity 2.5 / coal 0.5 / gas 10.1 GJ/t; 95% DRI charge |
| H2-DRI-EAF | 945 / 855 / 755 (today/2030/LT) | 16 / 18 / 20 | electricity 14.7/13.9/13.2 GJ/t; **CAPEX INCLUDES electrolyser**; 25-yr life; 95% availability |

Critical boundary rule (now guardrail-tested): IEA-FOH H2-DRI-EAF CAPEX
**already includes electrolyser costs** — electrolyser must never be added on
top. These are EXTERNAL_CROSSCHECK only (2019 USD); the official model freeze
(annualised IEA Roadmap 2020 values) is unchanged, and full-plant H2-DRI-EAF
CAPEX stays CANDIDATE_EXTERNAL (NITI 69,750 INR m/Mt) / EXTERNAL_PENDING.
