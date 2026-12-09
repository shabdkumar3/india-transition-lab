# M1 Electrolyser Learning Implementation Specification (Step 12)

**Document:** M1_IMPLEMENTATION_SPEC.md  
**Status:** COMPLETED (deferred specification)  

This document details the OLS estimation methodology, temporal validation, technology handling, and cost normalization protocols designed for the M1 electrolyser capital-cost learning estimator.

---

## 1. OLS Log-Log Wright's Law Model

When the historical cost-vs-deployment dataset is acquired, the learning exponent $b_{\text{elec}}$ is estimated using a standard Wright-style log-log formulation:

$$\ln(Cost_t) = \alpha - b_{\text{elec}} \ln(CumulativeDeployment_t) + \epsilon_t$$

where:
* $Cost_t$ is the normalized capital cost in 2019 USD/kWe.
* $CumulativeDeployment_t$ is the global cumulative installed capacity in GW.
* $\epsilon_t \sim N(0, \sigma^2)$ is the residual error term.
* $b_{\text{elec}}$ is the learning exponent.
* The learning rate is derived as:
  $$LR_{\text{elec}} = 1 - 2^{-b_{\text{elec}}}$$

### Sign Convention & Interpretation
* A positive $b_{\text{elec}} > 0$ represents cost decline with deployment.
* Standard OLS is used to estimate $\alpha$ and $b_{\text{elec}}$ from the log-transformed variables.

---

## 2. Technology Heterogeneity Protocols

To avoid conflating distinct technology families, M1 implements the following rules:

1. **Segmented Estimation (Default)**:
   If sample size $n \ge 15$ for both `alkaline` and `pem` segments, they are fitted as separate independent OLS models:
   * $b_{\text{alkaline}}$ for Alkaline electrolysers.
   * $b_{\text{pem}}$ for PEM electrolysers.
2. **Pooled Estimation (Fallback)**:
   If $n < 15$ for either segment, the data is pooled, and a pooled OLS regression is fitted with a binary technology indicator variable ($PEM_t \in \{0, 1\}$):
   $$\ln(Cost_t) = \alpha_0 + \alpha_1 PEM_t - b_{\text{elec}} \ln(CumulativeDeployment_t) + \epsilon_t$$
   This allows sharing the learning slope while accommodating cost-level differences.
3. **Total counts** must be reported explicitly: $n_{\text{alkaline}}$, $n_{\text{pem}}$, and $n_{\text{total}}$.

---

## 3. Cost Scope & Unit Normalization Rules

Before fitting, raw cost data must be normalized to prevent confounding boundaries:

* **Scope Boundaries**: Stack CAPEX, system CAPEX, and installed cost are distinct. All cost inputs must be normalized to **system-level CAPEX** (excluding external hydrogen storage or grid substation components). Full hydrogen-production facility costs or H2-DRI steel plant costs are rejected.
* **Inflation Adjustment**: Adjust all historical costs to a **2019 USD** base basis using the US Consumer Price Index (CPI) deflator.
* **Currency Conversion**: Convert foreign currencies using historical exchange rates of the corresponding data year before inflation adjustment.
* **Unit Standardization**: Normalize all capacity entries to **gigawatts (GW)** and costs to **USD/kWe** (equivalent to million USD/GW).

---

## 4. Temporal Validation & Leakage Prevention

To ensure temporal stability and prevent predictive leakage:

* **Chronological Split**: Split data chronologically. Train the estimator on early years (e.g. 2000–2018) and evaluate predictions on later years (e.g. 2019–2024).
* **Walk-Forward Validation**: Implement a walk-forward check. Fit on data up to year $T$, predict cost for year $T+1$, record prediction error, and repeat for $T = T_{\text{start}} \dots T_{\text{end}}-1$.
* **Error Metrics**: Report Mean Absolute Error (MAE) and Root Mean Squared Error (RMSE) on out-of-sample data.
* **Leakage Gating**: Random train/test split is strictly forbidden. Future data points must never influence past coefficient estimates.

---

## 5. Parameter Uncertainty Estimation

To provide statistical bounds to the downstream sensitivity module:

* **Analytical 95% Confidence Interval**: Compute the standard error of the OLS coefficient $SE(b_{\text{elec}})$:
  $$SE(b_{\text{elec}}) = \sqrt{ \frac{\sum \hat{\epsilon}_t^2 / (n - 2)}{\sum (\ln(CumCap_t) - \overline{\ln(CumCap)})^2} }$$
* **Uncertainty Interval**: Establish the uncertainty bounds:
  $$\text{uncertainty\_interval} = [b_{\text{elec}} - t_{\alpha/2, n-2} \cdot SE(b_{\text{elec}}), \ b_{\text{elec}} + t_{\alpha/2, n-2} \cdot SE(b_{\text{elec}})]$$
  where $t_{\alpha/2, n-2}$ is the Student's t critical value at the 95% confidence level.
