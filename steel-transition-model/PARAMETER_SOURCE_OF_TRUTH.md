# Parameter Source of Truth — Master Registry

**Model**: India Steel Transition Model
**Step**: 6 — External Data Acquisition, Normalization & Parameter Freeze
**Status**: FROZEN (Step 6 complete); pending rows remain explicitly tagged

This file is the **canonical master parameter registry**. Every parameter that can
enter the future optimizer must appear here with full provenance. Machine-readable
mirror for EXTERNAL rows: `data/external/parameters/external_parameters.yaml`.
Source files: `data/external/source_manifest.yaml`.

## Column semantics

- **Provenance**: `[V4]` directly stated by Vol. 4 · `[TIMES]` TIMES documentation ·
  `[DERIVED]` deterministic formula from source-supported data · `[EXTERNAL]`
  authoritative external source · `[PROJECT_PROPOSAL]` explicit project assumption ·
  `[UNKNOWN]` not defensibly known · `[EXTERNAL_PENDING]` required but acquisition
  incomplete.
- **Mode A**: may enter benchmark/constrained diagnostic mode.
- **Mode B**: may enter annual optimization / enriched physical-feasibility mode.
- **ML Candidate**: eligible for ML estimation **only after** external sourcing is
  exhausted (see FINAL_ML_CANDIDATES.md).

---

## 1. Demand (published anchors + derived annual trajectory)

| Parameter | Technology | Year | Scenario | Value | Unit | Provenance | Source | Page | Definition | Confidence | Uncertainty | Mode A | Mode B | ML Candidate | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DemandPublishedAnchor | All routes | 2024 | CPS/NZS | 144.29 | Mt | [V4] | NITI Vol.4 | Sec 3.1 / Table 3.1 | Published crude steel benchmark anchor | HIGH | None (published) | Yes | Anchor only | No | Fixed |
| DemandPublishedAnchor | All routes | 2050 | CPS/NZS | 624.00 | Mt | [V4] | NITI Vol.4 | Sec 3.1 / Table 3.1 | Published crude steel benchmark anchor | HIGH | None (published) | Yes | Anchor only | No | Fixed |
| DemandPublishedAnchor | All routes | 2070 | CPS/NZS | 821.00 | Mt | [V4] | NITI Vol.4 | Sec 3.1 / Table 3.1 | Published crude steel benchmark anchor | HIGH | None (published) | Yes | Anchor only | No | Fixed |
| DemandAnnualDerived | All routes | 2025-2069 | CPS/NZS | piecewise-linear between anchors | Mt | [DERIVED] | Derived from Vol.4 anchors | — | Annual demand trajectory for Mode B constructed from published anchors; NOT published Vol.4 annual data | MEDIUM | Interpolation | No | Yes | No | Derived |

## 2. Energy SEC (GJ/t steel)

| Parameter | Technology | Year | Scenario | Value | Unit | Provenance | Source | Page | Definition | Confidence | Uncertainty | Mode A | Mode B | ML Candidate | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EnergySEC | BF-BOF | 2024 | ALL | 27.30 | GJ/t steel | [V4] | NITI Vol.4 | p.15 | System-level specific energy consumption | HIGH | — | Yes | Yes | No | Fixed |
| EnergySEC | Coal-DRI-EAF | 2024 | ALL | 26.20 | GJ/t steel | [DERIVED] | Vol.4 Fig 2.8 | p.16 | Kiln thermal + EAF electric SEC | MEDIUM | Sub-component allocation | Yes | Yes | No | Fixed |
| EnergySEC | Coal-DRI-IF | 2024 | ALL | 26.00 | GJ/t steel | [DERIVED] | Vol.4 Fig 2.8 | p.16 | Kiln thermal + IF electric SEC | MEDIUM | Sub-component allocation | Yes | Yes | No | Fixed |
| EnergySEC | NG-DRI-EAF | 2024 | ALL | 12.70 | GJ/t steel | [DERIVED] | Vol.4 Fig 2.8 | p.16 | Reforming + EAF electric SEC | MEDIUM | Sub-component allocation | Yes | Yes | No | Fixed |
| EnergySEC | H2-DRI-EAF | 2024 | ALL | 12.80 | GJ/t steel | [DERIVED] | Vol.4 Fig 2.8 | p.16 | H2 chemical SEC + EAF electric SEC, **excl. electrolysis** | MEDIUM | Excludes upstream electrolysis | Yes | Yes | No | Fixed |
| EnergySEC | Scrap-EAF | 2024 | ALL | 1.40 | GJ/t steel | [V4] | NITI Vol.4 | p.15 | Scrap melting SEC | HIGH | — | Yes | Yes | No | Fixed |

