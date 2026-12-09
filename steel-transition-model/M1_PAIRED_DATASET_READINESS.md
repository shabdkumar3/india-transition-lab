# M1 Paired Dataset Readiness (Phase 25C, updated Phase 25D)

## 1. Decision summary

| Metric | Value | Status |
|---|---|---|
| COST_DATASET_READY | 18 cost rows (15 Nature SD annual means + 3 IEA/IRENA parameter rows) | TRUE |
| DEPLOYMENT_DATASET_READY | 42 deployment anchors, official IEA, 2015-2024 | TRUE |
| PAIRED_DATASET_READY | 18 paired rows (9 Alkaline + 9 PEM); **15 Nature SD point pairs** | CONDITIONAL — boundary criterion MET (Phase 25D) |
| M1_READY | — | **FALSE — DEFERRED** (no fit; per-row IEEE component detail gated; IEA capacity-vintage break documented) |

**Phase 25D change:** the cost-boundary blocker is now **RESOLVED** with
primary-source evidence (see §3). The 15 Nature SD pairs satisfy the numeric
(>=15) and boundary (system-level, USD 2024, technology-matched) criteria.
M1_READY nonetheless remains FALSE — the dataset is not fitted and two
documented caveats remain (IEEE companion per-row component detail gated;
IEA capacity-vintage break at 2020, SC-14).

## 2. The 15 Nature SD paired observations

Alkaline (cost mean, USD/kW, Nature SD 2025 — USD 2024; capacity, GW
cumulative, IEA):

| Year | Cost mean (USD/kW, 2024) | ALK capacity (GW) | Capacity source |
|---|---|---|---|
| 2015 | 1164.59 | 0.13377 | GHR 2021 chart |
| 2016 | 1138.42 | 0.13685 | GHR 2021 chart |
| 2017 | 978.50 | 0.14041 | GHR 2021 chart |
| 2019 | 1184.50 | 0.14951 | GHR 2021 chart |
| 2020 | 983.65 | 0.20 | IEA tracking |
| 2021 | 965.63 | 0.37 | IEA tracking |
| 2022 | 978.50 | 0.40 | IEA tracking |

PEM (cost mean, USD/kW, Nature SD 2025 — USD 2024; capacity, GW cumulative, IEA):

| Year | Cost mean (USD/kW, 2024) | PEM capacity (GW) | Capacity source |
|---|---|---|---|
| 2015 | 2621.81 | 0.01889 | GHR 2021 chart |
| 2016 | 1920.81 | 0.02055 | GHR 2021 chart |
| 2017 | 1670.27 | 0.02067 | GHR 2021 chart |
| 2018 | 1252.71 | 0.03775 | GHR 2021 chart |
| 2020 | 1217.46 | 0.11 | IEA tracking |
| 2021 | 992.23 | 0.15 | IEA tracking |
| 2022 | 1234.76 | 0.24 | IEA tracking |
| 2023 | 1718.20 | 0.30 | IEA tracking |

## 3. Phase 25D boundary audit (blocker 1 RESOLVED)

All 15 Nature SD cost rows were verified **exact** (4 decimal places) against
the official database (Zenodo record 16417026, V2.0 July 2025, "coding-friendly
cost database V1.0", sheets CAPEX-Alkaline/PEM Electrolysis, `Actual_CAPEX_mean`
rows). The boundary is now source-backed as **system-level, large-scale
(>=1 MWe), USD/kW, USD 2024**:

1. **Nature Scientific Data 2025 methods (page-verified):** "all cost values
   are expressed in USD per kW (for CAPEX)… and are inflation-adjusted to 2024
   USD"; scope is "Alkaline (ALK) and Proton Exchange Membrane (PEM)
   electrolysers (units with capacity of at least 1 MWe)".
2. **Authors' companion methodology** (Vatankhah Ghadim et al., Appl. Energy
   2025, open access): CAPEX = full-system investment, "generally includes
   equipment and infrastructure costs … installation costs (engineering,
   startup, and commissioning), and electrical infrastructure and
   interconnection costs".
3. **Independent cross-check — Bühler & Möst 2024** (IJHE 89:105-116,
   supplementary database actually downloaded, SI-1 Data Model, 549 CAPEX
   entries with explicit Stack/System/Plant level tags): system-level AEL/PEM
   CAPEX for the same years are of the same magnitude as the Nature actuals
   (e.g. AEL 2020 USD 750-1200 vs Nature 984; PEM 2020 USD 1000-1750 vs Nature
   1217; PEM 2022 USD 1000-1450 vs Nature 1235).

**Base-year correction applied (Phase 25D):** the 15 Nature rows previously
stored `base_year` = observation year (nominal); the database standardises all
values to **USD 2024**. The M1 CSV rows now carry `base_year = 2024` and a
verified system-boundary note (confidence HIGH). `M1_BOUNDARY_AUDIT.csv`
records the per-row classification (18 rows).

## 4. Remaining blockers (updated)

1. **IEEE ISGT Asia 2023 companion paper is gated** — per-row component
   composition of the Actual_CAPEX series is not independently page-verified
   (boundary confirmed by 3 converging lines of evidence, but not the gated
   primary table).
2. **IEA capacity-vintage break at 2020** (SC-14: GHR 2021 chart vs later
   tracking page; documented revision).
3. **The 3 IEA/IRENA cost rows remain USD 2019** — if included in a future
   fit they require explicit deflation to USD 2024 for a homogeneous series.
4. **No fit performed**: `use_m1_electrolyser_learning` untouched.

## 5. Explicit non-decisions

- **No learning-curve fit performed.** M1 stays DEFERRED.
- **No interpolation/extrapolation** of either series.
- **No pooling** of ALK and PEM pairs into one series.
- All 60 rows in `electrolyser_cost_deployment.csv` are `M1_ANCHOR_ONLY`
  (recorded evidence, not a parameter promotion).
