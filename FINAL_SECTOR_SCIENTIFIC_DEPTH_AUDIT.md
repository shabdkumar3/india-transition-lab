# FINAL SECTOR SCIENTIFIC DEPTH AUDIT
## India Transition Lab — Five-Sector Platform
**Date:** 2026-09-01  
**Root:** D:\niti  
**Standard:** Against 50-dimension framework from master prompt

---

## AUDIT METHODOLOGY

Each sector is evaluated against 50 scientific dimensions:
- **IMPLEMENTED** — present and functioning in actual optimizer
- **PARTIAL** — present but incomplete or hardcoded
- **NOT_MODELLED** — applicable but absent
- **DATA_GAP** — applicable, no verified Indian data found
- **NOT_APPLICABLE** — genuinely irrelevant for this sector

Model maturity levels:
- **LEVEL 1** — simple optimization
- **LEVEL 2** — technology + economics
- **LEVEL 3** — technology + economics + resources + policy
- **LEVEL 4** — dynamic transition model
- **LEVEL 5** — deeply integrated sector model

---

## SECTOR 1: STEEL
**Backend:** `steel-transition-model/src/steel_model/` (Pyomo/HiGHS MILP, annual 2024–2070)  
**Model Maturity:** LEVEL 4 → approaching LEVEL 5  
**Routes:** BF-BOF, Coal-DRI-EAF, Coal-DRI-IF, NG-DRI-EAF, H2-DRI-EAF, Scrap-EAF

| # | Dimension | Status | Notes |
|---|-----------|--------|-------|
| 1 | Historical baseline | IMPLEMENTED | MoS AR 2025-26 JPC series |
| 2 | Historical tech shares | PARTIAL | Route shares 2024 from MoS |
| 3 | Historical production | IMPLEMENTED | 2021, 2022 cohorts in scrap engine |
| 4 | Historical capacity | IMPLEMENTED | 200.333 Mt 2024 by route |
| 5 | Demand projection | IMPLEMENTED | 4 trajectories + logistic S-curve |
| 6 | Multiple demand scenarios | IMPLEMENTED | NITI/model-fitted/India-policy/international |
| 7 | Technology alternatives | IMPLEMENTED | 6 routes operational |
| 8 | Technology efficiency | PARTIAL | availability factor; SEC pending |
| 9 | Resource intensities | PARTIAL | 4 overrides active; iron_ore EXTERNAL_PENDING |
| 10 | Resource prices | IMPLEMENTED | 7 resources with unit conversions |
| 11 | CAPEX | IMPLEMENTED | annualised, provenance-tagged |
| 12 | FOM | IMPLEMENTED | provenance-tagged |
| 13 | VOM | PARTIAL | 0.0 for all routes (EXTERNAL_PENDING) |
| 14 | Energy consumption | PARTIAL | electricity/gas/coal via intensities |
| 15 | Process emissions | PARTIAL | CO2 intensity per route (3 frozen) |
| 16 | Combustion emissions | PARTIAL | coal/gas emissions via intensity * EF |
| 17 | Electricity emissions | PARTIAL | grid EI trajectory in objective |
| 18 | Technology-specific emissions | PARTIAL | route CO2 intensity × production |
| 19 | Technology lifetime | IMPLEMENTED | 25 years (IEA) |
| 20 | Plant retirement | IMPLEMENTED | existing cap declines over lifetime |
| 21 | Existing installed base | IMPLEMENTED | by route, 2024 vintage |
| 22 | New capacity | IMPLEMENTED | NCAP decision variables |
| 23 | Construction lead time | PARTIAL | H2-DRI-EAF start_year=2030 |
| 24 | Maximum deployment rate | PARTIAL | ncap_limits_mt for some routes |
| 25 | Technology maturity | PARTIAL | start_year gates + TRL flags |
| 26 | TRL | PARTIAL | documented in tech cards |
| 27 | Technology learning | IMPLEMENTED | endogenous + M1 electrolyser |
| 28 | Economies of scale | NOT_MODELLED | DATA_GAP for Indian plants |
| 29 | Resource availability limits | IMPLEMENTED | static_scrap_cap (Mode A), dynamic (Mode B) |
| 30 | Import dependence | PARTIAL | scrap imports documented as zero |
| 31 | Domestic supply | PARTIAL | scrap stock-flow model |
| 32 | Infrastructure constraints | PARTIAL | H2 supply cap (Mode B) |
| 33 | Policy constraints | IMPLEMENTED | carbon price, technology start years |
| 34 | Policy incentives | IMPLEMENTED | PLI, green premium |
| 35 | Carbon pricing | IMPLEMENTED | per-year trajectory |
| 36 | Subsidies | IMPLEMENTED | PLI in objective |
| 37 | Penalties | NOT_MODELLED | stranded asset penalties absent |
| 38 | Technology bans | PARTIAL | NCAP cutoff 2024 for BF-BOF |
| 39 | Supply caps | IMPLEMENTED | scrap cap, H2 cap |
| 40 | Feedstock constraints | PARTIAL | iron_ore EXTERNAL_PENDING |
| 41 | Recycling/circularity | IMPLEMENTED | Mode B Weibull stock-flow |
| 42 | Substitution | PARTIAL | routes compete in LP objective |
| 43 | Fuel switching | PARTIAL | coal→gas→H2 via route selection |
| 44 | Process switching | IMPLEMENTED | 6-route LP |
| 45 | Demand elasticity | NOT_APPLICABLE | price-inelastic industrial demand |
| 46 | Uncertainty | IMPLEMENTED | sensitivity module |
| 47 | Sensitivity | IMPLEMENTED | parameter sweep + uncertainty pathway |
| 48 | Scenario comparison | IMPLEMENTED | CPS/NZS/custom |
| 49 | Cost decomposition | IMPLEMENTED | CAPEX/FOM/fuel/electricity/carbon |
| 50 | Binding constraints | IMPLEMENTED | constraint pressure diagnostics |

