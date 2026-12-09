# Technology Deployment Data Gap Report (Step 10)

**Document:** DEPLOYMENT_DATA_GAP.md  
**Status:** ACTIVE  

This document registers the data gaps, parameters, and assumptions in the technology deployment dynamics module of the India Steel Transition Model, explicitly classified by provenance.

---

## 1. Source-Supported Parameters (V4 / External Sourced)

These parameters are directly backed by official publications (NITI Aayog Industry Vol. 4, IEA, or Ministry of Steel reports).

* **Commercialization Start Year ($T_{\text{comm}, i}$)**:
  * **H2-DRI-EAF**: 
    * *Value*: 2030 (Net Zero Scenario) / 2035 (Current Policy Scenario).
    * *Provenance*: `V4` (NITI Aayog Industry Vol. 4, p.65/p.15 text).
    * *Description*: The earliest year green hydrogen-based DRI steel production can commercially start in India.
  * **Other Routes (BF-BOF, NG-DRI-EAF, Scrap-EAF)**:
    * *Value*: 2024.
    * *Provenance*: `V4`.
    * *Description*: Standard operational technologies available from the start of the optimization horizon.

---

## 2. Derived Parameters

These parameters are mathematically calculated within the model using direct logical relations.

* **Earliest Commissioning Year ($T_{\text{comm\_earliest}, i}$)**:
  * *Formula*: $T_{\text{comm\_earliest}, i} = \max(T_{\text{comm}, i}, T_{\text{model\_start}} + L_i)$
  * *Values*:
    * **BF-BOF**: $\max(2024, 2024 + 4) = 2028$.
    * **NG-DRI-EAF**: $\max(2024, 2024 + 3) = 2027$.
    * **Scrap-EAF**: $\max(2024, 2024 + 2) = 2026$.
    * **H2-DRI-EAF**: $\max(2030, 2024 + 3) = 2030$.
  * *Provenance*: `DERIVED`.
  * *Description*: The earliest year a technology can commission new capacity, accounting for construction lead times relative to the model horizon start (2024).

---

## 3. Project Proposal Parameters

These parameters represent default modeling assumptions or scenario variables used for sensitivity runs. They are not claimed as official NITI/TIMES facts.

* **Construction Lead Times ($L_i$)**:
  * **BF-BOF**: 4 years.
  * **Coal-DRI-EAF / NG-DRI-EAF / H2-DRI-EAF**: 3 years.
  * **Coal-DRI-IF / Scrap-EAF**: 2 years.
  * *Provenance*: `PROJECT_PROPOSAL` (Loaded from technology cards; sourced from global IEA Iron & Steel Roadmap 2020 benchmarks).
* **Capacity Addition Ceilings ($NCAPLimit_i$)**:
  * *Value*: User-configured mapping (e.g. 15 Mt/yr for BF-BOF, 5 Mt/yr for H2-DRI-EAF).
  * *Provenance*: `PROJECT_PROPOSAL` (User-defined scenario settings for physical feasibility testing).

---

## 4. External Pending Parameters

These parameters represent critical data gaps where empirical Indian-specific data has not yet been acquired.

* **India-Specific Construction Lead Times**:
  * *Status*: `EXTERNAL_PENDING`.
  * *Impact*: Greenfield construction timelines in India may be longer than global IEA defaults due to local factors (land acquisition, environment clearance, site preparation).
* **Empirical Supply-Chain Ceilings**:
  * *Status*: `EXTERNAL_PENDING`.
  * *Impact*: Real-world supply-chain limits on annual EAF fabrication, transformer supply, or hydrogen transport equipment are unknown, meaning configured limits remain purely parametric.
* **Existing Asset Vintage Distribution**:
  * *Status*: `EXTERNAL_PENDING`.
  * *Impact*: Detailed build dates and retirements for the 200.333 Mt existing capacity are unavailable; they are exempt from construction delays but cannot have vintage-specific retirement schedules.

---

## 5. Action Plan for Data Calibration

1. **Local Timeline Calibration**: Work with the Joint Plant Committee (JPC) to gather actual construction durations for plants commissioned in India between 2010 and 2025.
2. **Manufacturing Capacity Survey**: Engage with local equipment suppliers (e.g., BHEL, L&T, SMS group India) to quantify maximum annual equipment supply capability.
