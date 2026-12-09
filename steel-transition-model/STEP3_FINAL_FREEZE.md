# Step 3 Final Freeze

This document summarizes the finalized scientific and mathematical boundary conditions for the demand, population, and scrap modules before proceeding to Step 4.

---

## 1. Classification Registry

### 1.1 Stated Vol. 4 Facts (`[V4]`)
- **Published Anchor Milestones**: Crude steel demand in 2024 ($144.29$ Mt), 2050 ($624.00$ Mt), and 2070 ($821.00$ Mt) for both CPS and NZS scenarios.
- **Population Milestones**: 2020 ($1,347$ million), 2025 ($1,411$ million), 2050 ($1,596$ million), and 2075 ($1,621$ million) in Annexure I.
- **Saturation Limit**: Apparent finished steel consumption per capita saturates around **$450.0$ kg finished steel/capita** (p. 64).
- **H2 Electrolysis Intensity**: $55$ MWh / t $\text{H}_2$ (p. 104).
- **PLF Investment Scaling**: Uniform 80% PLF ($0.80$) for investment capacity scaling (p. 108).

### 1.2 Derived Parameters (`[DERIVED]`)
- **2070 Population**: Interpolated to **$1,616$ million** between the 2050 ($1,596$M) and 2075 ($1,621$M) published milestones. (Never labeled `[V4]`).
- **Crude Steel demand per capita**: Calculated as $\frac{Demand_t}{Population_t}$ ($508.0$ kg crude/capita in 2070).

### 1.3 Project Proposals (`[PROJECT PROPOSAL]`)
- **Yield Conversion Factor**: Any crude-to-finished conversion yield (e.g. $0.88$ or $0.90$) is classified as a **`[PROJECT PROPOSAL / EXTERNAL PENDING]`** parameter, NOT a `[V4]` source fact.
- **Optional Aggregate Scrap Stock**: Initial in-use stock of $1.8$ Gt in 2024 is used **only** as an optional sensitivity check in Mode B, not in core equations.
- **Diagnostic LCOS bounds**: Sanity cost check range set to USD 350 - 950 per tonne.

### 1.4 Unresolved Gaps
- **Crude-to-Finished Yield**: No conversion factor is disclosed in Vol. 4.
- **Existing Asset Vintage Registry**: Unreleased in Vol. 4; details are pending acquisition.
- **Baseline Technology Costs**: CAPEX, FOM, VOM tables are pending acquisition.

---

## 2. Chosen Reconstruction Strategy
To ensure transparency and avoid forcing unverified parameters:
1. **Mode A (Benchmark Consistency Assessment Mode)**: Operates strictly on the published anchor milestones ($Demand_t^{\text{published}}$: **2024, 2050, 2070**).
2. **Mode B (Annual Optimization Engine)**: Uses a continuous annual series $Demand_t^{\text{derived}}$ for $t \in [2024, 2070]$.
3. **Reconstruction Strategy**:
   - The baseline annual demand trajectory $Demand_t^{\text{derived}}$ is constructed using **Piecewise Linear Interpolation** between the three published `[V4]` crude steel production anchors (2024, 2050, 2070). This method requires no yield or saturation assumptions.
   - The S-curve logistic model is kept strictly as an optional **diagnostic simulation** (`[DERIVED_DIAGNOSTIC]`) and requires explicit configuration choice.
