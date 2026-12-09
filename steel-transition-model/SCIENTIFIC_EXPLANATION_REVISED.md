# THE INDIA STEEL TRANSITION MODEL — Complete Scientific Explanation (REVISED)

## 1. THE BIG PICTURE

This is a **multi-period Mixed Integer Linear Programming (MILP) optimization model** that finds the **minimum-cost pathway** for India to produce its projected steel demand from 2024 to 2070, across 6 competing technology routes, subject to physical, economic, and policy constraints.

The answer it produces is: **"Given these assumptions, what is the cheapest way to build and operate India's steel industry?"**

It does NOT predict the future. It finds the **mathematically optimal solution** given whatever assumptions you feed it. The model runs in two distinct modes:

- **Mode A** — A bare-bones diagnostic/control run (unconstrained least-cost, no realism enhancements)
- **Mode B** — The enriched production model with dynamic scrap, endogenous learning, carbon pricing, construction lead times, policy incentives, and all Step 20/21/22 enhancements active

---

## 2. THE QUESTION IT ANSWERS

India currently produces ~144 Mt of steel per year (2024). Demand is projected to reach **821 Mt by 2070** — nearly 6× growth. That steel has to be made by *something*. The model asks:

> "Over 47 years (2024–2070), what is the cheapest combination of technology investments, capacity builds, production allocations, and resource purchases that satisfies India's annual steel demand, given physical constraints, technology costs, and policy rules?"

---

## 3. THE SIX TECHNOLOGY ROUTES

India's steel is produced through six distinct technology pathways. Each has different economics, energy needs, emissions, and resource requirements:

| Route | What it does | Key input | Current share (Vol.4) |
|---|---|---|---|
| **BF-BOF** | Iron ore → Blast Furnace → Basic Oxygen Furnace | Coking coal + iron ore | ~43% (61.6 Mt) |
| **Coal-DRI-EAF** | Iron ore → Coal-based DRI → Electric Arc Furnace | Non-coking coal + electricity | ~6% (~9 Mt) |
| **Coal-DRI-IF** | Iron ore → Coal-based DRI → Induction Furnace | Non-coking coal | ~35% (51.1 Mt) |
| **NG-DRI-EAF** | Iron ore → Natural Gas DRI → Electric Arc Furnace | Natural gas + electricity | ~6% (~8.9 Mt) |
| **H2-DRI-EAF** | Iron ore → Green Hydrogen DRI → Electric Arc Furnace | Green hydrogen + electricity | 0% (pilot/not yet commercial) |
| **Scrap-EAF** | Recycled steel scrap → Electric Arc Furnace | Scrap + electricity | ~9% (~13.5 Mt) |

All 6 routes are now enabled in **both Mode A and Mode B** — a significant change from earlier versions where only BF-BOF, NG-DRI-EAF, and Scrap-EAF were costed.

---

## 4. THE MATHEMATICAL FORMULATION

### 4a. Decision Variables

The model decides six things for every route *i* and every year *t*:

| Variable | Meaning | Unit |
|---|---|---|
| **NCAP[i,t]** | How much *new* capacity to build | Mt steel/year |
| **CAP[i,t]** | Total installed capacity at end of year | Mt steel/year |
| **ACT[i,t]** | How much steel to actually produce | Mt steel/year |
| **RET[i,t]** | How much capacity to retire | Mt steel/year |
| **RES[r,t]** | Total consumption of resource *r* | Physical units |
| **CO2[t]** | Total CO₂ emissions | Mt CO₂/year |

The flat LP vector has **6 routes × 47 years × 4 blocks** (NCAP, CAP, ACT, RET) + **7 resources × 47 years** (RES) + **47 years** (CO2) = **~1,200 decision variables**.

### 4b. The Objective Function

The model **minimizes total discounted system cost**:

