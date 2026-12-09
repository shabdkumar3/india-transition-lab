# PARAMETER FREEZE CHANGELOG
## India Steel Transition Model — Parameter Freeze Log
**Date:** 2026-08-15 (Phase 21/22 Final Update)

This document is the historical changelog of all modifications made to the parameter freeze registers across all scientific data closure phases (1–22).

---

## Phase 25 Update (2026-08-16) — Deep Evidence Acquisition II (no parameter promotions)

### Change 21 — M1 dataset: cost side strengthened with Nature Scientific Data 2025 (NO PROMOTION)
* **Action:** DOCUMENT / ANCHOR EXPANSION ONLY — no parameter promoted to FROZEN_EXTERNAL.
* **Dataset:** data/external/m1/electrolyser_cost_deployment.csv expanded 3 → 18 rows.
* **New evidence:** Vatankhah Ghadim et al. 2025, Scientific Data, DOI 10.1038/s41597-025-05951-4 (open access; Zenodo 16417026, V2.0). Historical Actual_CAPEX series: alkaline 2015-2022 mean 1164.59→978.50 USD/kW; PEM 2015-2023 mean 2621.81→1718.20 USD/kW (USD/kW, system-level per database convention).
* **Provenance of new rows:** M1_ANCHOR_ONLY, MEDIUM confidence (boundary not per-row verified).
* **Status after:** M1 remains DEFERRED / NOT_READY — the paired cumulative installed capacity (GW) deployment series is still absent from all verified public sources. No synthetic data; M1 not fitted.

### Change 22 — H2-DRI-EAF full-plant CAPEX: still EXTERNAL_PENDING (no change, re-verified)
* **Action:** NO PROMOTION. Phase 25 verified the Vogl 2018 abstract verbatim (Lund portal): it contains NO CAPEX figure; the ~574 EUR/t CAPEX in secondary summaries is full-text-only (ScienceDirect gated). Documented as SC-10.
* **Status after:** CAPEX_ANNUALISED_H2_DRI_EAF_PLANT and OPEX_FIXED_H2_DRI_EAF_PLANT remain null / EXTERNAL_PENDING.

### Change 23 — Coal-DRI charge + resource intensities: still SCENARIO_ALTERNATIVES / DEFERRED (no change)
* **Action:** NO PROMOTION. CEEW 2024 cluster survey (~12.5% scrap avg, 30 plants) page-located; IBM (~40% DRI), BigMint (59% DRI), technical literature (70-80% DRI) retained as scenario classes. CEEW 2024 DRI-plant-level intensities (ore 1.4-2.0, coal 0.9-1.6 t/t DRI; p.6/Figs 5,7,9) are per-tonne-DRI, NOT route-level crude-steel values.
* **Status after:** INTENSITY_NON_COKING_COAL_COAL_DRI_EAF/_IF and INTENSITY_IRON_ORE_COAL_DRI_EAF/_IF remain null / EXTERNAL_PENDING; Coal-DRI-EAF economics DEFERRED.

### Verification status (Phase 25)
* **Baseline Integrity:** Mode A baseline objective remains **506,663.08615429624 M USD**.
* **Test Suite:** full suite passes (478 prior + any Phase 25 additions).
* **M1 CSV / README / manifest / contradictions:** updated and synchronized.

---

## Phase 23 Update (2026-08-15) — H2-DRI Deep Evidence Acquisition

### Change 15 — CAPEX_ELECTROLYSER_H2DRI_BOUNDS: promoted to FROZEN_EXTERNAL (PROMOTE)
* **Value:** bounds **285 USD/kWe (low, 74% LHV) / 1,067 USD/kWe (high, 64% LHV)**, value null (bounds only)
* **Technology:** H2-DRI-EAF (electrolyser component)
* **Source:** IEA Iron & Steel Technology Roadmap 2020, p.108, Notes to Fig 2.12 (stored extract lines 5222-5224)
* **Normalization:** Direct extraction (overnight, USD/kWe; 8% discount, 25-yr, 95% CF in Fig 2.12)
* **Confidence:** HIGH
* **Notes:** Corroborates the frozen central 452 USD/kWe (Change 11). M1 interface unchanged (electrolyser-only scaling).

### Change 16 — LEVELISED_COST_H2_DRI_INDIA: promoted to FROZEN_EXTERNAL (PROMOTE)
* **Value:** bounds **500 - 860 USD/t crude steel** (value null; levelised cost, NOT annualised CAPEX)
* **Technology:** H2-DRI-EAF (full route, India-specific)
* **Source:** IEA Iron & Steel Technology Roadmap 2020, Box 3.2, p.135 (stored extract lines 6488-6494), 95% CF, grid electricity USD 30-90/MWh
* **Confidence:** HIGH
* **Notes:** Makes H2-DRI economically interpretable at route level for India. Full-plant CAPEX decomposition stays EXTERNAL_PENDING.

### Change 17 — ELECTRICITY_H2_DRI_VOGL: promoted to FROZEN_EXTERNAL (PROMOTE)
* **Value:** **3.48 MWh/t liquid steel**
* **Technology:** H2-DRI-EAF
* **Source:** Vogl, Åhman & Nilsson 2018, J. Cleaner Production 203:736-745, abstract p.736 (verified via Lund University research portal)
* **Confidence:** HIGH (abstract-verified)

