# DYNAMIC SCRAP DATA GAP REPORT (Step 9)

**Document:** DYNAMIC_SCRAP_DATA_GAP.md  
**Status:** ACTIVE  

This document registers the data gaps, provenance classifications, and scientific assumptions in the dynamic scrap circularity module of the India Steel Transition Model.

---

## 1. Historical Cohorts (1990–2023)

To avoid fabricating data or using unverified growth-rate assumptions, the model only uses historical cohorts that are officially documented.

| Year | Crude Steel Production (Mt) | Provenance | Source | Status / Action |
|:---|:---|:---|:---|:---|
| 1990–2020 | *Absent* | `EXTERNAL_PENDING` | - | Contributing **zero** to EOL; pending acquisition of historical JPC tables. |
| 2021 | 103.545 | `EXTERNAL` | MoS Annual Report 2025-26 | **Verified**. |
| 2022 | 120.293 | `EXTERNAL` | MoS Annual Report 2025-26 | **Verified**. |
| 2023 | *Absent* | `EXTERNAL_PENDING` | - | Contributing **zero** to EOL; JPC FY24 table pending extraction. |

### Data Gap Impact:
Because 1990–2020 and 2023 cohorts are missing, the EOL scrap generation from historical cohorts is under-represented in the early years of the model (2024–2040). The model treats this as a lower-bound stock feasibility case. Nothing is fabricated.

---

## 2. Scrap Lifetime & Decay Parameters

The lifetime of steel products in the economy determines when they return as EOL scrap.

| Parameter | Value | Provenance | Source Reference | Notes |
|:---|:---|:---|:---|:---|
| Distribution | Weibull | `PROJECT_PROPOSAL` | Standard circular economy literature | Mode B only; Mode A uses no kernel. |
| Weibull Shape ($\beta$) | 2.5 | `PROJECT_PROPOSAL` | Standard circular economy literature | Reflects intermediate variance in product lifetimes. |
| Weibull Scale ($\eta$) | 20.0 | `PROJECT_PROPOSAL` | Standard circular economy literature | Reflects average lifetime of 20 years. |

### Data Gap Impact:
These parameters are modeling proposals. True product lifetime distributions for the Indian economy (construction, automotive, machinery sectors) are pending detailed industrial surveys.

---

## 3. Collection and Processing Rates

| Parameter | Value | Provenance | Source Reference | Notes |
|:---|:---|:---|:---|:---|
| Collection Rate | 0.80 | `PROJECT_PROPOSAL` | Modeling assumption | fraction of EOL steel actually recovered. |
| Processing Yield | 0.90 | `PROJECT_PROPOSAL` | Modeling assumption | fraction of collected scrap entering furnace. |

---

## 4. Scrap Imports

| Parameter | Value | Provenance | Source Reference | Notes |
|:---|:---|:---|:---|:---|
| Scrap Imports | 0.0 | `EXTERNAL_PENDING` | - | Configured explicitly as zero. |

**Audit Rule:** Scrap imports are not allowed to be positive without direct external scenario authorization. The model is currently configured to evaluate purely domestic scrap feasibility.

---

## 5. Action Plan for Data Acquisition

To upgrade `EXTERNAL_PENDING` parameters to `EXTERNAL` in subsequent versions:
1. **JPC Historical Series**: Extract the complete 1990–2020 crude steel production series from the Joint Plant Committee (JPC) databases.
2. **Weibull Calibration**: Calibrate shape and scale parameters using India-specific steel consumption cohorts by sector (construction, infrastructure, transport).
3. **Melt Yields**: Settle Scrap-EAF melt yields from domestic steel plant operational data to replace the current `null` placeholder.
