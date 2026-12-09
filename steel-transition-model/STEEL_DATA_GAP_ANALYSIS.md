# Steel Data Gap Analysis

This document identifies the critical data gaps between the NITI Aayog Vol. 4 disclosures and the data required to run the techno-economic optimization engine.

---

## 1. Key Data Gaps and Resolutions

### 1.1 Technology Cost Parameters
- **Data Gap**: NITI Vol. 4 does not disclose the CAPEX, fixed OPEX, or variable OPEX of steel production technologies.
- **Impact**: The optimization objective function requires these costs to solve for the cost-optimal technology pathway.
- **Resolution**: Sourced from external literature:
  - Baseline CAPEX: Sourced from **IEA Iron & Steel Technology Roadmap (2020)** and **CEEW (2023)** reports.
  - FOM and VOM: Sourced from CEEW (2023).
  - Learning Rates ($LR_i$): Treated as unresolved scenario parameters ($LR \in [0\%, 15\%]$).

### 1.2 Asset Registry and Commissioning Vintages
- **Data Gap**: Existing capacity of steel routes is listed, but there is no public registry of existing plant capacities, commissioning years, or remaining technical lifetimes.
- **Impact**: Crucial for tracking retirements and preventing the solver from immediately decommissioning existing integrated mills.
- **Resolution**: Sourced from external industry databases (e.g. Joint Plant Committee (JPC) registry / Ministry of Steel reports). For the baseline model, we assume a representative age distribution based on historical capacity additions from 2000–2023.

### 1.3 Fuel and Resource Cost Trajectories
- **Data Gap**: Forecasted prices for coal, natural gas, grid electricity, and green hydrogen are not specified in Vol. 4.
- **Impact**: Sizing variable operating costs in the objective.
- **Resolution**:
  - Grid Electricity costs: Sourced from NITI Power sector report.
  - Green Hydrogen production costs: Sourced from NITI Vol. 9 and NGHM pilot databases.
  - Coal and Gas: Sourced from international commodity import forecasts (e.g. World Bank / IEA World Energy Outlook).

### 1.4 Steel Scrap Stock-Flow Parameters
- **Data Gap**: Pre-2024 accumulated in-use steel stock and Weibull lifetime distribution parameters for steel products in India are not specified.
- **Impact**: Sizing maximum domestic scrap availability in Mode B.
- **Resolution**:
  - Initial 2024 Stock: Sourced from historical cumulative consumption data (`[PROJECT PROPOSAL]` set to $1.8$ Gt).
  - Weibull Parameters: Sourced from international circular economy literature (Weibull shape $\beta = 2.5$, scale $\eta = 20$ years).
