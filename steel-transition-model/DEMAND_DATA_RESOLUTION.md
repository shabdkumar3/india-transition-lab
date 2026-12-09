# Vol. 4 Steel Demand Ingestion and Data Resolution

This document presents the detailed findings and methodology for digesting NITI Aayog's Vol. 4 crude steel demand trajectory.

---

## 1. Verified Anchor Points
- **2024 (Baseline)**: **$144.29$ Mt** (Vol. 4 p. 64).
- **2050 (Milestone)**: **$624.00$ Mt** (Vol. 4 p. 63 Table 3.1 & p. 64).
- **2070 (Milestone)**: **$821.00$ Mt** (Vol. 4 p. 63 Table 3.1 & p. 64).

*Note: The CPS and NZS pathways share the exact same demand trajectory.*

---

## 2. Crude-to-Finished Yield Data Gap
- **Source Fact**: Vol. 4 p. 64 cites "saturation around 450 kg/capita". This refers to apparent **finished steel consumption** per capita.
- **Crude Steel Projections**: The production target in 2070 is 821 Mt of **crude steel**.
- **Population Projection**: 2075 population is 1,621 million. 2070 population is interpolated to 1,616 million.
- **The Gap**: The crude-to-finished yield factor is **not disclosed** in the Vol. 4 report.
- **Classification**: Any yield factor (e.g. 0.88 or 0.90) is classified as a **`[PROJECT PROPOSAL / EXTERNAL PENDING]`** parameter, NOT a `[V4]` source fact.
- **Limitation**: If we compare crude steel production per capita ($508.0$ kg/capita in 2070) directly with 450 kg/capita finished steel saturation, the logistic logit term $\ln(S_t / (S_o - S_t))$ cannot be evaluated without an explicit conversion factor. Using an arbitrary yield factor merely to make the equation evaluate is scientifically invalid.

---

## 3. Annual demand trajectory reconstruction
To ensure transparency and avoid forcing unverified parameters:
1. **Mode A (Benchmark Consistency Assessment Mode)**: Operates strictly on the published anchor milestones ($Demand_t^{\text{published}}$: **2024, 2050, 2070**).
2. **Mode B (Annual Optimization Engine)**: Uses a continuous annual series $Demand_t^{\text{derived}}$ for $t \in [2024, 2070]$.
3. **Reconstruction Strategy**:
   - The baseline annual demand trajectory $Demand_t^{\text{derived}}$ is constructed using **Piecewise Linear Interpolation** between the three published `[V4]` crude steel production anchors (2024, 2050, 2070). This method requires no yield or saturation assumptions.
   - The S-curve logistic model is kept strictly as an optional **diagnostic simulation** (`[DERIVED_DIAGNOSTIC]`) and requires explicit configuration choice.