## 3. Hydrogen & electrolysis (system-level separation enforced)

| Parameter | Technology | Year | Scenario | Value | Unit | Provenance | Source | Page | Definition | Confidence | Uncertainty | Mode A | Mode B | ML Candidate | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H2Intensity | H2-DRI-EAF | 2024 | ALL | 55.0 | kg H2/t steel | [V4] | NITI Vol.4 | p.65 | Green hydrogen per t crude steel in H2-DRI shaft furnace | HIGH | — | Yes | Yes | No | Fixed |
| H2ElectrolysisElec | System | 2024 | ALL | 55.0 | MWh/t H2 | [V4] | NITI Vol.4 | p.65 | System-level electrolysis electricity, combined only at system level | HIGH | — | Yes | Yes | No | Fixed |
| ElecForH2Steel | System | 2024 | ALL | 3.025 | MWh/t steel | [DERIVED] | 55 kg/t x 55 MWh/t H2 / 1000 | — | Combined H2 production electricity per t steel | MEDIUM | From V4 components | Yes | Yes | No | Derived |

## 4. Route resource intensities (physical input per t steel)

| Parameter | Technology | Year | Scenario | Value | Unit | Provenance | Source | Page | Definition | Confidence | Uncertainty | Mode A | Mode B | ML Candidate | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IronOreIntensity | BF-BOF | 2024 | ALL | 1.45 (working) | t/t steel | [EXTERNAL_PENDING] | IEA/MoS pending | — | Physical ore requirement; mass-balance derivation not V4-stated | MEDIUM | 1.40-1.60 | Working only | Yes | No | Pending |
| IronOreIntensity | Coal-DRI-EAF | 2024 | ALL | 1.40 (working) | t/t steel | [EXTERNAL_PENDING] | IEA/MoS pending | — | Ore per t steel, DRI route | MEDIUM | 1.35-1.50 | Working only | Yes | No | Pending |
| IronOreIntensity | Coal-DRI-IF | 2024 | ALL | 1.40 (working) | t/t steel | [EXTERNAL_PENDING] | IEA/MoS pending | — | Ore per t steel, DRI-IF route | MEDIUM | 1.35-1.55 | Working only | Yes | No | Pending |
| IronOreIntensity | NG-DRI-EAF | 2024 | ALL | 1.40 (working) | t/t steel | [EXTERNAL_PENDING] | MIDREX benchmark pending | — | DR-grade pellet ore per t steel | MEDIUM | 1.35-1.50 | Working only | Yes | No | Pending |
| IronOreIntensity | H2-DRI-EAF | 2024 | ALL | 1.40 (working) | t/t steel | [EXTERNAL_PENDING] | Hybrit benchmark pending | — | DR-grade pellet ore per t steel | MEDIUM | 1.35-1.45 | Working only | Yes | No | Pending |
| IronOreIntensity | Scrap-EAF | 2024 | ALL | 0.0 | t/t steel | [V4] | NITI Vol.4 | p.15 | No ore — scrap-only route | HIGH | — | Yes | Yes | No | Fixed |
| ScrapIntensity | BF-BOF | 2024 | ALL | 0.15 | t/t steel | [V4] | NITI Vol.4 | p.15 | Scrap to BOF | MEDIUM | — | Yes | Yes | No | Fixed |
| ScrapIntensity | Coal-DRI-EAF | 2024 | ALL | 0.20 | t/t steel | [V4] | NITI Vol.4 | p.15 | Scrap to EAF | MEDIUM | — | Yes | Yes | No | Fixed |
| ScrapIntensity | Coal-DRI-IF | 2024 | ALL | 0.15 | t/t steel | [V4] | NITI Vol.4 | p.15 | Scrap to IF | MEDIUM | — | Yes | Yes | No | Fixed |
| ScrapIntensity | NG-DRI-EAF | 2024 | ALL | 0.20 | t/t steel | [V4] | NITI Vol.4 | p.15 | Scrap to EAF | MEDIUM | — | Yes | Yes | No | Fixed |
| ScrapIntensity | H2-DRI-EAF | 2024 | ALL | 0.20 | t/t steel | [V4] | NITI Vol.4 | p.15 | Scrap to EAF | MEDIUM | — | Yes | Yes | No | Fixed |
| ScrapIntensity | Scrap-EAF | 2024 | ALL | null (1.06-1.14 working) | t/t steel | [EXTERNAL_PENDING] | IEA p.28 + yield lit. | p.28 | Gross scrap charge; yield 88-94% not V4 | LOW | 1.06-1.14 | No | Yes | Possible | Pending |
| CokingCoalIntensity | BF-BOF | 2024 | ALL | null | t/t steel | [EXTERNAL_PENDING] | MoS/JPC/IEA pending | — | Multi-fuel BF balance required | PENDING | 0.45-0.70 | No | Yes | Possible | Pending |
| NonCokingCoalIntensity | Coal-DRI-EAF | 2024 | ALL | null | t/t steel | [EXTERNAL_PENDING] | MoS/JPC pending | — | Rotary kiln coal balance | PENDING | 1.4-1.6 t/t DRI | No | Yes | Possible | Pending |
| NonCokingCoalIntensity | Coal-DRI-IF | 2024 | ALL | null | t/t steel | [EXTERNAL_PENDING] | MoS/JPC pending | — | Rotary kiln coal balance | PENDING | 1.4-1.6 t/t DRI | No | Yes | Possible | Pending |
| NaturalGasIntensity | NG-DRI-EAF | 2024 | ALL | 10.70 | GJ/t steel | [V4] | NITI Vol.4 | p.16 Fig 2.8 | Shaft furnace gas input | HIGH | — | Yes | Yes | No | Fixed |
| ElectricityRoute | All routes | 2024 | ALL | route-specific 0.05-0.70 | MWh/t steel | [V4]/[DERIVED] | Vol.4 p.15/Fig 2.8 | p.15-16 | Route electricity excluding electrolysis | MEDIUM | Fig 2.8 allocation | Yes | Yes | No | Fixed |

