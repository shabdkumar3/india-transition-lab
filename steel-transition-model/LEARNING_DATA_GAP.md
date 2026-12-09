# Technology Learning Data Gap Report (Step 11)

**Document:** LEARNING_DATA_GAP.md  
**Status:** ACTIVE  

This document registers the data gaps, parameters, and assumptions in the endogenous technology learning module of the India Steel Transition Model.

---

## 1. Provenance Classification of Learning Parameters

All technology learning parameters are currently classified as follows:

| Route / Component | Parameter | Value | Provenance | Status / Action |
|:---|:---|:---|:---|:---|
| **All Routes** | `learning_rate` | `null` | `UNKNOWN` | No empirical learning rate is published in Vol. 4 or authoritative Indian sources. |
| **All Routes** | `initial_cumulative_capacity_mt` | `null` | `EXTERNAL_PENDING` | Pre-2024 cumulative capacity additions are not documented; must be parameterized as `PROJECT_PROPOSAL` for sensitivity runs. |
| **Electrolyser** | `b_elec` | `null` | `EXTERNAL_PENDING` | Electrolyser learning exponent is pending statistical estimation by the M1 module (Step 12). |

---

## 2. Hard Stop Conditions & Prohibitions

1. **No Arbitrary Learning Rates**:
   * Since no learning rate is supported by official data, all route technology cards continue to map `learning_rate = null`.
   * **DO NOT** fabricate learning rates for baseline runs. Baseline runs must keep learning disabled.
2. **Double-Counting Avoidance**:
   * Enabling both `use_m1_electrolyser_learning` and `use_exogenous_electrolyser_cost_curve` is strictly prohibited by configuration validation.
   * Endogenous learning can only be applied to components (like electrolysers) if backed by statistical estimates (M1), and must be mutually exclusive with exogenous cost curves.

---

## 3. Action Plan for Calibration

1. **JPC/Industry Consultations**: Work with the Joint Plant Committee to retrieve historical capacity addition data for blast furnaces, DRI kilns, and EAF systems in India from 2000 to 2024.
2. **International Technology Literature**: Conduct a literature survey of global steel technology experience curves (e.g., from the IEA or research papers) to establish defensible `PROJECT_PROPOSAL` learning rates for India-specific route simulations.