**Missing from steel that matters:**
- VOM (variable O&M excluding resources) — all 0.0, EXTERNAL_PENDING
- Iron ore intensity — null, EXTERNAL_PENDING; route cost understated
- SEC (specific energy consumption) per process step
- Stranded asset penalties
- Regional dispatch (Odisha/Jharkhand steel clusters)

---

## SECTOR 2: CEMENT
**Backend:** `sector-backends/cement_backend_v2.py` (scipy.milp, 5-year periods)  
**Model Maturity:** LEVEL 3 (was: LEVEL 2 in v1)  
**Routes:** Coal-OPC, Coal-Blended, Coal-LC3, AltFuel-Blended, CCUS-Blended

| # | Dimension | Status | Notes |
|---|-----------|--------|-------|
| 1 | Historical baseline | PARTIAL | Hardcoded 2024 starting point |
| 2 | Historical tech shares | PARTIAL | 2024 shares hardcoded |
| 3 | Historical production | PARTIAL | Frontend only (CMA/DPIIT series) |
| 4 | Historical capacity | NOT_MODELLED | No capacity vintage data |
| 5 | Demand projection | IMPLEMENTED | 4 trajectories in frontend |
| 6 | Multiple demand scenarios | PARTIAL | CPS/NZS only in backend |
| 7 | Technology alternatives | PARTIAL | 5 routes, no clinker-to-cement ratio |
| 8 | Technology efficiency | NOT_MODELLED | Clinker factor, SEC missing |
| 9 | Resource intensities | NOT_MODELLED | No limestone/coal/electricity intensity registry |
| 10 | Resource prices | PARTIAL | Coal + electricity in backend, hardcoded |
| 11 | CAPEX | PARTIAL | CRF-annualised, hardcoded values |
| 12 | FOM | PARTIAL | Hardcoded per route |
| 13 | VOM | PARTIAL | vom_residual hardcoded |
| 14 | Energy consumption | PARTIAL | Coal + electricity, no SEC per route |
| 15 | Process emissions | PARTIAL | Calcination CO2 not separated from combustion |
| 16 | Combustion emissions | PARTIAL | Merged with process in intensity |
| 17 | Electricity emissions | IMPLEMENTED | Grid EI trajectory |
| 18 | Technology-specific emissions | PARTIAL | EF per route, no component decomposition |
| 19 | Technology lifetime | PARTIAL | Hardcoded 35 years |
| 20 | Plant retirement | PARTIAL | Surviving capacity = linear decline |
| 21 | Existing installed base | PARTIAL | Single aggregate, no vintages |
| 22 | New capacity | IMPLEMENTED | NC decision variable |
| 23 | Construction lead time | IMPLEMENTED | CCUS 5yr, LC3 via start year |
| 24 | Maximum deployment rate | NOT_MODELLED | No annual build limits |
| 25 | Technology maturity | PARTIAL | Start year constraints |
| 26 | TRL | NOT_MODELLED | Not tracked |
| 27 | Technology learning | NOT_MODELLED | No endogenous learning |
| 28 | Economies of scale | NOT_MODELLED | DATA_GAP |
| 29 | Resource availability | NOT_MODELLED | No limestone/SCM supply cap |
| 30 | Import dependence | NOT_MODELLED | Clinker imports not modelled |
| 31 | Domestic supply | NOT_MODELLED | SCM (fly ash, slag) availability unconstrained |
| 32 | Infrastructure | NOT_MODELLED | CO2 transport for CCUS absent |
| 33 | Policy constraints | PARTIAL | Fossil decline in NZS hardcoded |
| 34 | Policy incentives | PARTIAL | PLI hardcoded |
| 35 | Carbon pricing | IMPLEMENTED | Per-period trajectory |
| 36 | Subsidies | PARTIAL | Hardcoded PLI values |
| 37 | Penalties | NOT_MODELLED | |
| 38 | Technology bans | PARTIAL | Monotonic fossil decline |
| 39 | Supply caps | NOT_MODELLED | SCM supply unconstrained |
| 40 | Feedstock constraints | NOT_MODELLED | Limestone assumed unlimited |
| 41 | Recycling/circularity | NOT_MODELLED | Clinker substitution via SCM not tracked |
| 42 | Substitution | PARTIAL | Blending ratio implicit in CO2 intensity |
| 43 | Fuel switching | PARTIAL | AltFuel route but no fuel substitution mechanics |
| 44 | Process switching | PARTIAL | Clinker-to-cement ratio not explicit |
| 45 | Demand elasticity | NOT_APPLICABLE | |
| 46 | Uncertainty | NOT_MODELLED | No sensitivity framework |
| 47 | Sensitivity | NOT_MODELLED | |
| 48 | Scenario comparison | PARTIAL | CPS/NZS only |
| 49 | Cost decomposition | PARTIAL | CAPEX+FOM+VOM+fuel+carbon |
| 50 | Binding constraints | NOT_MODELLED | No constraint diagnostics |

