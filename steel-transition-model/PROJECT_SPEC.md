# India Steel Transition Model - Project Specification

## 1. Project Background and Objective
This project establishes a research-grade computational framework for optimizing and analyzing India's steel-sector transition to Net Zero by 2070, aligned with the **NITI Aayog Viksit Bharat and Net Zero Scenarios**. 

The primary objective is to maintain the validated macroeconomic and demand boundaries defined in **NITI Aayog Industry Report (Vol. 4)**, while upgrading the underlying computational engine to evaluate the feasibility, costs, energy requirements, and infrastructure bottlenecks of the transition.

Specifically, the model evaluates and compares:
1. **Vol. 4 Benchmark Pathway (Benchmark Reconstruction & Consistency Assessment)**: Evaluating published NITI Vol. 4 technology shares and outputs against underlying physical and economic assumptions. (Note: Because the internal VEDA/TIMES model database is not publicly disclosed, this mode performs a consistency assessment rather than exact database replication).
2. **Enriched Optimization Engine**: A multi-period, bottom-up techno-economic optimization framework based on Mixed-Integer Linear Programming (MILP) with physical scrap stock-flow circularity, endogenous technological learning, and resource-infrastructure constraints.

---

## 2. Core Scenarios
The framework supports the two primary scenarios defined by NITI Aayog:
- **Current Policy Scenario (CPS)**: Continuation of existing trends, moderate energy efficiency gains, slow commercialization of green hydrogen (from 2035, scaling after 2045), and dominance of coal-based blast furnaces.
- **Net Zero Scenario (NZS)**: Decarbonization pathway targeting net-zero emissions in industry by 2070, rapid green hydrogen integration (commercialization from 2030, scaling in 2040s), high scrap usage, and retirement/CCUS-retrofitting of blast furnaces.

---

## 3. Dual-Mode Operational Design

### Mode A: Benchmark Reconstruction & Consistency Assessment
* **Goal**: Reconstruct the published NITI Vol. 4 benchmark outcomes and assess internal physical and economic consistency.
* **Steel Demand**: Operates strictly on the published crude steel demand anchor points (**2024: 144.29 Mt, 2050: 624.00 Mt, 2070: 821.00 Mt**).
* **Constraints**: Diagnostic slack variables measure the shortfall or overshoot required when published benchmark shares are evaluated against explicit physical boundaries.
* **Separation Rule**: Published benchmark outputs (e.g. 50% H2-DRI share in 2070) are NEVER used as unstated inputs to force the solution.
* **Scrap Treatment**: Scrap share is strictly constrained to the published Vol. 4 trajectory (20% in CPS; rises to 30% in 2050 and 40% in 2070 in NZS).
* **PLF Treatment**: A uniform 80% PLF is applied to scale capacity to production, matching Vol. 4's investment estimation rules.
* **Mode Boundary**: Dynamic scrap and endogenous learning are inactive in Mode A.

### Mode B: Enriched Physical-Feasibility Experiment
* **Goal**: Solve for cost-optimal steel production pathways under explicit physical and economic constraints.
* **Steel Demand**: Uses a continuous annual trajectory constructed using **Piecewise Linear Interpolation** (baseline) between published crude steel anchors, or S-curve logistic projection (optional diagnostic simulation). S-curve uses finished steel saturation $S_o = 450.0$ kg/capita and a yield conversion factor parameter classified as `[PROJECT PROPOSAL / EXTERNAL PENDING]`.
* **Mechanics**:
  - **Dynamic Stock-Flow Scrap Circularity**: Scrap availability is calculated endogenously from historical steel accumulation (1990–2023 cohorts plus post-2024 cohorts). The $1.8$ Gt aggregate initial stock is utilized strictly as an optional sensitivity check.
  - **Endogenous Technological Learning**: CAPEX declines dynamically as a function of cumulative capacity additions (using an outer sequential iteration method to maintain model linearity).
  - **Resource & Infrastructure Bounds**: Explicit boundaries on green hydrogen production, grid power availability, and coking coal imports.
  - **Scenario-Based Parametric Analysis**: Variables such as discount rate ($d \in [5\%, 12\%]$) and learning rates are treated as parametric scenario variables rather than fixed single values.
  - **PLF separation**: Physical availability factors (e.g., 90% for BF-BOF, 92% for EAF) are separated from the investment cost scaling factors (80%).

---

## 4. Steel Technology Scope
The model represents the six primary steel production routes active in India:
1. **Blast Furnace - Basic Oxygen Furnace (BF-BOF)**: Integrated route, coal-intensive, carbon-intensive.
2. **Coal-Direct Reduced Iron - Electric Arc Furnace (Coal-DRI-EAF)**: Secondary route, non-coking coal as reductant.
3. **Coal-Direct Reduced Iron - Induction Furnace (Coal-DRI-IF)**: Highly prevalent in India's secondary sector, low scrap, high coal.
4. **Natural Gas-Direct Reduced Iron - Electric Arc Furnace (NG-DRI-EAF)**: Transition route using natural gas/syngas.
5. **Hydrogen-Direct Reduced Iron - Electric Arc Furnace (H2-DRI-EAF)**: Zero-carbon route, electricity and green hydrogen intensive.
6. **Scrap - Electric Arc Furnace (Scrap-EAF)**: Circular economy route, highly efficient but raw-material constrained.

---

## 5. Major Outputs and Metrics
For each year $t \in [2024, 2070]$ and scenario $s \in \{\text{CPS}, \text{NZS}\}$:
- **Technology Mix**: Capacity (Mt), production (Mt), new additions, retirements, and market shares.
- **Energy Mix**: Electricity (Mtoe), hydrogen (Mt/Mtoe), coal (Mtoe), gas (Mtoe), and Specific Energy Consumption ($EnergySEC_{i,t}$, GJ/t).
- **Emissions Profile**: Process emissions (IPPU, $\text{MtCO}_2$), combustion emissions ($\text{MtCO}_2$), and CCUS capture rate ($\text{MtCO}_2$).
- **Resource Inputs**: Scrap use, iron ore, grid electricity demand, hydrogen demand.
- **Economics**: Total investment (USD), annualized CAPEX, OPEX, fuel/resource costs, and **Levelized Cost of Steel (LCOS, USD/t)**.
- **Benchmark Slack**: Deviations (shortfalls, overshoots) between optimization outputs and Vol. 4 results.
