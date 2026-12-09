# Final Demand Data Audit & Resolution Report

This document presents the final scientific and mathematical audit of crude steel demand, population trajectories, saturation parameters, and annual time-series construction rules for the India Steel Transition Model.

---

## 1. Executive Summary of Audit Findings

| Parameter / Question | Source Reality | Provenance | Audit Resolution & Action |
| :--- | :--- | :--- | :--- |
| **Demand Anchors** | 2024 = 144.29 Mt, 2050 = 624 Mt, 2070 = 821 Mt | `[V4]` | **Verified**: Stated in Vol. 4 p. 63 Table 3.1 & p. 64. |
| **Population Trajectory** | 2020=1347M, 2025=1411M, 2050=1596M, **2075=1621M** | `[V4]` | **Corrected**: 1,621M is the **2075** population in Vol. 4 Annexure I, NOT 2070. 2070 population is unstated (interpolated to 1,616M). |
| **450 kg/Capita Saturation** | Assumed saturation limit in Vol. 4 p. 64 | `[V4]` | **Verified**: Refers to **apparent finished steel consumption per capita**, not crude steel production. |
| **Crude-to-Finished Yield** | Not stated anywhere in Vol. 4 | `[PROJECT PROPOSAL / EXTERNAL PENDING]` | **Source-Data Gap**: No conversion factor is disclosed in Vol. 4. |
| **Annual Intermediate Demand**| Absent in text and tables | `[UNKNOWN]` | **Resolved**: No official annual demand file exists. Intermediate annual data is absent in Vol. 4. |
| **Baseline Loader Policy** | Loads only non-interpolated `[V4]` anchors | `[V4]` | **Enforced**: Baseline loader returns only raw anchors (2024, 2050, 2070). Does not claim annual series is reported. |

---

## 2. Detailed Audit Analysis

### 2.1 Population Year Alignment (Issue 2)
- **Source Fact**: NITI Vol. 4 Annexure I (p. 152) explicitly specifies:
  - 2020 = 1,347 million
  - 2025 = 1,411 million
  - 2050 = 1,596 million
  - **2075 = 1,621 million**
- **Correction**: 1,621 million is held strictly as the **2075** population. The 2070 population is unstated in Vol. 4 Annexure I. If required for per-capita calculations, 2070 population is estimated via linear interpolation between 2050 and 2075 as **1,616 million** (`[DERIVED]`).

### 2.2 Finished Steel vs. Crude Steel Saturation & Yield Provenance (Issues 1 & 3)
- **Source Fact 1**: Vol. 4 p. 64 states an assumed saturation of **around 450 kg/capita** (apparent finished steel consumption).
- **Source Fact 2**: Vol. 4 p. 63 projects 2070 crude steel production of **821 Mt**.
- **Derived Crude Per Capita**: $\frac{821 \text{ Mt}}{1.616 \text{ B pop (2070)}} = 508.0 \text{ kg crude steel / capita}$.
- **Crude-to-Finished Yield**: This parameter is **not disclosed** in the Vol. 4 report.
- **Scientific Resolution**: We do **not** claim the Vol. 4 demand pathway is "100% mathematically proven" or consistent. We treat the lack of a yield factor as a source-data gap. A yield factor parameter is classified as a configurable **`[PROJECT PROPOSAL]`** parameter (defaulting to null, or sensitivity-tested in Mode B), and never enters the baseline model as a source fact.

### 2.3 Annual Demand Trajectory Resolution (Issue 4)
- **Mode A (Benchmark Consistency Assessment Mode)**: Operates strictly on the published anchor milestones ($Demand_t^{\text{published}}$: **2024, 2050, 2070**).
- **Mode B (Annual Optimization Engine)**: Multi-period optimization requires a continuous annual series $Demand_t^{\text{derived}}$ for $t \in [2024, 2070]$.
- **Baseline Reconstruction Strategy**:
  - The baseline annual demand trajectory $Demand_t^{\text{derived}}$ is constructed using **Piecewise Linear Interpolation** between the three published `[V4]` crude steel production anchors (2024, 2050, 2070). This method requires no yield or saturation assumptions.
  - Reconstructing via the S-curve logistic model is kept strictly as an optional **diagnostic simulation** (`[DERIVED_DIAGNOSTIC]`) and requires explicit configuration choice.

---

## 3. What Can and Cannot Be Used in the Optimizer

### 3.1 What CAN Be Used
- Published anchor points (**144.29 Mt in 2024, 624.00 Mt in 2050, 821.00 Mt in 2070**) as hard baseline constraints for those specific milestone years `[V4]`.
- Piecewise linearly interpolated annual demand series in Mode B `[DERIVED]`.

### 3.2 What CANNOT Be Used
- Claims that an official annual demand file exists in Vol. 4.
- Claims that any crude-to-finished yield is a Vol. 4 source fact.
- Replacing the source-reported 450 kg/capita saturation limit with 550 kg/capita as a `[V4]` parameter.
- Silent interpolation inside the baseline `DemandLoader`.
- Using arbitrary yield factors to force logit equation convergence in the baseline.