```
min  Σ_t  df(t) × [ Σ_i (Capex_i × CAP[i,t] + (FOM_i + VOM_i) × ACT[i,t])
                     + Σ_r  Price_r × RES[r,t]
                     + CarbonPrice[t] × CO2[t]           (if enabled)
                     + StrandedCost_i × RET[i,t]         (if enabled)
                     + Incentive_i,t × ACT[i,t]          (if enabled, negative = subsidy)
                     − GreenPremium[t] × ACT[i,t]        (if enabled, negative = revenue)
                   ]
```

Where:
- **df(t) = (1 + r)^(−(t − 2024))** is the discount factor at rate *r* (default 0.08)
- **Capex_i** = annualized capital cost per tonne of capacity/year (USD/t-capacity/year)
- **FOM_i** = fixed O&M per tonne produced (USD/t steel)
- **VOM_i** = variable O&M per tonne produced (USD/t steel) — **now non-zero in Mode B**
- **Price_r** = price of resource *r* in cost-per-model-unit (with explicit unit conversion)
- **RES[r,t]** = total consumption of resource *r* in year *t*

**Optional enhancements (all active in Mode B):**
- **Carbon price** — adds df(t) × carbon_price[t] × CO2[t]
- **Stranded asset cost** — penalty on RET[i,t] (discourages premature retirement)
- **Policy incentives (PLI)** — negative cost on ACT[i,t] (subsidy)
- **Green steel premium** — revenue bonus for low-emission routes
- **WACC risk premium** — multiplier on CAPEX for higher-risk technologies
- **Time-varying resource prices** — resource prices change over time (H₂, electricity, scrap decline with learning; scrap rises with demand)
- **Endogenous learning** — CAPEX declines with cumulative deployment via learning-by-doing

### 4c. The Nine Constraint Families

#### Constraint 1: DEMAND BALANCE (Equality)
```
For each year t:
    Σ_i  ACT[i,t] = Demand_t
```
**Translation:** Total steel produced across all routes must equal India's demand that year. No shortfall, no surplus.

The demand is interpolated piecewise-linearly from Vol.4 anchor points:
- 2024: 144.29 Mt
- 2050: 624.00 Mt  
- 2070: 821.00 Mt

#### Constraint 2: CAPACITY-ACTIVITY BOUND (Inequality)
```
For each route i, year t:
    ACT[i,t] − Availability_i × CAP[i,t]  ≤  0
```
**Translation:** You cannot produce more steel from a route than its installed capacity × plant availability factor.

Availability values: BF-BOF 0.90, Coal-DRI-EAF 0.85, Coal-DRI-IF 0.85, NG-DRI-EAF 0.90, H2-DRI-EAF 0.90, Scrap-EAF 0.90.

**Critical distinction:** Availability (0.85–0.90) is a **physical operating bound**. It is NOT the same as the 80% PLF (Plant Load Factor) from Vol.4 which is a **cost-sizing convention**.

#### Constraint 3: CAPACITY EVOLUTION WITH CONSTRUCTION LEAD TIME (Equality)
```
For each route i, year t:
    CAP[i,t] = Existing_i + Σ_{s ≤ t-L_i} NCAP[i,s] − Σ_{s ≤ t} RET[i,s]
```
**Translation:** Installed capacity equals whatever existed at the start, plus all new capacity built **(accounting for construction lead time L_i)**, minus everything retired.

**Lead times (now active in Mode B):** BF-BOF 3yr, Coal-DRI-EAF 2yr, Coal-DRI-IF 2yr, NG-DRI-EAF 2yr, H2-DRI-EAF 3yr, Scrap-EAF 1yr.

This means a capacity decision at year *s* only contributes to CAP from year *s + L* — critical for pathway timing.

#### Constraint 4: RETIREMENT VINTAGE (Inequality)
```
For each route i, year t:
    Σ_{s ≤ t} RET[i,s]  −  Σ_{s ≤ t−lifetime} NCAP[i,s]  ≤  0
```
**Translation:** You can only retire plants that have reached their economic lifetime (25 years in baseline).

#### Constraint 5: RESOURCE ACCOUNTING (Equality)
```
For each resource r, year t:
    RES[r,t]  =  Σ_i  ACT[i,t] × Intensity[i,r]
```
**Translation:** Total consumption of each resource equals the sum of (production × intensity) across all routes.

