# M1 Electrolyser Learning Validation Report (Step 12)

**Document:** M1_VALIDATION.md  
**Status:** DEFERRED (data missing)  

This document defines the validation gates, schema checks, and configuration conflicts required for the M1 module, registering the current validation status.

---

## 1. Schema Validation Gates (`src/steel_model/ml/m1_spec.py`)

All outputs of the M1 parameter estimator must pass through a strict Pydantic model (`M1Output`) that enforces the following scientific rules:

* **No Optimizer Decisions**: The schema specifies `extra="forbid"`. Any output containing fields like `technology_mix`, `steel_production`, or `emissions` is rejected.
* **Mathematical Consistency**:
  * The learning rate is validated against the exponent: $LR_{\text{elec}} = 1 - 2^{-b_{\text{elec}}} \pm 10^{-9}$.
  * The learning exponent $b_{\text{elec}}$ must lie within the estimated `uncertainty_interval`.
  * The exponent and interval bounds must be strictly positive: $b_{\text{elec}} > 0$.
* **Robustness Thresholds**:
  * Minimum observations: $n \ge 15$.
  * Minimum historical span: $\ge 10$ years.
  * If these thresholds are not satisfied, the estimator fails validation and halts.

---

## 2. Configuration Gating & Exclusivity

The configuration schema (`src/steel_model/schema/config.py`) validates the following integration rules:

1. **Mode A Gating**:
   * Mode A blocks `use_m1_electrolyser_learning` and `use_exogenous_electrolyser_cost_curve`.
   * Enforces the constant baseline electrolyser cost of 452 USD/kWe (2019 USD).
2. **Double-Counting Prevention**:
   * Enabling both `use_m1_electrolyser_learning` and `use_exogenous_electrolyser_cost_curve` raises a `ValueError` during configuration load.
3. **Consumer Requirement**:
   * Enabling `use_m1_electrolyser_learning` requires `use_endogenous_learning = True`, ensuring that $b_{\text{elec}}$ is processed by the outer sequential learning loop.

---

## 3. Current Validation Status

* **Status**: **`DEFERRED`**.
* **Reason**: Due to the missing cost-vs-capacity database, no statistical OLS estimation has been executed. No `M1Output` object is generated for the baseline optimization.
* **Regression Status**: Verified that all **228/228 tests pass successfully**, and the baseline model solves to its exact frozen objective value of **$506,663.0862$ M USD**.