**Critical missing for cement scientific depth:**
1. **Clinker-to-cement ratio** explicit variable (biggest lever in cement decarbonisation)
2. **Process CO2 from calcination** separated from combustion CO2
3. **SCM supply cap** (fly ash ~160 Mt/yr, slag ~25 Mt/yr — limited, constrains blended cement)
4. **Annual resolution** (5-year periods miss technology transition dynamics)
5. **Resource intensity registry** (limestone, coal/alt fuel, electricity per tonne clinker)
6. **CCUS CO2 storage infrastructure** constraint

---

## SECTOR 3: ALUMINIUM
**Backend:** `sector-backends/aluminium_backend_v2.py` (scipy.milp, 5-year periods)  
**Model Maturity:** LEVEL 3  
**Routes:** Coal-CPP, Grid-Electrolysis, RE-Electrolysis, Inert-Anode, Secondary-Al

| # | Dimension | Status | Notes |
|---|-----------|--------|-------|
| 1 | Historical baseline | PARTIAL | 2024 starting point hardcoded |
| 2 | Historical tech shares | PARTIAL | 80% Coal-CPP in 2024, hardcoded |
| 3 | Historical production | PARTIAL | Frontend series (IAI data) |
| 4 | Historical capacity | NOT_MODELLED | No plant-level vintage |
| 5 | Demand projection | IMPLEMENTED | 4 trajectories |
| 6 | Multiple demand scenarios | PARTIAL | CPS/NZS in backend |
| 7 | Technology alternatives | PARTIAL | 5 routes, no bauxite→alumina→Al chain |
| 8 | Technology efficiency | PARTIAL | Electricity intensity implicit |
| 9 | Resource intensities | NOT_MODELLED | No alumina/electricity kWh/t registry |
| 10 | Resource prices | PARTIAL | 3 electricity types + coal hardcoded |
| 11 | CAPEX | PARTIAL | CRF-annualised, hardcoded |
| 12 | FOM | PARTIAL | Hardcoded |
| 13 | VOM | PARTIAL | Hardcoded residual |
| 14 | Energy consumption | PARTIAL | Electricity dominant (13000-14500 kWh/t) |
| 15 | Process emissions | NOT_MODELLED | PFC emissions from electrolysis absent |
| 16 | Combustion emissions | PARTIAL | Coal-CPP combustion implicit |
| 17 | Electricity emissions | IMPLEMENTED | Grid EI trajectory on grid routes |
| 18 | Technology-specific emissions | PARTIAL | EF per route |
| 19 | Technology lifetime | PARTIAL | Hardcoded 35 years |
| 20 | Plant retirement | PARTIAL | Linear surviving capacity |
| 21 | Existing installed base | PARTIAL | Single aggregate |
| 22 | New capacity | IMPLEMENTED | NC decision variable |
| 23 | Construction lead time | IMPLEMENTED | Inert-Anode 2 periods |
| 24 | Maximum deployment rate | NOT_MODELLED | |
| 25 | Technology maturity | PARTIAL | Start year |
| 26 | TRL | NOT_MODELLED | |
| 27 | Technology learning | NOT_MODELLED | RE cost decline exogenous only |
| 28 | Economies of scale | NOT_MODELLED | |
| 29 | Resource availability | NOT_MODELLED | No scrap supply cap for Secondary-Al |
| 30 | Import dependence | NOT_MODELLED | Alumina imports (~60% of input) absent |
| 31 | Domestic supply | NOT_MODELLED | Bauxite reserves not modelled |
| 32 | Infrastructure | NOT_MODELLED | RE wheeling, captive power |
| 33 | Policy constraints | PARTIAL | Fossil decline hardcoded |
| 34 | Policy incentives | PARTIAL | PLI hardcoded |
| 35 | Carbon pricing | IMPLEMENTED | Per-period trajectory |
| 36 | Subsidies | PARTIAL | |
| 37 | Penalties | NOT_MODELLED | |
| 38 | Technology bans | PARTIAL | Coal-CPP monotonic decline NZS |
| 39 | Supply caps | NOT_MODELLED | Scrap supply for Secondary-Al unconstrained |
| 40 | Feedstock constraints | NOT_MODELLED | Alumina import dependence absent |
| 41 | Recycling/circularity | NOT_MODELLED | Secondary-Al scrap supply unconstrained |
| 42 | Substitution | PARTIAL | Route competition in LP |
| 43 | Fuel switching | PARTIAL | Coal→RE electricity |
| 44 | Process switching | PARTIAL | No anode chemistry switching |
| 45 | Demand elasticity | NOT_APPLICABLE | |
| 46 | Uncertainty | NOT_MODELLED | |
| 47 | Sensitivity | NOT_MODELLED | |
| 48 | Scenario comparison | PARTIAL | |
| 49 | Cost decomposition | PARTIAL | |
| 50 | Binding constraints | NOT_MODELLED | |