The seven resources tracked: iron ore, scrap, coking coal, non-coking coal, natural gas, hydrogen, electricity.

**Mode B resource intensities (now fully specified for all 6 routes):**

| Route | Iron ore (t/t) | Scrap (t/t) | Coking coal | Non-coking coal | Gas | H₂ | Electricity |
|---|---|---|---|---|---|---|---|
| BF-BOF | 1.60 | 0.15 | 0.89 | — | — | — | ~0.03 |
| Coal-DRI-EAF | 1.45 | 0.20 | — | 1.20 | — | — | ~0.15 |
| Coal-DRI-IF | 1.45 | 0.15 | — | 1.20 | — | — | ~0.05 |
| NG-DRI-EAF | 1.42 | 0.20 | — | — | ~5.2 | — | ~0.10 |
| H2-DRI-EAF | 1.42 | — | — | — | — | ~55 kg/t | ~0.50 |
| Scrap-EAF | — | 1.08 | — | — | — | — | ~0.45 |

#### Constraint 6: EMISSIONS (Equality)
```
For each year t:
    CO2[t]  =  Σ_i  ACT[i,t] × (Process_i + Combustion_i + GridElec_i,t)
```
Where **GridElec_i,t** = resource_intensity[i, electricity] × grid_emission_intensity[t] (when grid emission tracking is enabled).

**Grid emission intensity (now active):** 0.716 tCO₂/MWh (2024, CEA baseline) declining to 0.020–0.055 tCO₂/MWh by 2070 depending on CPS/NZS scenario.

This prevents electric routes (H₂-DRI-EAF, Scrap-EAF) from appearing zero-carbon while India's grid is still coal-heavy.

#### Constraint 7: SCRAP BALANCE (Mode B only, Inequality)
```
For each year t:
    RES_scrap,t ≤ UsableScrap_t + ScrapImports_t + HistoricalSupplement_t
```

Where the full stock-flow model:
```
EOLScrapGen_t = Σ_{τ<2024} HistProd_τ · ω(t-τ)      [historical cohorts]
              + Σ_{τ=2024}^{t-1} TotalModelProd_τ · ω(t-τ)  [model cohorts]

CollectedScrap_t  = EOLScrapGen_t × CollectionRate_t    [CR = 0.80]
UsableScrap_t     = CollectedScrap_t × ProcessingYield_t [PY = 0.90]
```

The lifetime kernel ω is **Weibull(2.5, 20)** — a probability distribution for how long steel stays in use before becoming end-of-life scrap.

**The key feedback:** More production today → more future EOL scrap → more future Scrap-EAF potential. This flows through the MILP equations (linear coefficients on past ACT variables), never by forcing future shares.

**Historical scrap supplement:** Since production data for 1990-2020 is EXTERNAL_PENDING, a supplement provides usable scrap from these unmodeled cohorts. Calibrated to Vol.4 actual: ~30 Mt in 2024, declining to ~1 Mt by 2070 as pre-2021 stock depletes.

**Scrap imports:** Explicitly set to 0 Mt (imports excluded from this version, documented).

#### Constraint 8: TECHNOLOGY RAMP LIMITS (Mode B only, Inequality)
```
For each route i, year t:
    NCAP[i,t]  ≤  ramp_limit[i, scenario]
```
**Translation:** You cannot build more than X Mt/yr of new capacity for any route.

This is the core TIMES mechanism preventing physically unrealistic overnight transitions.

**Ramp limits (Mt/yr new capacity):**

| Route | CPS | NZS |
|---|---|---|
| H2-DRI-EAF | 8.0 | 20.0 |
| Scrap-EAF | 15.0 | 20.0 |
| NG-DRI-EAF | 12.0 | 10.0 |
| Coal-DRI-EAF | 12.0 | 8.0 |
| Coal-DRI-IF | 15.0 | 12.0 |
| BF-BOF | (cutoff) | (cutoff) |

