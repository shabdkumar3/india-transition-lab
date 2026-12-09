# Source Register

This file logs and classifies the source corpus used for the Indian Steel Transition model. All documents are stored in `D:\niti\`.

## 1. Source Provenance Hierarchy
- **LEVEL 1**: Original NITI Aayog Reports (Primary source: Sectoral Insights - Industry Vol. 4).
- **LEVEL 2**: Official TIMES Documentation (Parts I, II, III).
- **LEVEL 3**: Authoritative sources explicitly cited by NITI (e.g. WSA, IEA, BEE, CEEW).
- **LEVEL 4**: External technical/economic datasets with explicit citation.
- **LEVEL 5**: Machine Learning (ML) parameter estimation for genuinely missing dynamic parameters.

---

## 2. Source Corpus Registry Table

| Document Name | File Size (Bytes) | Source Level | Primary Relevance to Steel Model | Disclosed Sections / Page Reference |
| :--- | :--- | :--- | :--- | :--- |
| `Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Sectoral-Insights-Industry (1).pdf` | 2,801,199 | **LEVEL 1 (Primary)** | Steel demand targets, technology routes, SEC values, scrap shares, green hydrogen allocations, and investment totals. | Chapter 2 (p. 12–19), Chapter 3 (p. 63–69, 104–108), Annexures I, II, III, IV, VI, VII |
| `Documentation_for_the_TIMES_Model-Part-I` | 595,866 | **LEVEL 2 (Methodology)**| TIMES structure: objective function formulation, time slices, commodity flows. | Full Document |
| `Documentation_for_the_TIMES_Model-Part-II` | 1,739,614 | **LEVEL 2 (Methodology)**| Mathematical equations, bounds, variables, dual formulations. | Full Document |
| `Documentation_for_the_TIMES_Model-Part-III` | 599,745 | **LEVEL 2 (Methodology)**| Parameter attributes, user definitions, setup rules. | Full Document |
| `Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Financing-Needs-Vol9_0.pdf` | 2,687,966 | **LEVEL 1 (Cross-Sector)**| Industry sector total transition investment costs (USD 6.11 trillion under NZS, USD 3.42 trillion under CPS). | Page 20, 61, 62, Figure 4.2, Table 4.1 |
| `Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Macroeconomic-Implications-Vol2.pdf` | 5,795,008 | **LEVEL 1 (Macro)** | GDP growth (7% to 2050, 3.6% to 2070) and population forecasts (1596M by 2050). | Annexure I (p. 124) |
| `Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Sectoral-Insights-Power.pdf` | 3,979,335 | **LEVEL 1 (Cross-Sector)**| Grid emission intensity factors (reproduced in Annexure III). | Annexure III (p. 126) |

---

## 3. Disclosed vs. Undisclosed Parameter Audit

### Verified Disclosures in Vol. 4 & Vol. 9:
- **Electrolysis Power Requirement**: **55 MWh / t $\text{H}_2$** (Directly stated in Vol. 4 p. 104).
- **PLF**: **80% uniform PLF** (Stated in Vol. 4 p. 108 as a modeling limitation for investment calculations).
- **Industry Sector Investment (2026-2070)**: 
  - Net Zero Scenario: **USD 6.11 trillion** (Vol. 9 p. 62, Figure 4.2) / **USD 6.1 trillion** (Vol. 4 Table E1).
  - Current Policy Scenario: **USD 3.42 trillion** (Vol. 9 p. 62, Figure 4.2) / **USD 4.5 trillion** (Vol. 4 Table E1).
  - *Audit Finding*: The USD 3.42T vs. USD 4.5T discrepancy is an inconsistency between the Industry report summary and the Financing Needs report. These are **industry-wide** values (covering all nine industrial sub-sectors) and are not steel-only. They cannot be used as direct steel-only validation targets.
- **Crude Steel Demand Target**: 144.29 Mt (2024), 624 Mt (2050), 821 Mt (2070).

### Missing / Undisclosed:
- Technology CAPEX and OPEX values.
- Internal VEDA input files and model equations.
- Asset age distribution of existing steel plants.
- Social discount rate used in the TIMES optimization engine.
- Endogenous technological learning rates.
