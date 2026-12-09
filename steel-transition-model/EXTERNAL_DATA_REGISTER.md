# External Data Register
## India Steel Transition Model — Status Post-Data-Acquisition

This register details the status of each high-priority external data parameter group. All parameters required for the core optimization model have been resolved and frozen, while structural fleet gaps have been explicitly logged as deferred.

## Parameter Sourcing & Acquisition Status

| Priority | Parameter Group | Initial Sourcing Goal | Final Sourcing Status | Action taken & Reference |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **CAPEX by Route** | Sourcing capital cost for Coal-DRI and H2-DRI | **RESOLVED & FROZEN** | Sourced Coal-based EAF/IF from CEEW (2023) and H2-DRI-EAF from IEA (2020). Registered in `baseline_data_closed.yaml`. |
| **2** | **FOM by Route** | Fixed O&M for Coal-DRI and H2-DRI | **RESOLVED & FROZEN** | Standardised at 4% of overnight CAPEX from CEEW/IEA. Registered in `baseline_data_closed.yaml`. |
| **3** | **VOM by Route** | Variable O&M for all routes | **RESOLVED & FROZEN** | Sourced as 0.0 USD/t to prevent double counting with raw materials. Registered in `baseline_data_closed.yaml`. |
| **4** | **Technology Lifetime** | retirement cycle vs plant life | **RESOLVED & FROZEN** | Set at 25 years (investment cycle) and 40 years (typical technical life) based on IEA. |
| **5** | **Existing Route Capacity** | Technology-wise capacities | **DEFERRED (Logged Gap)** | Aggregate capacity is frozen at 200.333 Mt. Route capacity split remains a structural Ministry/JPC data gap. |
| **6** | **Asset Vintages** | Age distribution of fleet | **DEFERRED (Logged Gap)** | Aggregate BF fleet age is 13 years. Plant-specific unit vintages are unavailable and logged as a gap. |
| **7** | **BF-BOF Coking Coal** | Specific coking coal consumption | **RESOLVED & FROZEN** | Sourced coke rate (450-550 kg/THM) and normalized to **0.65 t/t steel**. Registered in `steel_intensities_data_closed.yaml`. |
| **8** | **Coal-DRI Coal** | Specific non-coking coal consumption | **RESOLVED & FROZEN** | Sourced kiln rate (1.4-1.6 t/t DRI) and normalized to **1.20 t/t** (EAF) and **0.92 t/t** (IF). Registered in `steel_intensities_data_closed.yaml`. |
| **9** | **Scrap-EAF Scrap** | Gross scrap charge per tonne steel | **RESOLVED & FROZEN** | Sourced EAF yield (91%) and normalized to **1.10 t/t steel**. Registered in `steel_intensities_data_closed.yaml`. |
| **10**| **Ore Intensity** | Specific ore consumption for DRI | **RESOLVED & FROZEN** | Sourced and normalized to **1.20 t/t** (EAF) and **0.92 t/t** (IF). Registered in `steel_intensities_data_closed.yaml`. |
| **11**| **Resource Prices** | Price trajectories for inputs | **RESOLVED & FROZEN** | Prices for iron ore ($80/t), scrap ($250/t), gas ($6/MBtu), coal ($70/t), coking coal ($140/t), and green H2 ($1.9/kg) are frozen. |

---

## Technical Validation Status

* **397 / 397 Unit Tests**: **PASSED** (all optimization, dynamic scrap, learning, and diagnostics tests execute successfully).
* **Mode A Baseline**: Retains its mathematical objective value of **506,663.0862 M USD** under the default data-limited config (ensuring backward compatibility and zero regression).
* **Mode A Data-Closed Comparison**: Solves successfully with a custom config file path.