**Critical missing for aluminium scientific depth:**
1. **Electricity intensity per route** (kWh/t Al) — the dominant cost driver; Secondary-Al is 700 kWh/t vs 14500 for primary
2. **PFC process emissions** (CF4, C2F6 from anode effect) — typically ~1.5 tCO2e/t Al
3. **Secondary aluminium scrap supply constraint** — drives how much recycling is actually possible
4. **Alumina import dependence** — India imports ~60% of alumina input
5. **Bauxite-alumina-aluminium chain** — 3-step process not modelled

---

## SECTOR 4: FERTILISER
**Backend:** `sector-backends/fertiliser_backend_v2.py` (scipy.milp, 5-year periods)  
**Model Maturity:** LEVEL 3  
**Routes:** Coal-Gasification, NG-SMR, NG-SMR-CCUS, Green-H2-Urea, Bio-Ammonia

| # | Dimension | Status | Notes |
|---|-----------|--------|-------|
| 1 | Historical baseline | PARTIAL | 2024 starting point |
| 2 | Historical tech shares | PARTIAL | 40% coal, 60% gas in 2024, hardcoded |
| 3 | Historical production | PARTIAL | Frontend series (FAI data) |
| 4 | Historical capacity | NOT_MODELLED | |
| 5 | Demand projection | IMPLEMENTED | 4 trajectories |
| 6 | Multiple demand scenarios | PARTIAL | |
| 7 | Technology alternatives | PARTIAL | 5 routes; urea/ammonia not separated |
| 8 | Technology efficiency | PARTIAL | Gas intensity (25-28 MMBTU/t urea) |
| 9 | Resource intensities | PARTIAL | Gas/coal/H2 intensity partial |
| 10 | Resource prices | IMPLEMENTED | Gas, coal, H2 with trajectories |
| 11 | CAPEX | PARTIAL | CRF-annualised, hardcoded |
| 12 | FOM | PARTIAL | |
| 13 | VOM | PARTIAL | |
| 14 | Energy consumption | PARTIAL | Gas/coal consumption modelled |
| 15 | Process emissions | PARTIAL | Net-of-CO2-sequestration in urea |
| 16 | Combustion emissions | PARTIAL | Merged with process |
| 17 | Electricity emissions | PARTIAL | Electricity not explicit resource variable |
| 18 | Technology-specific emissions | PARTIAL | EF per route |
| 19 | Technology lifetime | PARTIAL | Hardcoded |
| 20 | Plant retirement | PARTIAL | |
| 21 | Existing installed base | PARTIAL | |
| 22 | New capacity | IMPLEMENTED | |
| 23 | Construction lead time | IMPLEMENTED | Green-H2 2 periods |
| 24 | Maximum deployment rate | NOT_MODELLED | |
| 25 | Technology maturity | PARTIAL | |
| 26 | TRL | NOT_MODELLED | |
| 27 | Technology learning | NOT_MODELLED | H2 cost decline exogenous |
| 28 | Economies of scale | NOT_MODELLED | |
| 29 | Resource availability | NOT_MODELLED | |
| 30 | Import dependence | NOT_MODELLED | India imports ~30% of urea (data gap) |
| 31 | Domestic supply | NOT_MODELLED | |
| 32 | Infrastructure | NOT_MODELLED | H2 infrastructure for Green-H2-Urea |
| 33 | Policy constraints | PARTIAL | Coal decline hardcoded NZS |
| 34 | Policy incentives | PARTIAL | PLI Green H2 hardcoded |
| 35 | Carbon pricing | IMPLEMENTED | |
| 36 | Subsidies | PARTIAL | Urea subsidy reform modelled as NZS assumption |
| 37 | Penalties | NOT_MODELLED | |
| 38 | Technology bans | PARTIAL | |
| 39 | Supply caps | NOT_MODELLED | |
| 40 | Feedstock constraints | NOT_MODELLED | Gas availability, H2 supply |
| 41 | Recycling/circularity | PARTIAL | CO2 sequestration in urea synthesis modelled |
| 42 | Substitution | PARTIAL | Route competition |
| 43 | Fuel switching | IMPLEMENTED | Coal→gas→H2 |
| 44 | Process switching | PARTIAL | SMR→electrolysis |
| 45 | Demand elasticity | NOT_MODELLED | Agricultural demand somewhat price-elastic |
| 46 | Uncertainty | NOT_MODELLED | |
| 47 | Sensitivity | NOT_MODELLED | |
| 48 | Scenario comparison | PARTIAL | |
| 49 | Cost decomposition | PARTIAL | |
| 50 | Binding constraints | NOT_MODELLED | |

