# M1 H2-DRI Interface Scientific Audit

**Document:** M1_H2DRI_INTERFACE_AUDIT.md  
**Status:** AUDIT COMPLETE (M1 Interface: `NOT_READY_FOR_REAL_DATA`)  

This document records the scientific interface audit of how the M1 electrolyser capital-cost learning module would enter the H2-DRI-EAF economics layer.

---

## 1. Current Cost Decomposition Audit

### 1.1 Assessment
An audit of the technology configuration cards (`configs/technologies/h2_dri_eaf.yaml`) and the loaders (`src/steel_model/optimization/model.py`) shows that **no component-level cost decomposition** is currently implemented for the H2-DRI-EAF route:
* `H2-DRI-EAF` CAPEX is represented solely as a single full-plant annualized cost parameter (`capex_usd_per_t: null`).
* There is no separation into `CAPEX_electrolyser`, `CAPEX_DRI_shaft`, `CAPEX_EAF`, or other components.

### 1.2 Verdict
Because the model lacks a decomposition that isolates the electrolyser component, the interface is marked **`NOT_READY_FOR_REAL_DATA`** for production runs. Applying learning to the full-plant CAPEX is scientifically invalid because bespoke steel assets (shaft furnaces, EAFs, civil structures) do not scale according to modular manufacturing experience curves.

---

## 2. 452 USD/kWe Parameter Audit

The frozen baseline electrolyser CAPEX parameter has been audited to establish its exact scientific meaning:

* **Source**: IEA Iron and Steel Technology Roadmap 2020, page 109, Figure 2.12 notes.
* **Base Currency/Year**: **2019 USD** (World Steel Prices 2020 basis).
* **System Boundary**: System-level CAPEX. It comprises process equipment costs (electrolyser stacks, power electronics, water treatment, gas purification) plus engineering, procurement, and construction (EPC) costs. It excludes upstream electricity generation and downstream hydrogen storage assets.
* **Whether Annualised**: No. It is an **overnight capital cost** (overnight CAPEX). (Annualised costs in other parts of the IEA report are derived from this basis assuming an 8% discount rate, 25-year lifetime, and 90% capacity factor).
* **Units**: **USD/kWe** (kilowatt electrical of input capacity).

---

## 3. Double Counting Audit

If M1 were activated, double counting of learning is prevented via strict configuration validators:

1. **Exogenous vs. Endogenous Exclusivity**:
   If `use_m1_electrolyser_learning = True` and `use_exogenous_electrolyser_cost_curve = True` are enabled simultaneously, the configuration loader raises a `ValidationError` (`validate_m1_exogenous_exclusivity`). This prevents double counting of the electrolyser CAPEX decline.
2. **Component Isolation**:
   M1 modifies ONLY the electrolyser component:
   $$CAPEX_{\text{electrolyser},t} = CAPEX_{\text{electrolyser},0} \cdot \left(\frac{CumCap_t}{CumCap_0}\right)^{-b_{\text{elec}}}$$
   It does not scale the shaft furnace, EAF, or other non-electrolyser CAPEX components, which remain frozen.

---

## 4. Required Conceptual Interface Flow

The scientifically correct interface flow is:

```mermaid
graph TD
    M1["M1 Estimator (b_elec)"] --> CAPEX_elec["CAPEX_electrolyser,t (USD/kWe)"]
    CAPEX_elec --> H2_Econ["Hydrogen production economics (USD/kg H2)"]
    H2_Econ --> H2_DRI_Econ["H2-DRI-EAF economics (USD/t steel)"]
    H2_DRI_Econ --> MILP["Optimization Engine (MILP)"]
```

Applying learning from M1 directly to the full H2-DRI-EAF plant CAPEX is mathematically and scientifically incorrect. M1 must only scale the capital cost of the modular electrolyser component, which then propagates through the hydrogen feedstock cost to the steel transition optimizer.

---

## 5. Real-Data Limitation

* **Status**: **`b_elec = DEFERRED`**.
* **Rule**: Synthetic coefficients (e.g. $b \approx 0.30$) are restricted to testing and verification (`tests/test_m1_estimator.py`). They must never leak into production configurations.
* **Production Action**: If `use_m1_electrolyser_learning` is active but the primary CSV dataset is missing, the model fails loudly with a validation error.

---

## 6. Model Activation Conditions

To enable the M1 learning module in production, the following conditions must be met:
1. `horizon.mode` is set to `MODE_B`.
2. `use_m1_electrolyser_learning = True` and `use_endogenous_learning = True` are active.
3. `use_exogenous_electrolyser_cost_curve = False` is active.
4. The primary historical cost-vs-deployment dataset is compiled and stored under `data/external/` with $n \ge 15$ observations spanning $\ge 10$ years.
5. The `H2-DRI-EAF` technology configuration card is expanded to decompose full-plant CAPEX into its electrolyser system and steel plant components.