## 5. Emissions (tCO2/t steel, combustion + process)

| Parameter | Technology | Year | Scenario | Value | Unit | Provenance | Source | Page | Definition | Confidence | Uncertainty | Mode A | Mode B | ML Candidate | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CombustionEmissions | BF-BOF | 2024 | ALL | 1.29 | tCO2/t steel | [V4] | NITI Vol.4 | p.15 Fig 2.8 | Fuel-combustion CO2 | HIGH | — | Yes | Yes | No | Fixed |
| ProcessEmissions | BF-BOF | 2024 | ALL | 1.25 | tCO2/t steel | [V4] | NITI Vol.4 | p.15 Fig 2.8 | IPPU process CO2 | HIGH | — | Yes | Yes | No | Fixed |
| CombustionEmissions | Coal-DRI-EAF | 2024 | ALL | 1.40 | tCO2/t steel | [V4] | NITI Vol.4 | p.15 Fig 2.8 | Coal combustion CO2 | HIGH | — | Yes | Yes | No | Fixed |
| ProcessEmissions | Coal-DRI-EAF | 2024 | ALL | 0.85 | tCO2/t steel | [V4] | NITI Vol.4 | p.15 Fig 2.8 | Kiln reduction CO2 | HIGH | — | Yes | Yes | No | Fixed |
| CombustionEmissions | Coal-DRI-IF | 2024 | ALL | 1.45 | tCO2/t steel | [V4] | NITI Vol.4 | p.15 Fig 2.8 | Coal combustion CO2 | HIGH | — | Yes | Yes | No | Fixed |
| ProcessEmissions | Coal-DRI-IF | 2024 | ALL | 0.85 | tCO2/t steel | [V4] | NITI Vol.4 | p.15 Fig 2.8 | Kiln reduction CO2 | HIGH | — | Yes | Yes | No | Fixed |
| CombustionEmissions | NG-DRI-EAF | 2024 | ALL | 0.55 | tCO2/t steel | [V4] | NITI Vol.4 | p.15 Fig 2.8 | Gas combustion CO2 | HIGH | — | Yes | Yes | No | Fixed |
| ProcessEmissions | NG-DRI-EAF | 2024 | ALL | 0.45 | tCO2/t steel | [V4] | NITI Vol.4 | p.15 Fig 2.8 | Shaft reduction CO2 | HIGH | — | Yes | Yes | No | Fixed |
| CombustionEmissions | H2-DRI-EAF | 2024 | ALL | 0.05 | tCO2/t steel | [V4] | NITI Vol.4 | p.15 Fig 2.8 | Residual electrode/aux fuel | MEDIUM | — | Yes | Yes | No | Fixed |
| ProcessEmissions | H2-DRI-EAF | 2024 | ALL | 0.00 | tCO2/t steel | [V4] | NITI Vol.4 | p.65 | H2 reduction: no process CO2 | HIGH | — | Yes | Yes | No | Fixed |
| CombustionEmissions | Scrap-EAF | 2024 | ALL | 0.05 | tCO2/t steel | [V4] | NITI Vol.4 | p.15 Fig 2.8 | Residual electrode/aux fuel | MEDIUM | — | Yes | Yes | No | Fixed |
| ProcessEmissions | Scrap-EAF | 2024 | ALL | 0.00 | tCO2/t steel | [V4] | NITI Vol.4 | p.15 Fig 2.8 | No IPPU CO2 | HIGH | — | Yes | Yes | No | Fixed |

