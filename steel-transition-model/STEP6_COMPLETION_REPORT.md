# Step 6 Completion Report — External Data Acquisition, Normalization & Parameter Freeze

**Model**: India Steel Transition Model
**Report date**: 2026-08-13
**Step**: 6 — External Data Acquisition, Normalization & Parameter Freeze
**Status**: COMPLETE (subject to the explicit remaining gaps in Section E)
**Gate**: MILP and ML work remain DEFERRED (per STEP6_PREENTRY_CHECKLIST).

This report closes the final Step 6 consistency audit. Every frozen parameter
was re-verified against the stored primary source texts
(`data/external/extracted/*.txt`), and the machine-readable registry
(`data/external/parameters/external_parameters.yaml`) was reconciled with the
master registry (`PARAMETER_SOURCE_OF_TRUTH.md`).

---

## A. Parameters frozen (Step 6)

All monetary values are 2019 USD (IEA Roadmap 2020 cost basis, "World Steel
Prices 2020, 2019 Beams and Rebar Prices"). "Central" values are the IEA
main-case price/levelised values where stated, otherwise the range midpoint
(midpoint-derived centrals are flagged below).

| Group | Parameter(s) | Value | Unit | Status |
|---|---|---|---|---|
| CAPEX | BF-BOF, NG-DRI-EAF, Scrap-EAF annualised | 52-94 / 53-136 / 34-58 | USD/t crude steel | FROZEN |
| CAPEX | Electrolyser (H2-DRI) low/high/central | 285 / 1067 / 452 | USD/kWe | FROZEN |
| OPEX | BF-BOF, NG-DRI-EAF, Scrap-EAF (excl. energy/labour) | 48-87 / 48-125 / 31-54 | USD/t crude steel | FROZEN |
| OPEX | Electrolyser | 7 | USD/kWe | FROZEN |
| Lifetime | Investment cycle / typical technical | 25 / 40 | years | FROZEN |
| Age | Avg BF / DRI ironmaking capacity | 13 / 14 | years | FROZEN |
| India | Capacity / production FY2024-25 (JPC) | 200.333 / 152.180 | Mt | FROZEN |
| India | Route shares (BOF/EAF/IF) 2024-25 | 41.1 / 20.8 / 38.2 | % of production | FROZEN |
| India | Sponge iron coal / gas / total 2024-25 | 46.883 / 8.880 / 55.764 | Mt | FROZEN |
| India | Electric furnace share 2019 | 56 | % of production | FROZEN |
| Prices | NG / thermal coal / coking coal / electricity | 2-10 (6) / 35-80 (70) / 75-155 (140) / 30-90 (45) | USD/MBtu, /tce, /tce, /MWh | FROZEN |
| Prices | NG / thermal coal / coking coal / electricity | 2-10 (6) / 35-80 (70) / 75-155 (140) / 30-90 (45) | USD/MBtu, /tce, /tce, /MWh | FROZEN (centrals = IEA main case, source-stated) |
| Prices | Scrap / iron ore | 200-300 (250) / 60-100 (80) | USD/t | FROZEN (centrals = range midpoints, not source-stated) |
| H2 | India levelised H2 2035 SDS / H2-DRI LCOE India 2050 | 1.7-2.1 (1.9) / 500-860 (680) | USD/kg H2 / USD/t steel | FROZEN (centrals = range midpoints, not source-stated) |
| CCS | CO2 transport & storage | 20 | USD/t CO2 captured | FROZEN |

Explicitly NOT frozen (remain EXTERNAL_PENDING / PROVISIONAL): Coal-DRI-EAF,
Coal-DRI-IF and H2-DRI-EAF full-plant CAPEX/OPEX; VOM all routes; all Step 5
resource intensities (coking coal, coal-DRI coal, scrap charge, ore
intensity, yields); technology-wise capacity; asset vintages.

## B. Exact source of every parameter

Every frozen row carries source_id + page anchor, resolvable via
`data/external/source_manifest.yaml`. Verified against the stored extracted
texts during this audit:

- **IEA-ISTR-2020** (`iea_roadmap_2020.txt`; line numbers are extraction-run-specific aids — page/table anchors are the durable keys):
  - CAPEX/OPEX per route and energy price ranges — p.30 Fig 1.10 notes (L1368-1373).
  - Main-case energy prices (gas 6, thermal coal 70, coking 140, electricity 45) and CO2 T&S 20 — levelised-cost figure notes ~p.109 (L5243, L5325); the same ranges also appear at p.30 (L1373).
  - Electrolyser CAPEX/OPEX 452/7 and 8%/25-yr/90% CF — p.108 (L5251); low/high 285/1067 at 74%/64% LHV — p.109 (L5331).
  - Lifetimes 25-yr investment cycle / 40-yr typical — p.39-41 (L1643, L2093, L2133).
  - Avg age 13 BF / 14 DRI — p.41 (L2136-2137).
  - India electric furnace 56% (62 Mt) / BF-BOF 44% (49 Mt) 2019 — p.123 (L6036-6037); 2018 capacity split BOF 44%/IF 27%/EAF 29% (context only) — L5989-5991.
  - India H2 levelised 1.7-2.1 USD/kg — p.135-136 Box 3.2 (L6720); H2-DRI 500-860, CCUS 360-650 USD/t — L6626-6631.
  - Iron ore balance 203 Mt consumption 2018 — L5973.
- **MOS-AR-2025-26** (`mos_ar_2025_26.txt` + canonical raw `mos_raw.txt`):
  - Table 3.2.2 capacity/production/CU — p.16 (L764-777).
  - Table 3.2.3 route shares — p.17 (L801-820).
  - Table 3.2.4 sponge iron — p.17 (L822-848).
  - MMRPL ELV 42,424 vehicles → 26,072 t ferrous scrap — p.29 (L1342-1346).
- **Web-cited (no stored primary)**: CEEW-DRI-2024 coal/ore intensities,
  EAF/IF yield benchmarks, GEM-INDIA-BF-2024 fleet age — PROVISIONAL /
  context only, Mode B, `low_confidence_source: true`.

**Audit finding — Table 3.2.2 extraction artifact (RESOLVED)**: the *clean*
extraction `mos_ar_2025_26.txt` shows 200.333 under 2023-24 and 218.296 under
2024-25 due to PDF column misalignment. The *raw* extraction (`mos_raw.txt`
L588-592: 2024-25 = 200.333; Apr-Dec 2025-26* = 218.296), the document
narrative (L595-596: capacity grew "from 154.062 MT in 2021-22 to 200.333 MT
in 2024-25"), the CU arithmetic (152.180/200.333 = 76%), and JPC/PIB public
data all agree. **200.333 Mt = FY2024-25 is correct.** `mos_raw.txt` is
canonical for Table 3.2.2. Do not "fix" the frozen value from the misaligned
clean extraction.

## C. Normalization performed

- **Currency**: all monetary values USD, 2019 basis. Standardised during this
  audit: electrolyser, H2 price, H2-DRI LCOE and CO2 T&S rows previously
  carried `base_year: 2020`; all 19 monetary rows now `base_year: 2019`
  (IEA Roadmap 2020 cost basis).
- **Capacity basis**: CAPEX/OPEX per t **crude steel**; electrolyser per kWe
  (component). No mixing: H2-DRI full-plant cost basis (USD/t steel) is
  EXTERNAL_PENDING and must not be mixed with the FROZEN electrolyser USD/kWe
  component.
- **Greenfield vs retrofit**: IEA values are greenfield new-build annualised
  figures (8% discount, 25-yr lifetime, 90% CF). The 25-yr investment cycle
  (retrofit/relining timing) is a separate parameter; no mixing.
- **No double annualisation**: IEA CAPEX rows are ALREADY annualised. Mode B
  must use them as annualised cost coefficients and must NOT re-annualise
  (no second discounting/annuity).
- **OPEX rule**: IEA OPEX is a **combined fixed+variable O&M excl. energy and
  labour** — NOT a pure FOM/VOM split. If a VOM source is later acquired, it
  must be used in place of (not added on top of) the combined value.
- **Separated cost streams**: FOM/VOM, fuel, electricity, H2, ore, scrap all
  remain separate rows; OPEX excludes energy and labour, so no double counting
  with the FROZEN price rows.
- **Lifetimes separated**: economic investment cycle (25) vs technical
  lifetime (40) vs average asset age (13/14) vs existing-asset remaining
  lifetime (pending, requires vintages).
- **Capacity vs production**: India capacity (200.333) and production
  (152.180) kept separate; route shares are PRODUCTION shares, never capacity;
  technology-wise capacity is never derived from production/PLF (stays null).

## D. Uncertainty

- CAPEX/OPEX: MEDIUM — IEA global-modelling ranges capture regional variation;
  not India-specific plant costs.
- Prices: MEDIUM — 2020 cross-section; volatile (scrap/ore flagged).
- India JPC statistics: HIGH confidence, provisional (revised in later JPC
  releases).
- Lifetimes/ages: MEDIUM — global averages; India not separately tabulated.
- H2 India figures: MEDIUM — storage-cost dependent, scenario (SDS) specific.
- Web-cited provisional intensities: LOW — no stored primary; Mode B only.
- Base-year standardisation (2019 USD): MEDIUM — consistent with IEA stated
  cost basis; no re-basing to INR performed (out of scope for Step 6).

## E. Unresolved external gaps

See `EXTERNAL_DATA_GAP.md` (created during this audit). Headline items:

1. Coal-DRI-EAF / Coal-DRI-IF CAPEX + OPEX (no source covers rotary-kiln routes).
2. H2-DRI-EAF full-plant annualised CAPEX + OPEX (electrolyser component only).
3. Route VOM (IEA OPEX is combined, not a pure split).
4. BF-BOF coking coal intensity (0.45-0.70 provisional, web-cited).
5. Coal-DRI non-coking coal intensity (1.4-1.6 t/t DRI, CEEW web-cited).
6. Scrap-EAF gross scrap charge (1.06-1.14 derived from yield).
7. DRI ore intensity (pellet 1.4-1.6, web-cited).
8. EAF/IF metallic yields (0.88-0.94 / 0.85-0.92, industry benchmarks).
9. Technology-wise existing capacity (JPC capacity-by-route) and asset vintages.
10. Fuel/resource price time series beyond the 2020 cross-section.
11. Scrap collection dynamics (policy context only).

## F. ML candidates

See `FINAL_ML_CANDIDATES.md` (regenerated AFTER this audit). ML remains
deferred and is NOT a closing mechanism for external gaps. Candidates are the
genuine remaining gaps only: coking coal intensity, coal-DRI coal intensity,
gross scrap charge, DRI ore intensity, scrap collection dynamics,
learning-rate coefficients, deployment ceilings — each secondary to primary
acquisition and Mode B only.

## G. Mode A-safe parameters

Mode A (benchmark/constrained diagnostic) may use only [V4]/[DERIVED]/
[EXTERNAL] sourced rows: demand anchors + derived trajectory, energy SEC,
H2 intensity and electrolysis electricity, route resource intensities with
sourced values, emissions, India capacity/production/route shares/sponge iron,
lifetimes, ages, PLF. No PROVISIONAL or EXTERNAL_PENDING value enters Mode A.

## H. Mode B-only parameters

Mode B (annual optimization) may additionally use: all FROZEN CAPEX/OPEX/prices
(IEA), electrolyser CAPEX/OPEX, H2 India costs, CO2 T&S, provisional web-cited
intensities (LOW confidence), and policy/context rows. EXTERNAL_PENDING rows
(CAPEX/OPEX for Coal-DRI-EAF, Coal-DRI-IF, H2-DRI-EAF full-plant; VOM;
tech-wise capacity; vintages) remain null in BOTH modes until acquired.

## I. Files changed (this audit session)

| File | Change |
|---|---|
| `EXTERNAL_DATA_GAP.md` | CREATED — gap register referenced by source_manifest.yaml but previously missing |
| `FINAL_ML_CANDIDATES.md` | REGENERATED post-audit — genuine remaining gaps only; ML deferred |
| `PARAMETER_SOURCE_OF_TRUTH.md` | Added EXTERNAL_PENDING CAPEX/OPEX rows for Coal-DRI-EAF, Coal-DRI-IF, H2-DRI-EAF full-plant; documented IEA 2018 capacity split as context-only; added hard-stop row for silent route mapping |
| `data/external/parameters/external_parameters.yaml` | Header: EXTERNAL_PENDING provenance enumerated; 2019-USD basis documented; added 7 EXTERNAL_PENDING mirror rows (CAPEX/OPEX for the 3 uncovered routes + VOM); standardised all 19 base_year rows to 2019 |
| `data/external/source_manifest.yaml` | (read-only; consistent — its reference to EXTERNAL_DATA_GAP.md now resolves to an existing file) |
| `EXTERNAL_DATA_REGISTER.md` | Added STATUS NOTE marking the pre-acquisition register as historical; resolved/provisional items now point to the frozen registry and EXTERNAL_DATA_GAP.md |
| `STEP6_COMPLETION_REPORT.md` | CREATED — this report |

## J. Test results

```
python -m pytest tests/ -v        -> 85 passed (1.02-1.09s)
python -c "import steel_model"    -> OK
yaml.safe_load(external_parameters.yaml) -> OK (46 parameters, no duplicate ids)
yaml.safe_load(source_manifest.yaml)     -> OK (4 sources)
md table integrity check          -> 16-column tables consistent (95 rows, 17 pipes)
md <-> yaml mirror cross-check    -> 7 EXTERNAL_PENDING rows (CAPEX/OPEX for the 3
                                     uncovered routes + VOM) present in BOTH registry
                                     and yaml. Scope: the machine-readable mirror covers
                                     all Step-6-frozen rows and the new Section-6
                                     EXTERNAL_PENDING rows; remaining md-only pending
                                     rows (working ore-intensity estimates in registry
                                     Section 4, tech-wise capacity, vintages) are
                                     documented as gaps in EXTERNAL_DATA_GAP.md.
```

---

## Hard-stop compliance (carried from registry)

- Key CAPEX values fabricated? NO — all carry IEA source + page, verified.
- Source provenance missing? NO — every row carries provenance + source + page.
- Technology capacity inferred from production? NO — kept separate; tech-wise capacity pending.
- Source conflicts hidden? NO — extraction artifact resolved and documented (Section B / EXTERNAL_DATA_GAP.md §5).
- Units inconsistent? NO — unit discipline per UNIT_CONSISTENCY_AUDIT.md.
- Mode A contaminated by proposal values? NO.
- Silent external route mapping? NO — IEA "DRI-EAF" mapped only to NG-DRI-EAF; uncovered routes explicitly EXTERNAL_PENDING.
- ML candidates separated from external gaps? YES — FINAL_ML_CANDIDATES.md regenerated post-audit.

**Step 6 is complete. MILP and ML remain deferred.**
