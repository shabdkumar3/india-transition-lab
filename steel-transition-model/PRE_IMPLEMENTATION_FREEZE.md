# Pre-Implementation Freeze Specification

This document establishes the final scientific and mathematical freeze for the India Steel Transition framework.

---

## A. Frozen Vol. 4 Inputs
The following parameters are extracted directly from the **NITI Aayog Industry Report (Vol. 4)** and are held fixed:
1.  **Macroeconomic Context (Macro Vol. 2 / Vol. 4 Annex I)**:
    - Population: 2020 = 1,347M; 2025 = 1,411M; 2050 = 1,596M; **2075 = 1,621M** (2070 unstated; interpolated to 1,616M `[DERIVED]`).
    - GDP Growth Rate: 2025–2050 = 7.0% (average annual); 2050–2070 = 3.6% (average annual).
2.  **Baseline Steel Demand Anchors**:
    - 2024 = 144.29 Mt.
    - 2050 = 624.00 Mt.
    - 2070 = 821.00 Mt.
    - (Official published anchor milestones; intermediate annual values are absent in Vol. 4 tables).
3.  **Process and Specific Energy Consumption Boundaries**:
    - Specific Energy Consumption (SEC) of BF-BOF = 27.3 GJ / t steel.
    - Specific Energy Consumption (SEC) of Scrap-EAF = 1.4 GJ / t steel.
    - Electrolysis electricity requirement = 55 MWh / t $\text{H}_2$.
4.  **Grid Emission Factors (Vol. 4 Annex III)**:
    - 2020 = 0.713 $\text{kgCO}_2$/kWh; 2025 = 0.710 $\text{kgCO}_2$/kWh.
    - 2050: CPS = 0.328 $\text{kgCO}_2$/kWh; NZS = 0.257 $\text{kgCO}_2$/kWh.
    - 2070: CPS = 0.067 $\text{kgCO}_2$/kWh; NZS = 0.000 $\text{kgCO}_2$/kWh.
5.  **Benchmark Scrap Share Trajectory**:
    - CPS (All years) = 20% scrap share.
    - NZS: 2025 = 20%; 2050 = 30%; 2070 = 40%.
6.  **Benchmark Hydrogen Consumption Trajectory (Steel route)**:
    - CPS: 2050 = 2.0 Mt; 2070 = 13.3 Mt.
    - NZS: 2050 = 13.0 Mt; 2070 = 28.2 Mt.

---

## B. Vol. 4 Benchmark Outputs
The following published results represent comparison benchmarks. They are **never** used as unstated inputs to force optimization outcomes:
1.  **Technology Pathway Shares (2070)**:
    - CPS: 50% BF-BOF, 25% H2-DRI-EAF, 7% NG-DRI-EAF, 18% Scrap-EAF.
    - NZS: 10% BF-BOF (with CCS), 50% H2-DRI-EAF, 40% Scrap-EAF.
2.  **Industry-Wide Investment Needs (2026-2070)**:
    - CPS = USD 3.42 trillion (Vol. 9 detailed reports; Vol. 4 E1 summary reports USD 4.5T).
    - NZS = USD 6.11 trillion (Vol. 9 p. 62) / USD 6.1T (Vol. 4 summary).
    - *Constraint*: These are industry-wide, not steel-only, and are used for macro comparison.
3.  **CO2 Emission Reductions (Steel)**:
    - CPS: 44% intensity reduction in 2050, 62% in 2070.
    - NZS: 74% intensity reduction in 2050, 95% in 2070 (over 2.54 $\text{tCO}_2$/t crude steel baseline).

---

## C. Model Formulation Mechanics
Our implementation uses a **multi-period MILP formulation inspired by the TIMES modelling structure**:
1.  **Objective Function**: Multi-period minimization of discounted total system cost using discount factor $\frac{1}{(1+d)^{t-t_0}}$.
2.  **Vintaging and Technical Lifetimes**: New capacity additions ($NCAP_{i,\tau}$) remain active in the system for exactly $Life_i$ years before retirement.
3.  **Capacity-to-Activity Bounds**: Production ($ACT_{i,t}$) is bounded by installed capacity ($CAP_{i,t}$) and physical route availability factors ($AvailabilityFactor_i$).
4.  **Commodity Balance**: Total commodity supply (production + imports) must equal total demand (consumption + exports) in each period.

---

## D. External Data Required (Pending Acquisition)
The following parameters are missing in Vol. 4 and are classified as `[EXTERNAL - PENDING ACQUISITION]` until the files are acquired and placed in `data/external/`:
1.  **Route CAPEX/OPEX**: Target source: IEA Iron & Steel Roadmap (2020) and CEEW (2023).
2.  **Historical Steel Production Cohorts (1990-2023)**: Target source: Joint Plant Committee (JPC) registers / World Steel Association.
3.  **Product EOL Lifetime Distribution**: Target source: Weibull parameters from circular economy literature ($\eta = 20$ years, $\beta = 2.5$).
4.  **Fuel Input Costs**: Target source: Commodity price curves from World Bank and IEA forecasts.
5.  **Asset Vintages**: Target source: Plant-level commissioning data.
6.  **Crude-to-Finished Yield**: Target source: Domestic metallurgical yield statistics.

---

## E. Derived Quantities
The following variables are calculated deterministically:
1.  **2070 Population**: Interpolated to 1,616 million between 2050 (1,596M) and 2075 (1,621M).
2.  **Route-wise Resource Consumption**: $RES_{r,t} = \sum_i ACT_{i,t} \cdot ResourceIntensity_{i,r,t}$.
3.  **CO2 Emissions**: Combustion and process emissions derived from activity and technology emission factors.

---

