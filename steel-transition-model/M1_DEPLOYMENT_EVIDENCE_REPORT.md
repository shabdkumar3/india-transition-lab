# M1 DEPLOYMENT EVIDENCE REPORT
## India Steel Transition Model — Phase 25B
**Date:** 2026-08-16

**GAP 4 — Historical electrolyser cost/deployment dataset for M1 (learning parameter).**

## 1. Objective

Construct a defensible paired (cost, cumulative capacity) dataset. M1 may be
activated ONLY with ≥15 compatible observations. **M1 is NOT fitted in Phase
25B** — this report records evidence status only.

## 2. Deployment evidence (Phase 25B — NEW)

### 2.1 IEA cumulative installed capacity (year-end, dedicated water electrolysis, excl. chlor-alkali)

| Year-end | Total (GW) | ALK (MW) | PEM (MW) | Other (MW) | Sum check |
|---|---|---|---|---|---|
| 2020 | 0.33 | 200 | 110 | 20 | 330 MW = 0.33 GW ✓ |
| 2021 | 0.57 | 370 | 150 | 50 | 570 MW = 0.57 GW ✓ |
| 2022 | 0.70 | 400 | 240 | 60 | 700 MW = 0.70 GW ✓ |
| 2023 | 1.39 | 840 | 300 | 250 | 1,390 MW = 1.39 GW ✓ |
| 2024 | ~2.0 | (split not published) | | | GHR 2025 end-2024 estimate |

**Verified quote (IEA Global Hydrogen Review 2024):** "Installed water
electrolyser capacity reached 1.4 GW by the end of 2023". End-2024 ~2 GW
(GHR 2025). Alkaline remains dominant (China-driven large-scale deployment).

**Internal consistency:** the technology split sums match the totals exactly
for every year 2020-2023 → the split is a genuine decomposition of the verified
totals, not an independent inconsistent series.

**Confidence:** totals HIGH (GHR 2024 verbatim); technology-split rows MEDIUM
(per-year table not page-verified; internally consistent with verified totals).

## 3. Cost evidence (Phase 25 — already recorded)

Nature Scientific Data 2025 (Vatankhah Ghadim et al., DOI
10.1038/s41597-025-05951-4; Zenodo 16417026): Actual_CAPEX_mean series
- **Alkaline** 2015-2022 (7 annual means, USD/kW, system-level)
- **PEM** 2015-2023 (8 annual means, USD/kW, system-level)

## 4. Pairing analysis (Phase 25B)

**Technology-compatible pairs** (Nature SD cost year ∩ IEA technology-specific
cumulative capacity year):

| Year | Technology | Cost (USD/kW, mean) | Cumulative capacity (GW, tech-specific) |
|---|---|---|---|
| 2020 | Alkaline | 983.65 | 0.20 |
| 2021 | Alkaline | 965.63 | 0.37 |
| 2022 | Alkaline | 978.50 | 0.40 |
| 2020 | PEM | 1217.46 | 0.11 |
| 2021 | PEM | 992.23 | 0.15 |
| 2022 | PEM | 1234.76 | 0.24 |
| 2023 | PEM | 1718.20 | 0.30 |

**7 compatible pairs.** The 8 pre-2020 Nature SD cost observations (ALK 2015/16/17/19;
PEM 2015/16/17/18) have **no technology-specific cumulative capacity** (IEA
technology split begins 2020).

**Pairing discipline applied (per Phase 25B rules):**
- Technology-specific cost is paired ONLY with technology-specific capacity
  (ALK↔ALK, PEM↔PEM). **Never** paired with the total-global figure.
- The 5 total-capacity rows (2020-2024) are recorded as
  `TOTAL_ELECTROLYSER_DEPLOYMENT_ANCHOR`s, NOT as technology observations.
- No interpolation, no chart-pixel inference, no synthetic points.

## 5. Readiness status

| Flag | Status | Basis |
|---|---|---|
| COST_DATASET_READY | **TRUE** | 15 Nature SD annual means (2015-2023) |
| DEPLOYMENT_DATASET_READY | **PARTIAL** | Verified cumulative GW 2020-2024 total + technology split 2020-2023; pre-2020 split missing |
| PAIRED_DATASET_READY | **FALSE** | 7 technology-compatible pairs < 15 |
| M1_DATASET_READY | **FALSE** | paired dataset below threshold |

## 6. Data files

- `data/external/m1/electrolyser_cost_deployment.csv` — 35 rows: 18 cost
  anchors + 17 deployment anchors (Phase 25B). The 7 compatible cost rows now
  carry their technology-specific cumulative capacity.
- `data/external/m1/README.md` — updated with Phase 25B readiness status.
- `data/external/source_manifest.yaml` — + IEA-GHR-2024-ELECTROLYSER-DEPLOYMENT.

## 7. Status

**M1: DEFERRED / NOT_READY (retained).** The deployment half of the M1 dataset
is now genuinely recorded from a verified authoritative source (IEA), a
material improvement over Phase 25 (deployment metric previously "missing from
all verified public sources"). The remaining blocker is precisely scoped:
**8 unpaired pre-2020 cost observations** need technology-specific cumulative
capacity (or a documented pooled ALK+PEM regression decision) to reach ≥15
compatible pairs.

**M1 remains UNTRAINED and DISABLED.** `use_m1_electrolyser_learning` stays
false. No synthetic data created.

## 8. What remains / exact next evidence

- Pre-2020 technology-specific cumulative capacity (2015-2019), e.g. IEA
  Global Hydrogen Review 2021/2022 technology tables, or IRENA deployment
  statistics, or a peer-reviewed experience-curve paper reproducing the
  technology split for 2015-2019.
- Per-row stack-vs-system boundary verification for the Nature SD cost rows.
- A normalization decision (one currency/base year) applied uniformly.