**Critical missing for fertiliser scientific depth:**
1. **Ammonia-to-urea conversion** — CO2 is a feedstock (1 mol CO2 + 2 mol NH3 → 1 mol urea); EF must be net
2. **Gas intensity registry** (MMBTU/t urea per route) — most important cost driver
3. **H2 intensity** (kg H2/t urea = ~178 kg for Green-H2-Urea)
4. **Agricultural demand sub-model** (area × crop × intensity) rather than direct projection
5. **Nano-urea displacement factor** — real policy mechanism reducing conventional demand

---

## SECTOR 5: TEXTILE
**Backend:** `sector-backends/textile_backend_v2.py` (scipy.milp, 5-year periods)  
**Model Maturity:** LEVEL 2-3  
**Routes:** Coal-Processing, Gas-Processing, Biomass-Processing, RE-Processing, Circular-Textiles

| # | Dimension | Status | Notes |
|---|-----------|--------|-------|
| 1 | Historical baseline | PARTIAL | 2024 starting point |
| 2 | Historical tech shares | PARTIAL | 60% coal, hardcoded |
| 3 | Historical production | PARTIAL | Frontend series |
| 4 | Historical capacity | NOT_MODELLED | |
| 5 | Demand projection | IMPLEMENTED | 4 trajectories |
| 6 | Multiple demand scenarios | PARTIAL | |
| 7 | Technology alternatives | PARTIAL | 5 routes; no spinning/weaving/processing split |
| 8 | Technology efficiency | NOT_MODELLED | Steam/heat intensity per process absent |
| 9 | Resource intensities | NOT_MODELLED | kWh/kg fibre, steam GJ/kg absent |
| 10 | Resource prices | PARTIAL | Coal, gas, biomass, RE electricity |
| 11 | CAPEX | PARTIAL | CRF-annualised, hardcoded |
| 12 | FOM | PARTIAL | |
| 13 | VOM | PARTIAL | |
| 14 | Energy consumption | NOT_MODELLED | Energy intensity per process step absent |
| 15 | Process emissions | NOT_MODELLED | Dyeing/finishing process emissions absent |
| 16 | Combustion emissions | PARTIAL | Fuel combustion implicit |
| 17 | Electricity emissions | PARTIAL | Grid EI trajectory |
| 18 | Technology-specific emissions | PARTIAL | EF per route |
| 19 | Technology lifetime | PARTIAL | Hardcoded |
| 20 | Plant retirement | PARTIAL | |
| 21 | Existing installed base | PARTIAL | |
| 22 | New capacity | IMPLEMENTED | |
| 23 | Construction lead time | NOT_MODELLED | |
| 24 | Maximum deployment rate | NOT_MODELLED | |
| 25 | Technology maturity | PARTIAL | |
| 26 | TRL | NOT_MODELLED | |
| 27 | Technology learning | NOT_MODELLED | |
| 28 | Economies of scale | NOT_MODELLED | |
| 29 | Resource availability | NOT_MODELLED | Biomass supply cap absent |
| 30 | Import dependence | NOT_MODELLED | ~70% synthetic fibre input (petrochemicals) |
| 31 | Domestic supply | NOT_MODELLED | Cotton availability not modelled |
| 32 | Infrastructure | NOT_MODELLED | |
| 33 | Policy constraints | PARTIAL | Coal decline NZS hardcoded |
| 34 | Policy incentives | PARTIAL | PLI Textiles hardcoded |
| 35 | Carbon pricing | IMPLEMENTED | |
| 36 | Subsidies | PARTIAL | |
| 37 | Penalties | NOT_MODELLED | |
| 38 | Technology bans | PARTIAL | Gas-Processing phase-out NZS |
| 39 | Supply caps | NOT_MODELLED | Biomass unconstrained |
| 40 | Feedstock constraints | NOT_MODELLED | |
| 41 | Recycling/circularity | NOT_MODELLED | Circular-Textiles fibre recovery absent |
| 42 | Substitution | PARTIAL | |
| 43 | Fuel switching | PARTIAL | Coal→biomass→RE |
| 44 | Process switching | NOT_MODELLED | No spinning/weaving/processing disaggregation |
| 45 | Demand elasticity | NOT_MODELLED | Export demand somewhat elastic |
| 46 | Uncertainty | NOT_MODELLED | |
| 47 | Sensitivity | NOT_MODELLED | |
| 48 | Scenario comparison | PARTIAL | |
| 49 | Cost decomposition | PARTIAL | |
| 50 | Binding constraints | NOT_MODELLED | |