### Change 18 — PRODUCTION_COST_H2_DRI_VOGL: promoted to FROZEN_EXTERNAL (PROMOTE)
* **Value:** bounds **361 - 640 EUR/t steel** (EUR 2015, 1 Mt/yr reference; value null — levelised production cost, not a model CAPEX input)
* **Technology:** H2-DRI-EAF
* **Source:** Vogl et al. 2018, abstract p.736
* **Confidence:** HIGH (abstract-verified)

### Change 19 — CAPEX_COMPONENTS_H2_DRI_VOGL: recorded EXTERNAL (NOT promoted)
* **Value:** null (component ranges in scope: electrolyser 600-800 EUR/kW, DRI shaft ~170-200 EUR/t, EAF ~100-120 EUR/t, total ~1000-1400 EUR/t)
* **Why not frozen:** Table 1/2 page NOT independently verified (ScienceDirect gated) → Rule Zero criterion 7 unmet. EXTERNAL scenario context only.

### Change 20 — M1 dataset: DEFERRED / NOT_READY (no promotion)
* Created data/external/m1/electrolyser_cost_deployment.csv + README with verified anchors only (IRENA 2018 PEM 1000-2000 USD/kW; IEA 452 central; IEA 285-1067 bounds). No synthetic data. M1 remains untrained and disabled.

---

## Phase 21/22 Final Update (2026-08-15)

### Change 14 — GRID_EMISSION_FACTOR_INDIA_2024: promoted to FROZEN_EXTERNAL (PROMOTE)
* **Value:** **0.727 tCO2/MWh**
* **Technology:** GRID
* **Source:** Central Electricity Authority (CEA), Ministry of Power, Government of India. CO2 Baseline Database for the Indian Power Sector, Version 20.0 (December 2024).
* **Boundary:** Weighted average Combined Margin emission factor for all grid-connected power stations in India.
* **Extraction:** FY2023-24 weighted average Combined Margin table (FY2022-23 alternate value: 0.716 tCO2/MWh).
* **Normalization:** Direct extraction.
* **Confidence:** HIGH
* **Notes:** Anchors the Mode B NZS green electricity pathway. Does NOT enter the Mode A MILP objective.

### Retained Registers (Phase 22 Re-verification)
* **`INTENSITY_SCRAP_SCRAP_EAF` = 1.05 t/t (FROZEN_EXTERNAL):** Xylia et al. 2018 Table 2 p. 1063.
* **`CAPEX_ELECTROLYSER_H2DRI` = 452 USD/kWe (FROZEN_EXTERNAL):** IEA Roadmap 2020 p. 108.
* **`OPEX_ELECTROLYSER_H2DRI` = 7 USD/kWe/yr (FROZEN_EXTERNAL):** IEA Roadmap 2020 p. 108.
* **`INTENSITY_COKING_COAL_BF_BOF` = 0.89 t/t (EXTERNAL):** Mission Coking Coal 2021 Table 1 pp. 10-11.
* **`INTENSITY_NON_COKING_COAL_COAL_DRI_IF` / `_EAF` = null (EXTERNAL_PENDING):** Charge ratios unresolved.
* **`CAPEX_ANNUALISED_H2_DRI_EAF_PLANT` = null (EXTERNAL_PENDING):** Full-plant CAPEX decomposition unverifiable in primary extract.

### Verification status
* **Baseline Integrity:** Re-verified. Mode A baseline objective remains **506,663.08615429624 M USD**.
* **Test Suite:** **473 / 473 passed**.
* **YAML/CSV mirrors:** Synchronized and verified by `test_root_final_freeze_matches_data_external_source`.

---

## Phase 20 Update (2026-08-15)

### Change 10 — INTENSITY_SCRAP_SCRAP_EAF: null/EXTERNAL_PENDING → 1.05/FROZEN_EXTERNAL (PROMOTE)
* **Value:** **1.05 t/t** (base; bounds retained)
* **Provenance:** **FROZEN_EXTERNAL**
* **Source:** Xylia et al. 2018, Energy Efficiency 11(5), Table 2 p. 1063
* **Boundary:** Scrap charged / t crude steel out (pure-scrap EAF, melt yield ~95.2 %)

### Change 11 — CAPEX_ELECTROLYSER_H2DRI / OPEX_ELECTROLYSER_H2DRI → FROZEN_EXTERNAL (PROMOTE)
* **Value:** **452 USD/kWe** CAPEX, **7 USD/kWe/yr** OPEX
* **Source:** IEA Iron & Steel Technology Roadmap 2020, p. 108 (extract line 5144)

### Change 12 — H2-DRI-EAF full-plant economics → EXTERNAL_PENDING (DEMOTE, correction)
* **Value:** demoted to **null / EXTERNAL_PENDING** (not verifiable in stored IEA extract)

---

## Round 3 / Prior Updates (2026-08-14)
* **Change 1 — INTENSITY_COKING_COAL_BF_BOF:** Promoted to **0.89 t/t** (Mission Coking Coal 2021).
* **Change 2 — INTENSITY_SCRAP_SCRAP_EAF:** Demoted to **null / EXTERNAL_PENDING** (worldsteel blended-route mismatch).
* **Change 3 — INTENSITY_NON_COKING_COAL_COAL_DRI_EAF:** Demoted to **null / EXTERNAL_PENDING** (CEEW is per-DRI, EAF charge ratio unresolved).
* **Change 4 — INTENSITY_NON_COKING_COAL_COAL_DRI_IF:** Demoted to **null / EXTERNAL_PENDING** (charge ratio conflict IBM vs CEEW).
* **Change 5/6 — INTENSITY_IRON_ORE_COAL_DRI_EAF / _IF:** Demoted to **null / EXTERNAL_PENDING**.
