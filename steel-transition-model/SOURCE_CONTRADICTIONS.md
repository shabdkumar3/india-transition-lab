# Source Contradictions

This document records the conflicts and discrepancies identified across different volumes of the NITI Aayog source corpus.

---

## 1. Discrepancy Log

### 1.1 Industry Sector CPS Transition Investment Costs
- **Discrepancy**: 
  - **NITI Vol. 4 Table E1 (Industry Report)**: Lists cumulative industry transition investment needs (2026-2070) under the Current Policy Scenario (CPS) as **USD 4.5 trillion**.
  - **NITI Vol. 9 (Financing Needs, Page 62, Figure 4.2)**: Lists cumulative industry transition investment needs under CPS as **USD 3.42 trillion**.
- **Implication**: There is a USD 1.08 trillion document contradiction.
- **Analysis**: Vol. 9 page 62 Figure 4.2 presents a detailed sector-wise breakdown (Power = USD 7.79T, Transport = USD 3.44T, Industry = USD 3.42T, Total = USD 14.66T). The USD 4.5 trillion value listed in Vol. 4's Table E1 is likely a copy-paste error from the incremental Power sector financing needs (which is USD 4.54T in Vol. 9).
- **Resolution**: Use the Vol. 9 detailed values (USD 3.42T for CPS, USD 6.11T for NZS) in our source reference, but explicitly note that these are **industry-wide** aggregates and must not be used as steel-only validation targets.

### 1.2 Grid Decarbonization vs. Grid Emission Factors
- **Discrepancy**:
  - **NITI Vol. 4 Annexure III (Industry Report)**: Lists grid emission factors of 0.328 $\text{kgCO}_2$/kWh (CPS 2050) and 0.257 (NZS 2050).
  - **NITI Power Sector Report**: Suggests faster rates of renewable energy penetration that would result in lower grid emission factors by 2050.
- **Implication**: The emission footprints of grid-electrified steel processes (e.g. Scrap-EAF) will differ depending on which report is used.
- **Resolution**: To maintain Vol. 4 boundary consistency, **Grid emission factor values must follow Vol. 4 Annexure III strictly**. Cross-volume discrepancies from the Power report are modeled as alternative scenario runs in Mode B.

### 1.3 Optimization Discount Rate
- **Discrepancy**:
  - **TIMES Model Documentation**: Formulates multi-period capacity expansions using discounted system cost with a general parameter $d$.
  - **NITI Reports**: Disclose financing costs (e.g. 9-11% debt interest rates in Vol. 9), but do not disclose the social discount rate $d$ used in the TIMES optimization engine.
- **Resolution**: The discount rate remains unresolved. It must be treated as a parametric scenario variable ($d \in [5\%, 12\%]$, base $8\%$).