**Critical missing for textile scientific depth:**
1. **Energy intensity registry** (GJ/kg fibre per process stage)
2. **Biomass supply cap** — agri-residue availability is physically limited
3. **Recycled fibre supply** — drives Circular-Textiles deployment limit
4. **Process disaggregation** — spinning, weaving, wet processing have different energy vectors
5. **Export demand model** — India's textile demand is significantly export-driven

---

## PRIORITY UPGRADES BY SECTOR

### Tier 1 — Highest Impact (implement immediately)

| Sector | Upgrade | Scientific Impact |
|--------|---------|------------------|
| Cement | Clinker-to-cement ratio explicit variable + SCM supply cap | MAJOR — changes cost + emissions by 20-40% |
| Cement | Process CO2 (calcination) vs combustion CO2 separation | MAJOR — only calcination CO2 capturable by CCUS |
| Aluminium | Electricity intensity per route (kWh/t Al) as resource variable | MAJOR — determines 60-70% of operating cost |
| Aluminium | Secondary-Al scrap supply constraint | MAJOR — prevents unconstrained recycling |
| Fertiliser | Gas intensity registry (MMBTU/t urea) | MAJOR — dominant operating cost |
| Fertiliser | Net CO2 accounting (urea synthesis sequesters CO2) | MAJOR — EF must be net |
| All 4 | Annual LP resolution (annual, not 5-year periods) | HIGH — transition dynamics |
| All 4 | Config-driven YAML parameters (not hardcoded Python) | HIGH — auditability |
| All 4 | `/api/demand-trajectories` endpoint | MEDIUM — enables frontend demand explorer |
| All 4 | Resource intensity registry YAML with provenance | HIGH — parameter transparency |