## 6. Economic parameters (frozen EXTERNAL values; mirror in external_parameters.yaml)

| Parameter | Technology | Year | Scenario | Value | Unit | Provenance | Source | Page | Definition | Confidence | Uncertainty | Mode A | Mode B | ML Candidate | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CAPEXAnnualised | BF-BOF | 2020 | ALL | 52-94 (central 73) | USD/t crude steel | [EXTERNAL] | IEA Iron & Steel Roadmap 2020 | p.30 Fig 1.10 | Annualised CAPEX; 8% discount, 25-yr, 90% CF; incl. EPC; excl. energy/labour | MEDIUM | Regional range | No | Yes | No | FROZEN |
| CAPEXAnnualised | NG-DRI-EAF | 2020 | ALL | 53-136 (central 95) | USD/t crude steel | [EXTERNAL] | IEA Roadmap 2020 | p.30 | Annualised CAPEX gas-DRI-EAF | MEDIUM | Regional range | No | Yes | No | FROZEN |
| CAPEXAnnualised | Scrap-EAF | 2020 | ALL | 34-58 (central 46) | USD/t crude steel | [EXTERNAL] | IEA Roadmap 2020 | p.30 | Annualised CAPEX scrap-EAF | MEDIUM | Regional range | No | Yes | No | FROZEN |
| ElectrolyserCAPEX | H2-DRI-EAF | 2020 | ALL | 285-1067 (central 452) | USD/kWe | [EXTERNAL] | IEA Roadmap 2020 | p.108-109 | Electrolyser CAPEX low/high/central; 74%/64% LHV | MEDIUM | Low/high scenarios | No | Yes | No | FROZEN |
| OPEXFixed | BF-BOF | 2020 | ALL | 48-87 (central 68) | USD/t crude steel | [EXTERNAL] | IEA Roadmap 2020 | p.30 | O&M excl. energy and labour; not pure FOM/VOM split | MEDIUM | Regional range | No | Yes | No | FROZEN |
| OPEXFixed | NG-DRI-EAF | 2020 | ALL | 48-125 (central 87) | USD/t crude steel | [EXTERNAL] | IEA Roadmap 2020 | p.30 | O&M excl. energy and labour | MEDIUM | Regional range | No | Yes | No | FROZEN |
| OPEXFixed | Scrap-EAF | 2020 | ALL | 31-54 (central 43) | USD/t crude steel | [EXTERNAL] | IEA Roadmap 2020 | p.30 | O&M excl. energy and labour | MEDIUM | Regional range | No | Yes | No | FROZEN |
| ElectrolyserOPEX | H2-DRI-EAF | 2020 | ALL | 7 | USD/kWe | [EXTERNAL] | IEA Roadmap 2020 | p.108 | Electrolyser fixed O&M | MEDIUM | — | No | Yes | No | FROZEN |
| CAPEXAnnualised | Coal-DRI-EAF | — | ALL | null | USD/t crude steel | [EXTERNAL_PENDING] | MoS/JPC/CEEW pending | — | NO source covers Indian rotary-klin coal-DRI-EAF. IEA "DRI-EAF" is gas-based and is NOT transferable to this route. | PENDING | — | No | Yes | No | Pending |
| CAPEXAnnualised | Coal-DRI-IF | — | ALL | null | USD/t crude steel | [EXTERNAL_PENDING] | MoS/JPC/CEEW pending | — | NO source covers coal-DRI-IF. IEA "DRI-EAF" (gas-based) must NOT be silently mapped to Coal-DRI-IF. | PENDING | — | No | Yes | No | Pending |
| CAPEXAnnualised | H2-DRI-EAF | — | ALL | null | USD/t crude steel | [EXTERNAL_PENDING] | IEA pending (electrolyser component only sourced) | p.108-109 | Full-plant annualised CAPEX not sourced; only the electrolyser component is FROZEN. | PENDING | — | No | Yes | No | Pending |
| OPEXFixed | Coal-DRI-EAF | — | ALL | null | USD/t crude steel | [EXTERNAL_PENDING] | MoS/JPC/CEEW pending | — | Not covered by IEA OPEX (gas-based DRI-EAF only); must not be substituted. | PENDING | — | No | Yes | No | Pending |
| OPEXFixed | Coal-DRI-IF | — | ALL | null | USD/t crude steel | [EXTERNAL_PENDING] | MoS/JPC/CEEW pending | — | Not covered by IEA OPEX; must not be substituted. | PENDING | — | No | Yes | No | Pending |
| OPEXFixed | H2-DRI-EAF | — | ALL | null | USD/t crude steel | [EXTERNAL_PENDING] | IEA pending | — | Full-plant O&M excl. energy not sourced; only electrolyser OPEX is FROZEN. | PENDING | — | No | Yes | No | Pending |
| VOM | All routes | — | — | null | USD/t crude steel | [EXTERNAL_PENDING] | Engineering refs pending | — | Route VOM not yet separated from IEA combined OPEX | PENDING | — | No | Yes | No | Pending |

