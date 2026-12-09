# Machine Learning Candidates Analysis

This document evaluates the suitability of using Machine Learning (ML) to estimate missing parameters in the steel sector transition model.

---

## 1. ML Candidate Evaluation Register

| Parameter | External Data | Historical Data | ML Justified? | Direct Derivation? | Identifiable? | ML Candidate | Audit Rationale & Resolution |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Emerging Tech CAPEX** | Yes | No | No | No | Yes | **NO** | Emerging technologies lack historical cost data. ML is not justified; use external database projections (e.g. IEA, CEEW). |
| **Learning Rates ($LR_i$)** | Yes | Yes | Yes | No | Yes | **DEFER** | Suitable for regression on historical proxy clean energy technologies (e.g., electrolysers, solar PV) but deferred until the external data audit is complete. |
| **Diffusion Growth Limits ($\gamma_i$)** | Yes | Yes | Yes | No | Yes | **DEFER** | Suitable for fitting Bass diffusion curves on historical Indian steel route additions (EAF, IF), but deferred until the historical database is fully integrated. |
| **Resource Price Trajectories**| Yes | Yes | No | No | Yes | **NO** | Commodity price forecasting via ML has very low out-of-sample accuracy. Treat as parametric scenario variables. |
| **Scrap Collection Rates** | Yes | Yes | No | No | Yes | **NO** | Highly policy-dependent. Treat as parametric scenario variables to avoid false precision. |
| **Asset Age Distribution** | Yes | Yes | No | No | Yes | **NO** | Sourced directly from JPC registers or approximated using historical capacity data. |
| **Specific Energy Consumption**| Yes | Yes | No | No | Yes | **NO** | Defined by thermodynamic bounds and technology card constants. |
| **Emission Factors** | Yes | Yes | No | No | Yes | **NO** | Governed strictly by chemical stoichiometry and IPCC guidelines. |

---

## 2. Double-Counting Audits & Causal Duplications

To ensure model integrity, we audit and enforce the following boundaries:

### 2.1 Technology Cost Updates
- **Causal Loop**: Future CAPEX is computed dynamically as a function of cumulative capacity (endogenous learning). 
- **Double Counting Rule**: If endogenous learning is active, the base CAPEX trajectory must be flat ($CAPEX_{i,0}$). Applying both an exogenous decreasing cost curve *and* endogenous learning to the same parameter is prohibited.

### 2.2 Scrap Trajectories
- **Double Counting Rule**: In Mode A, scrap utilization is strictly fixed to Vol. 4 benchmark shares (e.g., 20% in CPS). In Mode B, the dynamic stock-flow model calculates physical scrap availability based on product lifetimes, and the benchmark shares serve purely as diagnostic comparators. They are never active simultaneously.

### 2.3 Hydrogen Systems
- **Double Counting Rule**: The steel route H2 demand is calculated from H2-DRI-EAF activity. The national hydrogen supply ($H2Supply_t$) is a shared resource. The steel model calculates the power requirements of electrolysis based *only* on the hydrogen supply allocated to the steel sector.
