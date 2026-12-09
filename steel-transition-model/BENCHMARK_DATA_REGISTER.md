# BENCHMARK DATA REGISTER (STEP 14)

Machine-readable source of the Vol.4 side of every benchmark comparison:
`configs/benchmark/vol4_register.yaml`. This document records each published
quantity, its source, its page, the derivation applied (if any), and every
caveat. **Only quantities Vol.4 actually publishes are registered.** Derived
values are explicitly marked `derived` and use published numbers only.

Source: NITI Aayog, *Scenarios Towards Viksit Bharat and Net Zero — Sectoral
Insights: Industry* (Vol. 4); text extraction
`data/external/extracted/vol4_industry.txt`.

---

## 1. Crude steel production (demand anchors) — `[V4]`

| Year | Value (Mt) | Source | Page |
|---|---|---|---|
| 2024 | 144.29 | prose; equals MoS FY2023-24 production | p.64 |
| 2050 | 624.00 | Table E1 / Figure 3.3 | p.25 / p.64 |
| 2070 | 821.00 | Table E1 / Figure 3.3 | p.25 / p.64 |

Identical in CPS and NZS. The model's `derive_annual_demand` uses
piecewise-linear interpolation between these anchors; the anchors reproduce
exactly (MATCH/A).

## 2. Technology mix 2070 — `[V4]` prose p.66

| Route | CPS | NZS |
|---|---|---|
| BF-BOF | 0.50 | 0.10 (**CCS-equipped**) |
| NG-DRI-EAF | 0.07 | not published |
| H2-DRI-EAF | 0.25 | 0.50 |
| Scrap-EAF | 0.18 | 0.40 |

Caveats: 2050 shares are NOT published numerically (chart-only, Figure 3.5),
so no 2050 mix comparison is attempted; coal routes (Coal-DRI-EAF/IF) are
not separately quantified in the prose. NZS BF-BOF is explicitly "equipped
with CCS" — the model has no CCUS representation, so that row is
NOT_COMPARABLE.

## 3. Scrap utilisation — `[V4]`

| Year | CPS | NZS | Source |
|---|---|---|---|
| 2025 | 0.20 | 0.20 | Table 3.1 / prose p.66 |
| 2050 | 0.20 | 0.30 | Table 3.1 / Figure 3.36 |
| 2070 | 0.20 | 0.40 | Table 3.1 / Figure 3.36 |

## 4. Emission intensity — base `[V4]`, per-year values `derived`

- Base 2025 sector average: **2.54 tCO2/t crude steel** (p.68).
- Reductions (p.68): CPS −44% (2050), −62% (2070); NZS −74% (2050), −95% (2070).
- Per-year intensity **derived** as `2.54 × (1 − reduction)`:
  - 2050 CPS 1.4224; 2070 CPS 0.9652
  - 2050 NZS 0.6604; 2070 NZS 0.1270

Caveats: prose also cites ~2.1 tCO2/t (2025, estimated) and BF-BOF route
average 2.36 tCO2/t (Elango et al. 2023). The 2.54 base is the sector
average used by the Vol.4 scenario analysis and is the one used here. The
derivation is documented so the benchmark is reproducible.

## 5. Final energy, steel sector — `[V4]` prose p.66

| Year | CPS (Mtoe) | NZS (Mtoe) |
|---|---|---|
| 2025 | 69.0 | 69.0 |
| 2070 | 251.0 | 155.0 |

Caveat: boundary includes captive power and all six routes (see comparison,
NOT_COMPARABLE).

## 6. Green hydrogen in steel — `[V4]` prose p.132 (Fig 3.35 discussion)

| Year | CPS (Mt H2) | NZS (Mt H2) |
|---|---|---|
| 2050 | 2.0 | 13.0 |
| 2070 | 13.3 | 28.2 |

Steel-specific H2 demand (industry totals: NZS 22/42 Mt, CPS 8.4/24 Mt —
not registered because they are industry-wide, not steel-specific).

## 7. Coal use, steel sector — `[V4]` prose p.67 (approximate)

| Year | CPS (Mtoe) | NZS (Mtoe) |
|---|---|---|
| 2025 | 55.0 | — |
| 2070 | ~160.0 | 26.0 |

Caveat: prose values are approximate ("~160"). NZS 2025 not published.

## 8. Electricity use, steel sector — `[V4]` prose p.67

| Year | CPS (Mtoe) | NZS (Mtoe) |
|---|---|---|
| 2025 | 9.0 | — |
| 2070 | ~41.0 | ~17.0 (captive clean) |

Caveat: boundary includes **captive** electricity generation, which the
model does not represent (NOT_COMPARABLE).

## 9. Route-specific SEC — `[V4]` p.15, Figure 2.8

| Route | SEC (GJ/t crude steel) |
|---|---|
| BF-BOF | 27.3 |
| Scrap-EAF | 1.4 |

Reproduced verbatim on the technology cards (MATCH/A).

## 10. Investment — `[V4]` Table E1 vs prose p.106 (CONTRADICTION)

| Key | Value (USD trillion) | Source |
|---|---|---|
| NZS total 2025–2070 | 6.1 | prose p.106 |
| NZS pre-2050 | 2.2 | prose p.106 |
| NZS post-2050 | 3.9 | prose p.106 |
| CPS by 2070 | **3.4** | prose p.106 |
| CPS Table E1 | **4.5** | Table E1 p.25 |

**Internal Vol.4 contradiction recorded:** CPS differs between prose (3.4 T)
and Table E1 (4.5 T). Boundary is industry-wide (steel is ~12% of industry
expansion CAPEX per prose, ambiguous base), so no steel-specific investment
is registered. All investment rows are NOT_COMPARABLE / E.

## 11. Fleet / historical context — `[V4]`

- India steel output FY2024-25: **152.18 Mt** (prose p.41).
- Scrap share 2024: **21%** (prose p.43).
- BF-BOF share 2021-22: **44%** (IEA 2020, prose p.43).
- Estimated 2025 intensity ~2.1 tCO2/t; BF-BOF route 2.36 tCO2/t.

Vol.4 publishes a production *mix*, not a route *capacity* table — hence
existing_fleet rows are NOT_COMPARABLE / E.

---

## 12. Register integrity

`Vol4Register` validates required sections on load (`demand`,
`technology_mix_2070`, `scrap_share`, `emission_intensity`,
`final_energy_mtoe`, `green_h2_steel_mt`, `route_sec_gj_t`), so a comparison
can never silently compare against an empty number. Tests:
`tests/test_v4_benchmark.py`.