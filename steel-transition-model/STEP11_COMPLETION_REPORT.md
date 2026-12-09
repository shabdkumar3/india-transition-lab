# Step 11 Completion Report — Endogenous Technology Learning

**Document:** STEP11_COMPLETION_REPORT.md  
**Status:** COMPLETED & FROZEN  

This document registers the completion and freezing of the Step 11 Endogenous Technology Learning module in the India Steel Transition Model.

---

## 1. Summary of Achievements

* **Deterministic Learning Exponents**: Implemented Wright's Law learning curve formulations relating learning rates to exponents ($b_i = -\log_2(1-LR_i)$).
* **Outer Sequential Convergence Loop**: Developed an iterative sequential solver loop (`_solve_with_learning_loop`) in `BaselineMILP` to update CAPEX coefficients based on cumulative capacity additions ($NCAP$) while maintaining exact linearity in the MILP solver.
* **Objective Function Updates**: Modified `build_objective` in `objective.py` to support time-varying capital costs (represented as `{year: cost}` dictionaries per route).
* **Provenance and Data Gaps**: Locked all technology experience curves as `null` / `UNKNOWN` in baseline technology cards (no fabricated rates are used to complete the baseline).
* **Regression Invariance**: Verified that when learning is disabled (default baseline), the model reproduces the frozen baseline objective of **506,663.0862 M USD** byte-for-byte.

---

## 2. Implementation Overview

### 2.1 Code Changes
1. **`src/steel_model/optimization/model.py`**:
   * Added endogenous learning attributes to `BaselineInputs`.
   * Updated `load_baseline_inputs` to parse the `endogenous_learning` config block and raise errors on missing provenance or non-positive initial capacities.
   * Modified `solve()` to execute the sequential convergence loop `_solve_with_learning_loop` when enabled, routing otherwise to the single-pass `_solve_once`.
2. **`src/steel_model/optimization/objective.py`**:
   * Updated the `CAP` coefficient block to resolve year-specific values when capital cost is a dictionary.
3. **`src/steel_model/optimization/results.py`**:
   * Added `learning_history` and `learning_provenance` attributes to `BaselineMILPResult`.

### 2.2 Test Suite
Created three test files in the `tests/` directory:
* `test_learning_curve.py`: Verifies Wright's Law calculations, doubling drops, monotonicity, and zero/negative safeguards.
* `test_learning_loop.py`: Verifies loop convergence, non-convergence status `3` (`not_converged`), configuration failures, and exclusivity checks.
* `test_learning_regression.py`: Confirms Mode A and disabled learning regression invariance.

All **228 tests pass successfully** (`pytest`).

---

## 3. Provenance and Data Calibration Status

* **Learning rates for the six steel routes**: Classified as `UNKNOWN` / `EXTERNAL_PENDING` (remaining `None` in YAML).
* **Electrolyser learning rate**: Sourced from global references and pending estimation via the M1 module (Step 12).
* **Mode A constraint**: Endogenous learning is strictly gated off in Mode A configuration.
