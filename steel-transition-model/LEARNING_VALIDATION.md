# Technology Learning Validation Report (Step 11)

**Document:** LEARNING_VALIDATION.md  
**Status:** COMPLETED & PASSED  

This document details the automated tests, validation checks, and regression results for the endogenous technology learning module.

---

## 1. Test Suite Overview

### 1.1 Wright's Law Cost Curve Tests (`tests/test_learning_curve.py`)
* **`test_learning_exponent`**: Validates the conversion of learning rates to exponents: $b = -\log_2(1 - LR)$.
* **`test_m1_trajectory_doubling`**: Asserts that each doubling of cumulative capacity reduces the cost coefficient by exactly the learning rate $LR$ (e.g. 15% rate).
* **`test_m1_trajectory_monotonicity`**: Asserts that cost coefficients decline monotonically with cumulative capacity additions.
* **`test_m1_trajectory_zero_exponent`**: Verifies zero-exponent error handling in the spec trajectory.
* **`test_m1_trajectory_zero_safeguards`**: Asserts that a `ValueError` is raised if cumulative capacity values are zero or negative.

### 1.2 Learning Loop Tests (`tests/test_learning_loop.py`)
* **`test_zero_learning`**: Verifies that enabling learning with a `0.0` rate converges immediately in 1 iteration and yields the exact baseline objective.
* **`test_endogenous_learning_convergence`**: Verifies that a positive learning rate on an active route (Scrap-EAF) leads to declining CAPEX over iterations and terminates successfully.
* **`test_endogenous_learning_non_convergence`**: Asserts that setting `max_iterations = 1` and a tiny tolerance results in a `not_converged` solver status (`status = 3`).
* **`test_negative_initial_capacity_fails`**: Verifies that config loads fail loudly if cumulative capacity is $\le 0.0$.
* **`test_exogenous_endogenous_conflict`**: Asserts that Pydantic rejects configs enabling both M1 learning and exogenous cost trajectories.
* **`test_mode_a_learning_rejected`**: Asserts that Pydantic rejects enabling endogenous learning in Mode A.

### 1.3 Regression Tests (`tests/test_learning_regression.py`)
* **`test_learning_disabled_regression`**: Confirms that when learning is disabled, the model reproduces the frozen baseline objective:
  **Objective = 506,663.0862 M USD**
* **`test_mode_a_learning_disabled_by_default`**: Confirms that Mode A runs without activating the sequential loop.

---

## 2. Validation Execution Result

* **Command**: `pytest`
* **Result**: **228/228 tests passed successfully** (execution time 3.07 seconds).
* **Mode A Invariance**: Confirmed matching baseline objective of **506,663.0862 M USD** byte-for-byte.