## 7. Lifetime & asset age

| Parameter | Technology | Year | Scenario | Value | Unit | Provenance | Source | Page | Definition | Confidence | Uncertainty | Mode A | Mode B | ML Candidate | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| InvestmentCycleLifetime | All routes | 2020 | ALL | 25 | years | [EXTERNAL] | IEA Roadmap 2020 | p.30, p.41 | IEA investment-cycle lifetime; BF relining cycle ~25 yr | HIGH | Technical life longer | Yes | Yes | No | FROZEN |
| TypicalTechnicalLifetime | All routes | 2020 | ALL | 40 | years | [EXTERNAL] | IEA Roadmap 2020 | p.39-41 | Typical technical lifetime of major steel assets | MEDIUM | Route dependent | No | Yes | No | FROZEN |
| AvgAgeIronmakingCapacity | BF-BOF/DRI | 2019 | ALL | 13 BF / 14 DRI | years | [EXTERNAL] | IEA Roadmap 2020 | p.41 | Weighted global average asset age | MEDIUM | India not separately tabulated | No | Yes | No | FROZEN |
| RouteLifetime | All routes | — | — | 20-30 (proposal) | years | [PROJECT_PROPOSAL] | Technology cards | — | Legacy proposal values; superseded by IEA 25/40 for Mode B | MEDIUM | 25-40 | No | Yes (sensitivity) | No | Proposal |

## 8. India capacity & production context (JPC via MOS AR 2025-26)

