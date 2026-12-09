# FINAL RESOURCE AUDIT

**Phase 25D — Final Backend Closure**
**Repository:** `D:\niti\steel-transition-model`
**Status:** COMPLETE — every resource price and intensity is classified with
provenance; machine-readable result in `FINAL_RESOURCE_INTENSITY_MATRIX.csv`
(42 rows).

---

## 1. Resource prices (official baseline, frozen IEA-2020 main cases)

All prices come from IEA Iron & Steel Technology Roadmap 2020, USD, base year
2020 (`PARAMETER_SOURCE_OF_TRUTH.md` §9). Prices are **global/regional**, not
India-specific — this is a documented scope caveat (see §5).

| Resource | Value | Unit | Range | Source page |
|---|---|---|---|---|
| Iron ore | 80.0 | USD/t | 60–100 | p.30 |
| Scrap | 250.0 | USD/t | 200–300 | p.30 |
| Natural gas | 6.0 | USD/MBtu | 2–10 | p.30, p.109 |
| Electricity | 45.0 | USD/MWh | 30–90 | p.30, p.109 |
| Hydrogen (India VRE case) | 1.9 | USD/kg | 1.7–2.1 | p.135–136 |
| Coking coal | 140.0 | USD/tce | 75–155 | p.30, p.109 |
| Non-coking (thermal) coal | 70.0 | USD/tce | 35–80 | p.30, p.109 |

Conversions are explicit in the config (`conversion_factor` /
`conversion_operation` / `conversion_formula`): gas USD/MBtu → USD/GJ (÷1.055);
hydrogen is stored USD/kg and converted to USD/t at load time (×1000); all
others are identity. The loader reads these from config, never hard-codes them
(`tests/test_internal_completeness.py::test_prices_read_from_config_not_hardcoded`).

## 2. Resource intensities by route (shared registry, live model inputs)

| Route | ore (t/t) | coal (t/t) | gas (GJ/t) | scrap (t/t) | electricity (MWh/t) | H2 (kg/t) |
|---|---|---|---|---|---|---|
| BF-BOF | 1.45 P | coking None P | — | 0.15 V4 | 0.05 V4 | — |
| Coal-DRI-EAF | 1.40 P | non-coking None P | — | 0.20 V4 | 0.65 D | — |
| Coal-DRI-IF | 1.40 P | non-coking None P | — | 0.15 V4 | 0.70 D | — |
| NG-DRI-EAF | 1.40 P | — | 10.7 V4 | 0.20 V4 | 0.55 D | — |
| H2-DRI-EAF | 1.40 P | — | — | 0.20 V4 | 0.60 D | 55.0 V4 |
| Scrap-EAF | — | — | — | None P | 0.40 D | — |

P = EXTERNAL_PENDING-under-allowance; V4 = NITI Vol.4 frozen; D = DERIVED
(route electricity derived from Vol.4 Fig 2.8 SEC; documented formulas).

The system-level electrolysis electricity is **55 MWh/t H2 (V4 p.65)** —
handled at system level only, never embedded in the H2-DRI-EAF route intensity
(enforced by `tests/test_unit_consistency.py`).

## 3. Emission factors

- Combustion + process emissions: per-route V4 values (12 records in the
  inventory; e.g. BF-BOF ~2.3, Coal-DRI combustion 1.40 + process 0.85 tCO2/t).
- Electricity grid factor: **0.727 tCO2/MWh (CEA, FY2023-24)** —
  FROZEN_EXTERNAL contextual parameter.
- Carbon price: **0 — NOT_IMPOSED** (Vol.4 provides no numeric carbon price;
  Mode B `explicit_non_rules.carbon_price` documents this).

## 4. Route-specific resource audit (Gaps 9, 10, 11)

**Coking coal (BF-BOF):** intensity 0.89 t/t is a CANDIDATE (Ministry of Coal
IMC Report 2021, Table 1, p.10–11: 161 Mt coking coal / 181 Mt BF steel by
FY2030). It is an **opt-in override** in the candidate config only; the shared
registry value stays null. The official baseline is untouched
(`test_candidate_config_has_coking_coal_override`).

**Non-coking coal (Coal-DRI):** EXTERNAL_PENDING for both Coal-DRI routes.
The blocker is the unresolved DRI metallic charge ratio — a per-t-DRI coal
requirement cannot be converted to per-t-steel without it. No BF coal value is
transferred to DRI, and vice versa (explicit rule).

**Natural gas (NG-DRI-EAF):** intensity 10.7 GJ/t (V4, FROZEN). Price 6
USD/MBtu is the IEA global main case — **not** an India delivered price
(PPAC/PNGRB/GAIL price series not yet integrated; documented gap, see §5).

