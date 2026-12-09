# M1 Pre-2020 Deployment Evidence Report (Phase 25C)

**Status: CLOSED — official IEA chart data verified and recorded (anchors only, NOT a promoted parameter set)**

## 1. Objective

Close the M1 dataset's pre-2020 gap: technology-specific cumulative installed
electrolysis capacity for 2015-2019, needed to pair the 8 pre-2020 Nature
Scientific Data 2025 cost observations (ALK 2015/2016/2017/2019; PEM
2015/2016/2017/2018).

## 2. Source verified

| Field | Value |
|---|---|
| Source | IEA chart **"Global installed electrolysis capacity by technology, 2015-2020"** |
| Page | https://www.iea.org/data-and-statistics/charts/global-installed-electrolysis-capacity-by-technology-2015-2020 |
| Underlying report | IEA **Global Hydrogen Review 2021** (chart data source: IEA 2021 Hydrogen Projects Database), figure on **p.116** |
| Scope | Cumulative installed capacity, **dedicated water electrolysis**, year-end, **excluding chlor-alkali** |
| Acquisition | Chart data CSV extracted **verbatim** from the official IEA page's embedded `data-chart-csv` attribute (no pixel-reading, no interpolation) |
| Confidence | HIGH (exact chart series + internally consistent with GHR 2021 text) |

## 3. Verified chart data (MW)

| Year | Alkaline | PEM | SOEC | Unknown | Total (sum) |
|---|---|---|---|---|---|
| 2015 | 133.77 | 18.89 | 0.00 | 7.03 | 159.69 |
| 2016 | 136.85 | 20.55 | 0.00 | 7.40 | 164.80 |
| 2017 | 140.41 | 20.67 | 0.00 | 7.45 | 168.53 |
| 2018 | 145.83 | 37.75 | 0.07 | 7.56 | 191.21 |
| 2019 | 149.51 | 61.27 | 0.07 | 11.81 | 222.66 |
| 2020 | 175.76 | 89.26 | 0.79 | 21.12 | 286.93 |

## 4. Cross-checks passed

1. **GHR 2021 p.116 text** — "installed global electrolyser capacity of
   290 MW" (2020; chart total 286.93 MW, rounding-compatible).
2. **61% alkaline / 31% PEM (p.116)** — 175.76/286.93 = 61.3%; 89.26/286.93 =
   31.1%. Match.
3. **SOECs installed capacity of 0.8 MW (p.116)** — chart 0.79 MW. Match.
4. **Column sums equal row totals** for every year. Match.
5. **GHR 2021 p.117 CAPEX corroboration** — alkaline USD 1,000-1,400/kW; PEM
   USD 1,750/kW (system CAPEX, 2021 publication). Consistent with the frozen
   452 USD/kWe electrolyser parameter boundary (process equipment + EPC).

## 5. IEA internal revision documented (SC-14)

The GHR 2021 chart gives **2020 total 286.93 MW** (ALK 175.76 / PEM 89.26 /
SOEC 0.79 / Unknown 21.12), whereas the later IEA tracking page / Hydrogen
Projects Database gives **330 MW** (ALK 200 / PEM 110 / Other 20). This is a
data revision, not a contradiction between different metrics. Both series are
kept in the dataset with explicit source labels; pairs for 2015-2019 use the
GHR 2021 chart series, pairs for 2020+ use the tracking series.

## 6. Dataset integration

- **25 new deployment anchors** (2015-2019: Alkaline, PEM, SOEC, Unknown,
  Total) added to `data/external/m1/electrolyser_cost_deployment.csv`
  (all `M1_ANCHOR_ONLY`, confidence HIGH).
- Deployment anchors now total **42** (17 from Phase 25B 2020-2024 + 25 new),
  CSV total **60 rows** (18 cost + 42 deployment).
- The 8 pre-2020 Nature SD cost rows now carry their technology-compatible
  cumulative capacity (ALK 2015/2016/2017/2019; PEM 2015/2016/2017/2018).
- Paired rows total **18** (9 Alkaline + 9 PEM), of which **15** are Nature SD
  point observations (see M1_PAIRED_DATASET_READINESS.md).

## 7. What was NOT done

- No chart-pixel estimation, no interpolation, no extrapolation, no inferred
  technology split.
- No synthetic data. No learning-curve fit. M1 remains DEFERRED.
- The Bühler et al. (2024, IJHE 89:105-116) experience-curve underlying
  dataset was searched for (Zenodo / TU Dresden / journal supplementary) and
  was **not found publicly downloadable** — the paper's methodology is noted
  but no observations were imported from it.
