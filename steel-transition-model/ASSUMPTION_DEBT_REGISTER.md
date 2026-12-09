# Assumption Debt Register

This register identifies all parameters in the current model specifications that lack direct support in the NITI Aayog source corpus, along with recommended actions to address them.

---

## 1. Active Assumption Debt Log

| Parameter | Value | Why Required | Current Source | Evidence Quality | Action |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Initial Stock ($InUseStock_{2024}$)**| 1.8 Gt | Sizing starting stock for dynamic scrap circularity. | Project Spec | None (Project Proposal) | **KEEP AS PROPOSAL**: Limit to Mode B experiments. Remove from Mode A. |
| **Historical Steel Growth ($g$)**| 6.5% | Projecting historical production for EOL scrap calculations. | Project Spec | None (Project Proposal) | **KEEP AS PROPOSAL**: Limit to Mode B. |
| **Weibull Shape ($\beta$)** | 2.5 | Weibull EOL scrap generation distribution. | Project Spec | None (Project Proposal) | **KEEP AS PROPOSAL**: Treat as parametric scenario variable. |
| **Weibull Scale ($\eta$)** | 20 years | Weibull EOL scrap generation distribution. | Project Spec | None (Project Proposal) | **KEEP AS PROPOSAL**: Treat as parametric scenario variable. |
| **H2-DRI-EAF CAPEX** | USD 850 / t | Economic objective cost calculation. | Project Spec | None (Missing in Vol. 4) | **EXTERNAL**: Sourced from IEA (2020) Iron & Steel Roadmap / CEEW (2023). |
| **BF-BOF CAPEX** | USD 650 / t | Economic objective cost calculation. | Project Spec | None (Missing in Vol. 4) | **EXTERNAL**: Sourced from IEA (2020) Iron & Steel Roadmap. |
| **Fixed O&M ($FOM_i$)** | 4% of CAPEX | FOM cost calculation. | Project Spec | None (Missing in Vol. 4) | **EXTERNAL**: Sourced from standard engineering economics. |
| **Social Discount Rate ($d$)**| 8% | Cost discounting in objective. | Project Spec | None (Missing in Vol. 4) | **UNRESOLVED**: Treat as parametric scenario variable ($d \in [5\%, 12\%]$). |
| **CAPEX Learning Rate ($LR_i$)**| 10% - 15% | Endogenous technological learning curve. | Project Spec | None (Missing in Vol. 4) | **UNRESOLVED**: Treat learning rates as scenario variables. |
| **Steel Asset Lifetime ($Life_i$)**| 30–40 years | Sizing capacity retirements. | Project Spec | None (Missing in Vol. 4) | **PROJECT PROPOSAL**: Sourced from external tech standards (e.g. IEA). |
| **LCOS Sanity Range** | USD 350 - 950 / t | Cost output validation check. | Project Spec | None (Project Proposal) | **KEEP AS PROPOSAL**: Use purely as diagnostic validation limit. |
