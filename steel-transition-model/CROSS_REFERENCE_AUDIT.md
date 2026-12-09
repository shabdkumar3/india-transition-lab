# Cross-Reference Audit Report

This report presents the independent cross-reference audit of all modeling parameters and assumptions against the NITI Aayog source corpus and TIMES documentation.

---

## 1. Parameters & Assumptions Cross-Reference Register

| Parameter | Specification Value | Primary Source | Cross-Ref Source | Page / Section | Agreement / Contradiction / Missing | Recommended Class | Recommended Action |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **H2 Electrolysis Intensity** | 55 MWh / t $\text{H}_2$ | Vol. 4 | Vol. 9 / NGHM | Vol. 4 p. 104 | **Agreement**: Directly stated in Vol. 4 p. 104 and Vol. 9. | `[V4]` | **Retain**: Keep as primary boundary condition. |
| **Uniform Plant Load Factor** | 80% | Vol. 4 | Vol. 9 / TIMES | Vol. 4 p. 108 | **Agreement**: Defined as investment capacity scaling assumption, not a physical production limit. | `[V4]` (Mode A) / `[PROJECT PROPOSAL]` (Mode B) | **Modify**: Separate physical availability from investment cost scaling factor. |
| **Industry Investment (CPS)**| USD 4.5T / 3.42T | Vol. 4 (Summary) | Vol. 9 (Details) | Vol. 9 p. 62 | **Contradiction**: Table E1 in Vol. 4 lists USD 4.5T. Vol. 9 Fig 4.2 lists USD 3.42T. Industry-wide, not steel-only. | `[UNRESOLVED]` / `[EXTERNAL]` | **Flag**: Log as "Cross-volume discrepancy" and do not use as steel validation target. |
| **Industry Investment (NZS)**| USD 6.1T / 6.11T | Vol. 4 (Summary) | Vol. 9 (Details) | Vol. 9 p. 62 | **Agreement**: Table E1 lists USD 6.1T. Vol. 9 lists USD 6.11T. Industry-wide, not steel-only. | `[V4]` / `[EXTERNAL]` | **Flag**: Document as industry-wide target, not steel-only validation. |
| **Grid Emission Factor (2025)**| 0.710 $\text{kgCO}_2$/kWh | Vol. 4 | Vol. 2 / Power | Vol. 4 Annex III | **Agreement**: Sourced from Vol. 4 Annex III and Power report. | `[V4]` | **Retain**: Keep as baseline emission factor. |
| **Grid Emission Factor (2070)**| 0.000 $\text{kgCO}_2$/kWh | Vol. 4 | Vol. 2 / Power | Vol. 4 Annex III | **Agreement**: NZS assumes zero grid emissions in 2070. | `[V4]` | **Retain**: Keep as baseline NZS boundary. |
| **Social Discount Rate ($d$)**| 8% | Project Spec | TIMES Doc / Vol. 9 | TIMES Part II | **Missing Evidence**: TIMES defines the discount formula but NITI does not specify the exact rate for steel runs. | `[UNRESOLVED]` / `[PROJECT PROPOSAL]` | **Modify**: Treat $d$ as parametric scenario variable ($d \in [5\%, 12\%]$). |
| **Pre-2024 Steel Stock** | 1.8 Gt | Project Spec | Industry Vol. 4 | - | **Missing Evidence**: Not specified in NITI reports. | `[PROJECT PROPOSAL]` | **Retain as Proposal**: Keep as Mode B stock-flow option. Do not place in Mode A baseline. |
| **Historical Growth Rate** | 6.5% | Project Spec | Industry Vol. 4 | - | **Missing Evidence**: Not specified in NITI reports. | `[PROJECT PROPOSAL]` | **Retain as Proposal**: Keep as Mode B stock-flow parameter. |
| **Technology CAPEX / OPEX** | USD 850/t (H2-DRI) | Project Spec | Industry Vol. 4 | - | **Missing Evidence**: Vol. 4 does not disclose technology cost details. | `[EXTERNAL]` / `[UNKNOWN]` | **Modify**: Reclassify as `[EXTERNAL]` requiring explicit citation or mark as `[UNKNOWN]`. |
| **Endogenous Learning Rate** | 10% - 15% | Project Spec | TIMES Doc / Vol. 4 | - | **Missing Evidence**: Not specified in Vol. 4. TIMES has endogenous learning extensions but no fixed parameters. | `[PROJECT PROPOSAL]` | **Modify**: Treat learning rate as an unresolved parametric scenario variable. |

---

## 2. Cross-Volume Discrepancy Log

### 2.1 Industry Sector CPS Transition Investment Costs
- **Discrepancy**: Vol. 4 Table E1 states a cumulative Industry investment requirement of **USD 4.5 trillion** under the Current Policy Scenario (2026-2070). However, the Financing Needs report (Vol. 9, Page 62, Figure 4.2) states the cumulative Industry investment requirement is **USD 3.42 trillion**.
- **Implication**: There is a USD 1.08 trillion document inconsistency. These values are **industry-wide** aggregates covering all industrial sub-sectors (cement, steel, chemicals, refining, textiles, paper, etc.) and must not be used as steel-only validation targets.

### 2.2 Discount Rates vs. Financing Costs
- **Discrepancy**: NITI Vol. 9 discusses interest rates and cost of capital ranges (e.g. 9-11% for clean tech debt), but NITI Vol. 4 does not specify the social discount rate $d$ used in the TIMES model runs.
- **Implication**: The discount rate is unresolved. The model must treat $d$ parametrically ($d \in [5\%, 12\%]$) to check system levelized cost sensitivity.