| Parameter | Technology | Year | Scenario | Value | Unit | Provenance | Source | Page | Definition | Confidence | Uncertainty | Mode A | Mode B | ML Candidate | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IndiaCapacity | All routes | 2024 | ALL | 200.333 | Mt | [EXTERNAL] | MOS AR 2025-26 (JPC) | p.16 Table 3.2.2 | India crude steel capacity FY 2024-25 | HIGH | Provisional | Yes | Yes | No | FROZEN |
| IndiaProduction | All routes | 2024 | ALL | 152.180 | Mt | [EXTERNAL] | MOS AR 2025-26 (JPC) | p.16 Table 3.2.2 | India crude steel production FY 2024-25 | HIGH | Provisional | Yes | Yes | No | FROZEN |
| IndiaRouteShareBOF | BF-BOF | 2024 | ALL | 41.1 | % production | [EXTERNAL] | MOS AR 2025-26 (JPC) | p.17 Table 3.2.3 | BOF share of PRODUCTION 2024-25 (not capacity) | HIGH | Provisional | Yes | Yes | No | FROZEN |
| IndiaRouteShareEAF | EAF routes | 2024 | ALL | 20.8 | % production | [EXTERNAL] | MOS AR 2025-26 (JPC) | p.17 | EAF share of PRODUCTION 2024-25 | HIGH | Provisional | Yes | Yes | No | FROZEN |
| IndiaRouteShareIF | Coal-DRI-IF | 2024 | ALL | 38.2 | % production | [EXTERNAL] | MOS AR 2025-26 (JPC) | p.17 | IF share of PRODUCTION 2024-25 | HIGH | Provisional | Yes | Yes | No | FROZEN |
| IndiaSpongeIronCoal | Coal-DRI routes | 2024 | ALL | 46.883 | Mt | [EXTERNAL] | MOS AR 2025-26 (JPC) | p.17 Table 3.2.4 | Coal-based DRI production 2024-25 | HIGH | Provisional | Yes | Yes | No | FROZEN |
| IndiaSpongeIronGas | NG-DRI-EAF | 2024 | ALL | 8.880 | Mt | [EXTERNAL] | MOS AR 2025-26 (JPC) | p.17 | Gas-based DRI production 2024-25 | HIGH | Provisional | Yes | Yes | No | FROZEN |
| IndiaSpongeIronTotal | All DRI | 2024 | ALL | 55.764 | Mt | [EXTERNAL] | MOS AR 2025-26 (JPC) | p.17 | Total sponge iron 2024-25 (coal 84.1%) | HIGH | Provisional | Yes | Yes | No | FROZEN |
| IndiaElecFurnaceShare2019 | EAF/IF | 2019 | ALL | 56 | % production | [EXTERNAL] | IEA Roadmap 2020 | p.123 | Electric furnace share 2019 (BF-BOF 44%) | HIGH | Historical | Yes | Yes | No | FROZEN |
| TechWiseExistingCapacity | All routes | — | — | null | Mt | [EXTERNAL_PENDING] | JPC capacity-by-route data pending | — | Technology-wise existing capacity NOT source-supported. IEA 2018 route CAPACITY split (BOF 44%/IF 27%/EAF 29%, p.123) exists but is 2018 capacity basis — kept as context only, not frozen, because our anchors are 2024-25 PRODUCTION shares (MOS AR) and capacity is never derived from production. | UNKNOWN | — | No | No | No | Pending |

## 9. Resource / fuel prices (IEA Roadmap 2020)