**Iron ore:** 1.45 (BF-BOF) and 1.40 (DRI routes) enter under explicit
EXTERNAL_PENDING allowance; they are not promoted. Ore price 80 USD/t is the
IEA global main case.

**Scrap:** see FINAL_SCRAP_AUDIT.md (intensity EXTERNAL_PENDING in shared
registry; 1.05 FROZEN evidence record; price 250 USD/t IEA).

## 5. Electricity / gas price consistency (Gaps 8, 9) — Phase 25D cross-checks

- **Electricity:** the model uses ONE grid price (45 USD/MWh, IEA 2020) for all
  routes. Grid vs captive vs renewable electricity is NOT separated — the Mode
  B config's `explicit_non_rules.green_electricity_numeric` is recorded as
  EXTERNAL_PENDING. The hydrogen cost chain (renewable electricity →
  electrolyser → H2 → DRI → EAF) uses the same price plus the electrolyser
  OPEX; electricity is not double-counted (55 MWh/t H2 is the only H2
  electricity term, plus the route's own 0.60 MWh/t).
- **India electricity cross-check (Phase 25D, EXTERNAL_CROSSCHECK):** IEX
  open-access weighted average ~₹3.76/kWh (FY2023-24, CERC Short-Term Power
  Market Report) ≈ 45 USD/MWh at 83 INR/USD — consistent with the model
  price; industrial tariffs ₹7-10/kWh (~84-120 USD/MWh) place the model's
  45 USD/MWh at the LOW end of Indian industrial tariffs.
- **Gas:** the 6 USD/MBtu IEA global price is below the India delivered range:
  APM gas ~7.3 to LNG ~13 USD/mmBtu (PNGRB 2024, p.17, page-verified). This
  affects NG-DRI-EAF economics under CPS/NZS comparisons and is flagged
  NOT_COMPARABLE against India-specific studies until an India-delivered
  price is integrated; the gap is now quantified.
- **DRI coal intensity (Phase 25D derivation, SCENARIO range):** PNGRB 2024
  (p.17): 1 t DRI requires ~1100 kg coal (or 280 scm NG); CEEW 2026 survey:
  0.8-2.0 t-coal/t-DRI by cluster/coal type. Combined with the charge-share
  scenario range (IBM 0.40 / GSI 0.59 / NSP 0.80 DRI), the Coal-DRI-IF coal
  intensity derives to **0.44-0.88 t coal/t steel** (documented formula,
  SCENARIO only — model inputs stay EXTERNAL_PENDING because the charge ratio
  itself remains unresolved).

## 6. Conclusions

1. Every price has currency (USD), base year (2020), page, and conversion
   formula — enforced by the new inventory guardrail tests.
2. Pending intensities (coking coal, non-coking coal, scrap, ore under
   allowance) remain null in the shared registry — never silently zero.
3. The two material resource caveats are now **quantified** (Phase 25D):
   (a) India industrial electricity ₹7-10/kWh vs model 45 USD/MWh (model at
   low end); (b) India delivered gas APM 7.3 / LNG 13 USD/mmBtu vs model
   6 USD/MBtu (model below India range); (c) DRI coal intensity derivable as
   a 0.44-0.88 t/t SCENARIO range, but the charge-ratio contradiction keeps
   the model input EXTERNAL_PENDING (see COAL_DRI_CHARGE_FINAL_REPORT.md).

## 7. Phase 25E — final evidence pack additions

New cross-check rows in `FINAL_RESOURCE_INTENSITY_MATRIX.csv` and
`FINAL_MASTER_EVIDENCE_DATA.csv` (Phase 25E, all page-verified):

- **MoC FY2023-24 coal import benchmarks (DGCIS):** coking 58.81 Mt @
  ~₹22,615/t (~USD 272/t); non-coking 205.72 Mt @ ~₹8,614/t (~USD 104/t).
  IMPORT BENCHMARKS only — not delivered plant prices. Freeze prices
  (coking 140 / non-coking 70 USD/t, IEA 2020) unchanged.
- **IEA-FOH 2019 route intensities (Steel table):** BF-BOF electricity
  0.7 / coal 18.0 / gas 1.0 GJ/t; NG-DRI-EAF electricity 2.5 / coal 0.5 /
  gas 10.1 GJ/t; H2-DRI-EAF electricity 14.7/13.9/13.2 GJ/t + biomass
  1.9 GJ/t. EXTERNAL_CROSSCHECK (2019 USD; not model inputs).
- **IEA Roadmap 2020 annualised CAPEX ranges** (extract line 1338):
  BF-BOF 52–94, DRI-EAF 53–136, Scrap-EAF 34–58 USD/t — model freeze values
  (73/95/46) fall inside the ranges.

No resource price or intensity in the official baseline was changed; every
new item is explicitly labelled CROSSCHECK / IMPORT_BENCHMARK and guardrail-
tested for provenance completeness.
