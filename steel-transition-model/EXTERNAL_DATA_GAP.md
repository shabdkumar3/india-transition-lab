# External Data Gap Register

**Step**: 6 — External Data Acquisition, Normalization & Parameter Freeze
**Audit date**: 2026-08-13 (final Step 6 consistency audit)
**Status**: REMAINING GAPS — every parameter below stays null / EXTERNAL_PENDING /
PROVISIONAL and must NOT be elevated to Mode A or used as a frozen fact.

This register lists the data items that **remain unresolved after the Step 6
acquisition effort**. It is the counterpart to `EXTERNAL_DATA_REGISTER.md`
(which listed the pre-acquisition requirements) and is referenced by
`data/external/source_manifest.yaml`. Rows in
`PARAMETER_SOURCE_OF_TRUTH.md` with status `Pending` / `Provisional` /
`EXTERNAL_PENDING` trace to this register.

## Rules applied during the final audit

- **No silent route mapping.** IEA "DRI-EAF" CAPEX/OPEX is gas-based and is
  mapped ONLY to NG-DRI-EAF. Coal-DRI-EAF, Coal-DRI-IF and H2-DRI-EAF full-plant
  economics are NOT covered by any stored source and remain `EXTERNAL_PENDING`.
- **No capacity derived from production/PLF.** Technology-wise existing capacity
  stays pending; the 2018 IEA route-capacity split is context only.
- **ML is deferred.** Nothing in this register may be estimated by ML until
  primary external acquisition is exhausted (see FINAL_ML_CANDIDATES.md).
- **Provisional web-cited values** (no stored primary document) are Mode B only,
  `low_confidence_source: true`, and remain acquisition targets — not freezes.

---

## 1. Route economics without external coverage (CAPEX / OPEX / VOM)

| Parameter | Routes | Status | Current value | Source class still required |
|---|---|---|---|---|
| CAPEX (annualised, USD/t steel) | Coal-DRI-EAF, Coal-DRI-IF | EXTERNAL_PENDING | null | MoS/JPC, CEEW, Indian EAF/IF plant studies |
| CAPEX (annualised, USD/t steel) | H2-DRI-EAF full plant | EXTERNAL_PENDING | null (electrolyser component only FROZEN) | IEA net-zero analyses, Hybrit/steel-sector cost studies |
| OPEX fixed (excl. energy/labour) | Coal-DRI-EAF, Coal-DRI-IF | EXTERNAL_PENDING | null | MoS/JPC, CEEW, engineering refs |
| OPEX fixed (excl. energy/labour) | H2-DRI-EAF full plant | EXTERNAL_PENDING | null (electrolyser OPEX only FROZEN) | IEA, engineering refs |
| VOM (variable O&M) | All routes | EXTERNAL_PENDING | null | Engineering refs — IEA combined OPEX is NOT a pure FOM/VOM split |

## 2. Resource / fuel intensities (Step 5 gaps, still open)

| Parameter | Routes | Status | Current value (provisional) | Source class still required |
|---|---|---|---|---|
| Coking coal intensity | BF-BOF | PROVISIONAL | 0.45-0.70 t/t steel (web-cited coke rates) | MoS/JPC coke-rate data, plant surveys |
| Non-coking coal intensity | Coal-DRI-EAF, Coal-DRI-IF | PROVISIONAL | 1.4-1.6 t/t DRI (CEEW web-cited) | CEEW primary report, MoS/JPC |
| Gross scrap charge | Scrap-EAF | PROVISIONAL | 1.06-1.14 t/t steel (derived from yield 88-94%) | Indian EAF plant surveys, worldsteel |
| Ore intensity | DRI routes (NG/H2/coal) | PROVISIONAL | 1.4-1.6 t ore/t DRI (pellet, web-cited) | MIDREX/IEA primary, plant data |
| EAF metallic yield | Scrap-EAF / DRI-EAF | PROVISIONAL | 0.88-0.94 | Industry benchmarks, plant data |
| IF metallic yield | Coal-DRI-IF | PROVISIONAL | 0.85-0.92 | Industry benchmarks, plant data |

## 3. Capacity / vintage / asset data

| Parameter | Status | Current value | Source class still required |
|---|---|---|---|
| Technology-wise existing capacity (Mt by route) | EXTERNAL_PENDING | null | JPC capacity-by-route data (capacity, NOT production shares) |
| Asset vintages (commissioning dates) | EXTERNAL_PENDING | null | JPC, MoS, company reports |
| Asset remaining lifetime | EXTERNAL_PENDING | null (never derived from production/PLF) | requires vintages + technical lifetime |

## 4. Price / collection dynamics

| Parameter | Status | Current value | Source class still required |
|---|---|---|---|
| Fuel/resource price time series | PARTIAL | 2020 cross-section FROZEN (IEA p.30/p.109) | World Bank, JPC, exchange time series for Mode B trajectories |
| Scrap collection dynamics | PARTIAL | Policy context only (SSRP 2019 target 50% by 2047; MMRPL ELV 0.61 t/vehicle) | Empirical Indian scrap availability time series |
| H2 price trajectory (India) | PARTIAL | 2035 SDS 1.7-2.1 USD/kg FROZEN (IEA p.135-136) | Indian H2 cost trajectory studies for other years |

## 5. Source-file artifacts flagged during audit

- **MOS AR 2025-26 Table 3.2.2 column misalignment** in
  `data/external/extracted/mos_ar_2025_26.txt`: the *clean* extraction shows
  `200.333` on the 2023-24 line and `218.296` on the 2024-25 line. This is a
  PDF-table extraction artifact. The **raw** extraction
  (`mos_raw.txt` L588-592), the document narrative (L595-596: capacity grew
  "from 154.062 MT in 2021-22 to 200.333 MT in 2024-25"), the capacity
  utilisation arithmetic (152.180/200.333 = 76%) and JPC/PIB public figures all
  confirm **200.333 Mt = FY 2024-25**. The frozen value
  `INDIA_CAPACITY_2024_25 = 200.333` is therefore CORRECT; do not "fix" it from
  the misaligned clean extraction. 218.296 is Apr-Dec 2025-26 (till Dec) capacity.
- **IEA "DRI-EAF" route**: Fig 1.10 CAPEX/OPEX covers BF-BOF, gas-based DRI-EAF
  and scrap-based EAF only. India's coal-based DRI (rotary kiln) routes are not
  represented; do not map IEA DRI-EAF values onto Coal-DRI-EAF / Coal-DRI-IF.

## 6. How this register is closed out

A gap closes ONLY when a stored primary document (under `data/external/`) is
added, a manifest entry created, and the parameter moved to FROZEN in
`PARAMETER_SOURCE_OF_TRUTH.md` with full provenance. Until then the row remains
in this register. ML estimation is not a closing mechanism (see
FINAL_ML_CANDIDATES.md).