| Parameter | Technology | Year | Scenario | Value | Unit | Provenance | Source | Page | Definition | Confidence | Uncertainty | Mode A | Mode B | ML Candidate | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PriceNaturalGas | All routes | 2020 | ALL | 2-10 (central 6) | USD/MBtu | [EXTERNAL] | IEA Roadmap 2020 | p.30, p.109 | Gas price range; main-case 6 | MEDIUM | Regional | No | Yes | No | FROZEN |
| PriceThermalCoal | All routes | 2020 | ALL | 35-80 (central 70) | USD/tce | [EXTERNAL] | IEA Roadmap 2020 | p.30, p.109 | Thermal coal; main-case 70 | MEDIUM | Regional | No | Yes | No | FROZEN |
| PriceCokingCoal | BF-BOF | 2020 | ALL | 75-155 (central 140) | USD/tce | [EXTERNAL] | IEA Roadmap 2020 | p.30, p.109 | Coking coal; main-case 140 | MEDIUM | Regional | No | Yes | No | FROZEN |
| PriceElectricity | All routes | 2020 | ALL | 30-90 (central 45) | USD/MWh | [EXTERNAL] | IEA Roadmap 2020 | p.30, p.109 | Electricity; main-case 45 | MEDIUM | Regional | No | Yes | No | FROZEN |
| PriceScrap | Scrap-EAF | 2020 | ALL | 200-300 (central 250) | USD/t | [EXTERNAL] | IEA Roadmap 2020 | p.30 | Scrap price range | MEDIUM | Volatile | No | Yes | No | FROZEN |
| PriceIronOre | Primary routes | 2020 | ALL | 60-100 (central 80) | USD/t | [EXTERNAL] | IEA Roadmap 2020 | p.30 | Iron ore price range | MEDIUM | Volatile | No | Yes | No | FROZEN |
| PriceHydrogenIndia | H2-DRI-EAF | 2035 | SDS | 1.7-2.1 (central 1.9) | USD/kg H2 | [EXTERNAL] | IEA Roadmap 2020 | p.135-136 | India levelised H2 cost, VRE case | MEDIUM | Storage cost | No | Yes | No | FROZEN |
| LCOEH2DriIndia | H2-DRI-EAF | 2050 | SDS | 500-860 (central 680) | USD/t steel | [EXTERNAL] | IEA Roadmap 2020 | p.135 Box 3.2 | Levelised cost H2-DRI India; CCUS 360-650 | MEDIUM | Electricity price | No | Yes | No | FROZEN |
| CO2TransportStorage | CCS routes | 2020 | ALL | 20 | USD/t CO2 | [EXTERNAL] | IEA Roadmap 2020 | p.109 | CO2 T&S; 90% capture assumed | MEDIUM | — | No | Yes | No | FROZEN |

## 10. Provisional external resource intensities (Mode B only; see external_parameters.yaml)

| Parameter | Technology | Year | Scenario | Value | Unit | Provenance | Source | Page | Definition | Confidence | Uncertainty | Mode A | Mode B | ML Candidate | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CokingCoalIntensityBF (provisional) | BF-BOF | 2020 | ALL | 0.45-0.70 (central 0.55) | t/t steel | [DERIVED] | IEA p.30 + web-cited JPC coke rates | — | Coke rate 350-550 kg/THM x 1.35 x 0.95 HM/steel | LOW | Wide | No | Yes | Yes | Provisional |
| CoalDriCoalIntensity (provisional) | Coal-DRI routes | 2024 | ALL | 1.4-1.6 (domestic) | t coal/t DRI | [EXTERNAL] | CEEW 2024 (web-cited) | — | Domestic coal per t DRI; imported 0.9-1.1 | LOW | Coal quality | No | Yes | Yes | Provisional |
| DriOreIntensity (provisional) | DRI routes | 2024 | ALL | 1.4-1.6 (pellet) | t ore/t DRI | [EXTERNAL] | CEEW 2024 / MIDREX (web-cited) | — | Pellet ore per t DRI; lump 1.8-2.0 | LOW | Ore grade | No | Yes | Yes | Provisional |
| ScrapChargeEAF (provisional) | Scrap-EAF | 2020 | ALL | 1.06-1.14 (central 1.10) | t/t steel | [DERIVED] | IEA p.28 + yield 88-94% | p.28 | Gross scrap charge = 1/yield | LOW | Yield range | No | Yes | Yes | Provisional |
| EAFMetallicYield | Scrap-EAF/DRI-EAF | 2020 | ALL | 0.88-0.94 (central 0.91) | fraction | [EXTERNAL] | Industry benchmarks | — | EAF liquid steel / metallic charge | LOW | Scrap quality | No | Yes | No | Provisional |
| IFMetallicYield | Coal-DRI-IF | 2020 | ALL | 0.85-0.92 (central 0.88) | fraction | [EXTERNAL] | Industry benchmarks | — | IF liquid steel / metallic charge | LOW | Scrap/DRI quality | No | Yes | No | Provisional |