## F. Project Proposals
The following parameters are explicit design proposals for Mode B and are kept separate from baseline Mode A facts:
1.  **Levelized Cost of Steel (LCOS) Sanity Bounds**: Diagnostic check range set to USD 350 – 950 per tonne.
2.  **Outer Sequential Iteration**: Proposed iterative scheme to solve the non-linear learning problem in a linear solver.
3.  **Annual Demand Series Construction**: Annual series for Mode B constructed via explicit scenario configuration selection (Piecewise Linear or S-Curve Logistic).

---

## G. ML Candidates
All ML targets are currently **DEFERRED** until the external data acquisition and audit are completed:
1.  CAPEX Learning Rate ($LR_i$): **DEFER**.
2.  Technology Diffusion Growth Limits ($\gamma_i$): **DEFER**.

---

## H. Unknown Parameters
The following required parameters are currently marked **UNKNOWN** and replaced with parametric sensitivity analysis in Mode B:
- Technology-wise variable O&M ($VOM_i$) for emerging routes.
- Future hydrogen transport/distribution cost curves.

---

## I. Final Mode A Definition (Benchmark Consistency Assessment Mode)
- **Steel Demand**: Operates on published Vol. 4 anchor points (**2024, 2050, 2070**).
- **Circularity**: Scrap share constrained to published Vol. 4 values.
- **System Constraints**: S-curve calibration and dynamic scrap stock-flow are inactive.
- **PLF**: Uniform 80% PLF applied to capacity-to-cost scaling.
- **Diagnostic Slack**: Deviation from benchmark shares calculated via:
  \[
  \frac{ACT_{i,t}}{Demand_t} + Shortfall_{i,t} - Overshoot_{i,t} = BenchmarkShareVol4_{i,t}
  \]
  with objective penalty $Pen \cdot (Shortfall_{i,t} + Overshoot_{i,t})$.

---

## J. Final Mode B Definition (Enriched Feasibility Model)
- **Annual Demand Series**: Multi-period annual optimization consumes an annual series $Demand_t$ constructed via explicit configuration choice (Piecewise Linear or Logistic S-Curve).
- **Dynamic Scrap Cohort Stock-Flow**: Scrap consumption is constrained by EOL scrap generation derived purely from historical (1990–2023) and post-2024 production cohorts.
- **Endogenous Learning**: CAPEX declines dynamically based on cumulative capacity using Outer Sequential Iteration.
- **Hydrogen System**: Steel-specific hydrogen allocation and electricity for steel hydrogen are modeled explicitly.
- **Availability Factors**: Physical availability factors ($AvailabilityFactor_i$) are separated from investment cost PLF scaling.
- **Uncertainty**: Parametric sensitivity sweeps for discount rate ($d \in [5\%, 12\%]$) and learning rates.

---

## K. Final Equations & Decision Variables

### Decision Variables
- $ACT_{i,t} \geq 0$ (Production), $CAP_{i,t} \geq 0$ (Capacity), $NCAP_{i,t} \geq 0$ (New capacity), $RCAP_{i,t} \geq 0$ (Retirement).
- $H2Steel_t \geq 0$ (Steel H2 demand), $H2AllocatedToSteel_t \geq 0$ (Allocated H2), $RES_{r,t} \geq 0$ (Resource purchases).
- $Shortfall_{i,t} \geq 0, \ Overshoot_{i,t} \geq 0$ (Diagnostic slacks).

### Objective Function
\[
\min \sum_{t \in T} \frac{1}{(1+d)^{t-2024}} \cdot \left[ \sum_{i \in I} \left( NCAP_{i,t} \cdot CAPEX_{i,t} + CAP_{i,t} \cdot FOM_i + ACT_{i,t} \cdot VOM_i \right) + \sum_{r \in R} RES_{r,t} \cdot ResCost_{r,t} + \text{Penalties}_t \right]
\]

### Constraints

#### 1. Demand Satisfaction
\[
\sum_{i \in I} ACT_{i,t} = Demand_t \quad \forall t \in T
\]

#### 2. Capacity & Availability bounds
\[
ACT_{i,t} \leq AvailabilityFactor_i \cdot CAP_{i,t} \quad \forall i \in I, \ t \in T
\]

#### 3. Capacity Evolution
\[
CAP_{i,t} = CAP_{i,t-1} + NCAP_{i,t} - RCAP_{i,t} \quad \forall i \in I, \ t \in T
\]
Where:
\[
RCAP_{i,t} = NCAP_{i,t-Life_i} \quad \text{for } t > 2024 + Life_i
\]

#### 4. Resource Consumption
\[
RES_{r,t} = \sum_{i \in I} ACT_{i,t} \cdot ResourceIntensity_{i,r,t} \quad \forall r \in R, \ t \in T
\]

#### 5. Steel Hydrogen System Scope
\[
H2Steel_t = \sum_{i \in I} ACT_{i,t} \cdot ResourceIntensity_{i,\text{H}_2,t}
\]
\[
H2Steel_t \leq H2AllocatedToSteel_t \leq H2NationalSupply_t
\]
Electrolysis load for steel hydrogen:
\[
Elec_{H2,steel,t} = H2AllocatedToSteel_t \cdot 55 \text{ MWh/t}
\]

#### 6. Dynamic Scrap Cohort Accounting (Mode B Only)
\[
EOLScrapGen_t = \sum_{\tau = 1990}^{2023} Production_{\text{hist}}(\tau) \cdot \omega(t - \tau) + \sum_{\tau = 2024}^{t-1} \left(\sum_{i \in I} ACT_{i,\tau}\right) \cdot \omega(t - \tau)
\]
\[
UsableDomesticScrap_t = EOLScrapGen_t \cdot CollectionRate_t \cdot ProcessingYield_t
\]
\[
RES_{\text{scrap},t} \leq UsableDomesticScrap_t + ScrapImports_t
\]