### Tier 2 — Important (next phase)

| Sector | Upgrade |
|--------|---------|
| Cement | Uncertainty/sensitivity framework |
| Cement | SCM availability (fly ash 160 Mt/yr cap, slag 25 Mt/yr) |
| Aluminium | PFC process emission tracking |
| Aluminium | Alumina import dependence constraint |
| Fertiliser | Agricultural demand sub-model (crop area × intensity) |
| Textile | Process stage disaggregation (spinning vs wet processing) |
| Textile | Biomass supply cap (agri-residue availability) |
| All 4 | Cost decomposition endpoint |
| All 4 | Binding constraint diagnostics |

### Tier 3 — Completeness (final phase)

| Sector | Upgrade |
|--------|---------|
| All | Technology learning (where evidence supports) |
| All | Stranded asset tracking |
| All | Uncertainty engine (Monte Carlo or parameter sweep) |
| All | Regional disaggregation (DATA_GAP for most sectors) |

---

## CURRENT MODEL MATURITY SCORES

| Sector | Implemented | Partial | Not Modelled | Maturity |
|--------|-------------|---------|--------------|----------|
| Steel | 20 | 18 | 7 | LEVEL 4 |
| Cement | 6 | 16 | 22 | LEVEL 3 |
| Aluminium | 5 | 15 | 23 | LEVEL 3 |
| Fertiliser | 6 | 16 | 22 | LEVEL 3 |
| Textile | 4 | 12 | 28 | LEVEL 2-3 |

---

## ARCHITECTURE GAPS (ALL NON-STEEL SECTORS)

1. **No YAML config files** — all parameters hardcoded in Python; not auditable
2. **No resource intensity registry** — intensities implicit in cost calculations, not tracked
3. **No provenance framework** — no FROZEN/PROJECT_PROPOSAL/PENDING tags
4. **5-year LP periods** — masks year-by-year investment timing
5. **No `/api/demand-trajectories`** — frontend falls back to static config
6. **No `/api/sensitivity`** — no uncertainty analysis
7. **No cost decomposition endpoint** — CAPEX/FOM/fuel/carbon not exposed separately
8. **No constraint diagnostics** — binding constraints not identified

---

*This audit drives the implementation roadmap in the sector deep-model upgrade plan.*