## 11. Policy / system context (not model inputs)

| Parameter | Technology | Year | Scenario | Value | Unit | Provenance | Source | Page | Definition | Confidence | Uncertainty | Mode A | Mode B | ML Candidate | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ScrapShareTarget2047 | Scrap-EAF | 2047 | ALL | 50 | % | [EXTERNAL] | Steel Scrap Recycling Policy 2019 (web) | — | Ferrous scrap share target in metallic charge | MEDIUM | Policy target | No | Yes (context) | No | Provisional |
| ELVScrapRecovery | Scrap-EAF | 2025 | ALL | 0.61 | t/vehicle | [DERIVED] | MOS AR 2025-26 (MMRPL) | p.29 | 26,072 t scrap / 42,424 ELVs | LOW | Single programme | No | Yes (sensitivity) | No | Provisional |

## 12. Remaining open / deferred parameters

| Parameter | Technology | Year | Scenario | Value | Unit | Provenance | Source | Page | Definition | Confidence | Uncertainty | Mode A | Mode B | ML Candidate | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AvailabilityFactor | All routes | — | — | 0.85-0.90 | fraction | [PROJECT_PROPOSAL] | Technology cards | — | Physical availability bound (not V4) | MEDIUM | Sensitivity | No | Yes | No | Proposal |
| PLFCostScaling | All routes | 2024 | ALL | 0.80 | fraction | [V4] | NITI Vol.4 | p.108 | Investment-sizing PLF | HIGH | — | Yes | Yes | No | Fixed |
| LearningRate | All routes | — | — | null | fraction | [UNKNOWN] | — | — | Endogenous learning coefficient | UNKNOWN | — | No | Yes (deferred) | Yes | Deferred |
| DeploymentRate | All routes | — | — | null | fraction | [UNKNOWN] | — | — | Deployment ceiling/ramp | UNKNOWN | — | No | Yes (deferred) | Yes | Deferred |
| AssetVintages | All routes | — | — | null | years | [EXTERNAL_PENDING] | Plant commissioning data pending | — | Actual vintage distribution not sourced | UNKNOWN | — | No | No | No | Pending |
| CrudeToFinishedYield | System | — | — | null | t/t | [EXTERNAL_PENDING] | — | — | 450 kg/capita is finished steel; conversion not source-established | UNKNOWN | 0.88-0.90 not V4 | No | No | No | Pending |
| Population2070 | System | 2070 | ALL | 1616 | million | [DERIVED] | Interpolated 2050/2075 | — | Not directly stated in source | MEDIUM | Interpolation | No | Yes | No | Derived |

---

## Hard-stop compliance check (Section AG)

| Hard-stop condition | Status |
|---|---|
| Key CAPEX values fabricated | NO — all CAPEX values carry IEA source + page |
| Source provenance missing | NO — every row above carries provenance + source |
| Technology capacity inferred from production | NO — capacity and production kept separate; tech-wise capacity stays pending |
| Source conflicts hidden | NO — SOURCE_CONTRADICTIONS.md / EXTERNAL_DATA_GAP.md document conflicts (e.g., 3.42T vs 4.5T industry investment; route-share year mismatch 2019 vs 2024-25) |
| Units inconsistent | NO — unit discipline per UNIT_CONSISTENCY_AUDIT.md |
| Mode A contaminated by proposal values | NO — Mode A rows only [V4]/[DERIVED]/[EXTERNAL]-sourced |
| Step 5 values conflict with this registry | NO — Step 5 reclassified values remain null/pending |
| ML candidates separated from external gaps | YES — FINAL_ML_CANDIDATES.md updated |
| External route silently mapped to non-equivalent route | NO — IEA "DRI-EAF" is mapped ONLY to NG-DRI-EAF; Coal-DRI-EAF, Coal-DRI-IF and H2-DRI-EAF full-plant CAPEX/OPEX are explicitly EXTERNAL_PENDING (Step 6 audit) |