#### Constraint 9: POLICY CAPACITY CUTOFFS (Mode B only, Bounds)
```
For each route i with cutoff year Y:
    NCAP[i,t] = 0  for all t > Y
```
**Active policy rules:**

| Scenario | Route | Cutoff | Meaning |
|---|---|---|---|
| CPS | Coal-DRI-IF | 2030 | No new Coal-DRI-IF capacity after 2030 |
| CPS | BF-BOF | 2024 | No new BF-BOF investment ever (existing fleet ages out) |
| NZS | Coal-DRI-IF | 2030 | Same as CPS |
| NZS | NG-DRI-EAF | 2040 | No new NG-DRI-EAF after 2040 |
| NZS | BF-BOF | 2024 | Same as CPS |

**BF-BOF monotonic decline:** Once BF-BOF production falls in a period, it cannot reverse (restart after full idle has no physical basis in India's integrated steel sector).

---

## 5. THE TWO OPERATING MODES IN DETAIL

### Mode A — Control/Benchmark Run (baseline.yaml)
- All 6 routes enabled with PROJECT_PROPOSAL economics
- M1 electrolyser learning: **OFF**
- Dynamic scrap: **OFF** (static scrap cap only)
- Endogenous learning: **OFF**
- Deployment dynamics: **OFF**
- Carbon price: **OFF**
- Grid emission intensity: **OFF**
- Time-varying prices: **OFF**
- VOM: **0.0** for all routes (EXTERNAL_PENDING)
- **Official baseline: OPTIMAL at 506,663.08615429624 M USD**

Mode A is the **reproducible benchmark**: same config → same answer, always. It is NOT a decarbonization pathway — it's an unconstrained least-cost diagnostic.

### Mode B — Enriched Production Model (mode_b_policy.yaml)
All of the following **simultaneously active**:
- Dynamic scrap with stock-flow feedback (Constraint 7)
- Endogenous learning: H2-DRI-EAF 10%/doubling, Scrap-EAF 5%/doubling
- Carbon price: CPS $2→$130/tCO₂, NZS $5→$200/tCO₂
- H₂ supply cap: 0.001 Mt (2024) → 16-30 Mt (2070)
- Stranded asset cost: 30% of annualised CAPEX per Mt retired early
- Time-varying prices: H₂, electricity, scrap all change over time
- Grid emission intensity: 0.716 → 0.020-0.055 tCO₂/MWh
- Construction lead times: 1-3 years depending on route
- WACC risk premium: H2-DRI-EAF at 1.25× standard CAPEX
- Policy incentives (PLI): H2-DRI-EAF -$20/t (2030) tapering to 0
- Green steel premium: $0 (2024) → $65/t (2070) for H2-DRI-EAF and Scrap-EAF
- Technology ramp limits: 8-20 Mt/yr depending on route and scenario
- Policy cutoffs: Coal-DRI-IF 2030, BF-BOF 2024, NG-DRI-EAF 2040 (NZS)
- BF-BOF monotonic decline from 2024
- Non-zero VOM: BF-BOF $7/t, Coal-DRI-EAF $10/t, Coal-DRI-IF $6/t, NG-DRI-EAF $12/t, H2-DRI-EAF $12/t, Scrap-EAF $18/t

**Mode A cannot contain any Mode B features** — enforced by Pydantic validators.

---

## 6. HOW PARAMETERS ENTER THE MODEL

### 6a. The Data Flow Pipeline

```
YAML config (baseline.yaml or mode_b_policy.yaml)
    ↓
load_baseline_inputs()
    ↓
IntensityLoader.load() → steel_intensities.yaml  (per-route resource coefficients)
    ↓
ResourceRegistry(dataset) → look up (route, resource, year, scenario) → value + provenance
    ↓
resolve_intensity() → PROVENANCE GATE
    ↓
BaselineInputs object (all parameters loaded)
    ↓
VariableIndex.build() → flat vector layout
    ↓
build_bounds() → lower/upper bounds on every variable (incl. lead times, cutoffs, ramp limits)
    ↓
build_constraints() → constraint matrix A, lb, ub
    ↓
build_objective() → cost vector c (incl. carbon price, stranded cost, incentives, premium, learning)
    ↓
solve_milp() → HiGHS solver via scipy.optimize.milp
    ↓
build_result() → decode solution vector x back into named quantities
    ↓
generate_explainability_results() → diagnostics, shifts, constraints, crossovers, events
```

### 6b. The Provenance Gate — THE Safety Layer

Every parameter that enters the optimization must pass through a **provenance gate** that checks its source credibility:

| Provenance Class | Can enter MILP? | Condition |
|---|---|---|
| **V4** (Vol.4 NITI Aayog) | ✅ Yes | Directly eligible |
| **TIMES** (TIMES model) | ✅ Yes | Directly eligible |
| **DERIVED** (calculated from V4/TIMES) | ✅ Yes | Must have derivation formula |
| **EXTERNAL** (IEA, IRENA, etc.) | ✅ Yes | Directly eligible |
| **PROJECT_PROPOSAL** | ⚠️ Conditional | Only if `allow_proposal_parameters: true` |
| **EXTERNAL_PENDING** | ❌ Blocked | Requires explicit allowance or override |
| **UNKNOWN** | ❌ Blocked | Requires explicit allowance or override |

**Mode B iron ore intensities are now EXTERNAL CROSSREF** (upgraded from EXTERNAL_PENDING in Mode A):
- BF-BOF: 1.60 t/t (WorldSteel BF mass balance, IEA 2020 Table A.1)
- NG/H2-DRI: 1.42 t/t (IEA shaft-furnace DRI mass balance)
- Coal-DRI: 1.45 t/t (rotary kiln, slightly lower metallization)

---

## 7. EXOGENOUS LEARNING (Endogenous Learning Loop)

In Mode B, the objective function coefficients **change dynamically** through an outer sequential iteration:

```
Initial CAPEX (from config)
    ↓
Solve MILP → get cumulative capacity Q_t for each route
    ↓
Update CAPEX: C_t = C_0 × (Q_t / Q_0)^(−b)
    ↓
Where b = −log₂(1 − learning_rate)
    ↓
Re-solve MILP
    ↓
Repeat until convergence (tolerance 0.001, max 25 iterations)
```

**Active learning rates:**
- H2-DRI-EAF: 10% cost reduction per doubling of cumulative capacity (strong learning — nascent technology)
- Scrap-EAF: 5% cost reduction per doubling (mature technology, weak learning)

Initial cumulative capacity: H2-DRI-EAF 0.5 Mt (global), Scrap-EAF 500 Mt (global).

This means H2-DRI-EAF becomes cheaper over time as more is built — a key driver of the transition pathway.

---

## 8. TIME-VARYING RESOURCE PRICES

Resource prices change over the horizon (not just CAPEX learning):

| Resource | 2024 | 2030 CPS | 2030 NZS | 2050 CPS | 2050 NZS | 2070 CPS | 2070 NZS |
|---|---|---|---|---|---|---|---|
| H₂ ($/kg) | 1.90 | 1.65 | 1.30 | 0.90 | 0.45 | 0.70 | 0.30 |
| Electricity ($/MWh) | 45 | 40 | 34 | 24 | 16 | 17 | 10 |
| Scrap ($/t) | 250 | 268 | 268 | 355 | 355 | 400 | 400 |

**H₂ price trajectory** is critical: in NZS, green hydrogen falls to $0.30/kg by 2070 (from IEA/IRENA learning curves), making H2-DRI-EAF highly competitive.

**Scrap price rises** as demand grows and competition for recycled steel intensifies (exogenous approximation from WorldSteel Scrap Monitor).

---

## 9. GREEN STEEL PREMIUM & PLI SUBSIDIES

**Green steel premium** (revenue bonus for low-emission routes):
- Routes qualifying: H2-DRI-EAF and Scrap-EAF (total emission intensity < 0.5 tCO₂/t)
- CPS: $0 (2024) → $48/t (2050) → $65/t (2070)
- NZS: same trajectory
- Reflects EU CBAM, automotive OEM green procurement, ESG supply chain pressure

**PLI subsidies** (negative cost = revenue):
- H2-DRI-EAF: -$20/t (2030) → -$10/t (2040) → $0 (2050)
- Scrap-EAF: -$4/t (2024) → -$1/t (2050) → $0 (2060)

---

## 10. THE UNCERTAINTY STUDY

Three unresolved empirical dimensions are exercised as **scenario bounds/discrete alternatives** (never promoted to frozen parameters):

### Dimension 1: Scrap-EAF Scrap Intensity
- **SCRAP_LOW:** 1.00 t scrap/t steel (lower physical bound)
- **SCRAP_HIGH:** 1.15 t scrap/t steel (upper source-supported bound)
- No frozen base value — both are legitimate scenario constructions

### Dimension 2: Coal-DRI-IF DRI Charge Ratio
- **DRI_IBM:** 0.40 (IBM IMYB 2022 — IF metallic charge ~40% DRI)
- **DRI_CEEW:** 0.875 (CEEW 2024 cluster survey — IF DRI + other ~87.5%)
- Sources **conflict** — neither promoted, both exercised as alternatives

### Dimension 3: Existing Fleet Scenario
- **FLEET_CONSERVATIVE:** documented plants only (BF-BOF 57.9 Mt)
- **FLEET_CENTRAL:** GSI/MoS aggregates (BF-BOF 95.8 Mt)
- **FLEET_ALTERNATIVE:** +15% BOF scrap interpretation (BF-BOF 70.3 Mt)
- Route-level fleet split remains **UNRESOLVED**

The study runs a grid of these dimensions to determine which pathway conclusions are **robust** vs **sensitive** to unresolved assumptions.

---

## 11. THE EXPLAINABILITY SYSTEM

After solving, the model generates structured diagnostics:

1. **Technology diagnostics** — per-route, per-year production, shares, capacity, costs
2. **Technology shift detection** — events like APPEARS, DISAPPEARS, RISE, FALL, SPIKE_ADDITION, SPIKE_RETIREMENT with thresholds
3. **Constraint diagnostics** — which constraints are BINDING (demand, capacity, scrap) each year
4. **Cost crossover analysis** — when does one route become cheaper than another?
5. **Pathway events** — connecting technology shifts to their drivers and limiting data parameters
6. **Benchmark diagnostics** — linking Vol.4 comparison differences to drivers and data limitations
7. **Scrap waypoint diagnostics** — Gate C post-solve comparison vs Vol.4 NZS targets (MATCH/BELOW/ABOVE)

---

## 12. WHY MODE A GIVES 100% SCRAP-EAF

In Mode A (no policy, no learning, no time-varying prices), Scrap-EAF dominates because:

1. **Lowest annualized CAPEX:** $46/t (vs $73 for BF-BOF, $95 for NG-DRI-EAF)
2. **Low FOM:** $43/t
3. **VOM is 0** in Mode A (all VOM is EXTERNAL_PENDING)
4. **No carbon price** — high-emission routes face no penalty
5. **No ramp limits** — Scrap-EAF can build unlimited capacity instantly
6. **Static scrap cap** allows up to 220 Mt by 2070

**This is NOT a real-world forecast.** It reflects Mode A's deliberately incomplete economics. Mode B produces a completely different, diversified pathway because it adds carbon pricing, construction delays, ramp limits, endogenous learning, time-varying prices, and policy cutoffs.

---

## 13. HOW TO READ MODE B RESULTS

Mode B (CPS or NZS) produces a **transition pathway** where:

- BF-BOF gradually declines (no new investment, monotonic decline)
- Coal-DRI-IF drops to zero by 2030 (cutoff)
- NG-DRI-EAF grows then declines (NZS cutoff 2040)
- H2-DRI-EAF enters from 2030-2035 and grows with learning + green premium
- Scrap-EAF grows with rising scrap availability
- Total system cost is higher than Mode A (reflecting real-world constraints)
- CO₂ emissions decline as cleaner routes replace dirtier ones

The **objective value** represents total discounted system cost in M USD (million US dollars) over the 2024-2070 horizon.

---

## 14. RESOURCE PRICES — EXPLICIT UNIT CONVERSIONS

Every resource price carries explicit conversion metadata (never silently inferred):

| Resource | Source unit | Target unit | Conversion | Factor |
|---|---|---|---|---|
| Iron ore | USD/t | USD/t | multiply | 1.0 |
| Scrap | USD/t | USD/t | multiply | 1.0 |
| Natural gas | USD/MBtu | USD/GJ | divide | 1.055 |
| Electricity | USD/MWh | USD/MWh | multiply | 1.0 |
| Hydrogen | USD/kg | USD/kg | multiply | 1.0 |
| Coking coal | USD/tce | USD/t | multiply | 1.0 |
| Non-coking coal | USD/tce | USD/t | multiply | 1.0 |

The loader converts using ONLY the configured `conversion_factor` and `conversion_operation`. Unit strings are descriptive metadata; conversion is NEVER inferred from them.

---

## 15. THE SOLVER

The model uses **HiGHS** (High-Performance Simplex and Interior Point Solver) through `scipy.optimize.milp`. Even though the interface is MILP, all variables are continuous in the baseline — so it solves a pure LP.

The solver minimizes `c·x` subject to `lb ≤ A·x ≤ ub` and box bounds `var_lb ≤ x ≤ var_ub`.

Status codes: 0 = OPTIMAL, 1 = iteration/time limit, 2 = INFEASIBLE, 3 = UNBOUNDED, 4 = other error.

---

## 16. REPRODUCIBILITY

The model is designed to be **deterministic and reproducible**:

- Same YAML config + same data files → same SHA256 hashes → same result
- Every run produces a `run_manifest.json` with config hash, data hash, solver status, and objective
- **Mode A baseline:** exactly **506,663.08615429624 M USD** every time
- No random seeds, no stochastic elements in the baseline
- Mode B results are also deterministic given the same config (learning loop converges to same solution)

---

## 17. WHAT THE MODEL CANNOT DO

1. **It does not predict the future.** It finds the mathematically cheapest pathway given assumptions.
2. **It does not model geopolitics, trade policy, or social acceptance.**
3. **It does not model spatial distribution** (where plants are located).
4. **It does not model grid reliability** or intermittency of renewables.
5. **It does not model scrap collection logistics** (just total availability via aggregate stock-flow).
6. **M1 electrolyser learning is DEFERRED** — no real electrolyser dataset exists. H2-DRI-EAF learning is modelled exogenously (10%/doubling) but M1's more granular component-level learning is not active.
7. **Route-level existing capacity split is UNRESOLVED** — aggregate 200.333 Mt is known, but the per-route split uses Vol.4-derived estimates with low confidence.
8. **Coal-DRI-EAF charge ratio** has conflicting sources (IBM 0.40 vs CEEW 0.875) — neither frozen.
9. **Scrap intensity** for Scrap-EAF is PROJECT_PROPOSAL (1.08 t/t) — no frozen Indian source.

---

## 18. HOW TO TEACH THIS

**For policy makers:** Focus on Sections 1–3, 9–12, 14. The model finds the cheapest pathway; Mode B shows how carbon pricing, green hydrogen, and policy incentives shape the transition; results reflect data completeness; demand comes from NITI projections.

**For engineers/modelers:** Focus on Sections 4–8, 13–16. The full mathematical formulation, constraint families, provenance gating, learning loops, solver details.

**For data scientists:** Focus on Sections 6–7, 15–17. The data pipeline, provenance system, explainability diagnostics, reproducibility, and limitations.

**For economists:** Focus on Sections 4b, 8–12. The objective function, cost decomposition, why Mode A and Mode B produce different results, green premium, PLI subsidies, and the role of carbon pricing.
