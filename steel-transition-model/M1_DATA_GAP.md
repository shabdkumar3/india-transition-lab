# M1 Electrolyser Learning Data Gap Report (Step 12)

**Document:** M1_DATA_GAP.md  
**Status:** ACTIVE  

This document registers the data gap and scientific constraints identified during the Step 12 dataset audit.

---

## 1. Description of Missing Data

To estimate the electrolyser capital-cost learning curve exponent ($b_{\text{elec}}$) and learning rate ($LR_{\text{elec}}$), the M1 module requires a historical cost-vs-deployment dataset. This dataset must contain:
1. **Cost snaps**: Historical capital cost coefficients of electrolyser stacks or systems (expressed on a uniform basis, e.g. 2019 USD/kWe).
2. **Cumulative Deployment**: Global cumulative installed capacity of electrolysers (expressed in GW) in the corresponding years.
3. **Technology segment**: Alkaline vs. PEM segmentation (or pooled data with explicit indicator).

### Audit Result
* **Observations in Repository**: **0 observations**.
* **Status**: **`EXTERNAL_PENDING` / `DEFERRED`**.
* **Reason**: No CSV, YAML, or structured text database containing the cost-vs-capacity time series exists under `data/`, `configs/`, or any other project directory. The IEA Iron and Steel Roadmap (2020) text files only contain static cross-sectional cost parameters (e.g. 452 USD/kWe for 2024), which cannot identify a dynamic learning curve coefficient.

---

## 2. Minimum Dataset Requirements for Identification

To prevent false certainty and overfitting on small, noisy samples, the M1 interface schema enforces the following strict mathematical gates (defined in `src/steel_model/ml/m1_spec.py`):

1. **Minimum Sample Size ($n$)**: At least **15 observations** per technology segment (alkaline, PEM, or pooled).
2. **Minimum Time Span**: At least **10 years** of continuous or snapshot historical data.
3. **Unit-Consistent Variables**:
   * *Explanatory variable*: Cumulative installed capacity in gigawatts (GW).
   * *Dependent variable*: Normalized capital cost in 2019 USD/kWe.

---

## 3. Registered Sources for Data Ingestion

The following literature sources have been identified in the pre-implementation audits but their raw data tables are not yet ingested:

* **IRENA (2020)**: *"Green Hydrogen Cost Reduction: Scaling up Electrolysers to Meet the 1.5°C Climate Goal"*. Contains global project cost ranges and deployment histories.
* **IEA (Annual)**: *"Global Hydrogen Review"*. Tracks annual capacity additions and global electrolyser manufacturing capability.
* **US DOE (Annual)**: *"Hydrogen Program Record"*. Documents target and actual stack/system costs in the US.
* **Schmidt et al. (2017)**: *"Future cost and performance of water electrolysis: An expert elicitation study"* (International Journal of Hydrogen Energy). Offers historical experience curve data.
* **David et al. (2024)**: *"Experience curves for clean technologies"*. Contains normalized cost-vs-capacity databases.

---

## 4. Scientific Stop Verdict

Since the primary cost-vs-capacity database is missing, **no statistical parameter estimation can be performed**. Fitting an OLS regression model in this state would require fabricating synthetic data points, which violates the absolute scientific prohibitions of the project:

> *Never invent cost/capacity data... do not fabricate data to make the estimator run.*

Therefore, the M1 module remains **deferred** (`status = DEFERRED`), and the model continues to fall back to the frozen constant electrolyser cost basis (452 USD/kWe in 2019 USD) as a baseline.
