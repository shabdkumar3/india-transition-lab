# Endogenous Technology Learning Model Specification (Step 11)

**Document:** LEARNING_MODEL_SPEC.md  
**Status:** COMPLETED & FROZEN  

This document specifies the mathematical formulation and sequential solver loop for endogenous technology learning (decline in capital costs with cumulative deployment) in the India Steel Transition Model.

---

## 1. Mathematical Formulation

### 1.1 Wright's Law Cost Curve
For each technology or component $i$, its capital cost ($CAPEX_{i,t}$) declines with cumulative capacity additions:

$$CAPEX_{i,t} = CAPEX_{i,0} \times \left( \frac{CumCapacity_{i,t-1}}{CumCapacity_{i,0}} \right)^{-b_i}$$

where:
* $CAPEX_{i,0}$ is the starting baseline annualized capital cost (USD/t capacity/yr).
* $b_i$ is the learning exponent.
* $CumCapacity_{i,0}$ is the initial cumulative capacity deployed before the model start year (2024).
* $CumCapacity_{i,t-1}$ is the total cumulative capacity additions up to the end of year $t-1$:
  $$CumCapacity_{i,t-1} = CumCapacity_{i,0} + \sum_{s=2024}^{t-1} NCAP_{i,s}$$
* For $t = 2024$, the cumulative capacity is $CumCapacity_{i,0}$, ensuring $CAPEX_{i,2024} = CAPEX_{i,0}$.

### 1.2 Learning Rate relation
The learning rate ($LR_i$), which represents the fractional cost reduction per doubling of cumulative capacity, is related to the learning exponent ($b_i$) by:

$$LR_i = 1 - 2^{-b_i}$$

Conversely, the exponent is computed from the learning rate via:

$$b_i = -\log_2(1 - LR_i)$$

---

## 2. Solver Implementation (Outer Sequential Loop)

Direct implementation of $NCAP_{i,t} \times CAPEX_{i,t}(CumCapacity)$ in a single MILP would introduce non-linearities, violating the linear programming format. To maintain exact linearity, the model uses an outer sequential convergence loop:

1. **Initialize ($k=0$)**:
   Set $CAPEX_{i,t}^{(0)} = CAPEX_{i,0}$ for all years $t$ and technologies $i$.
2. **Solve MILP ($k$)**:
   Solve the baseline MILP with fixed capital cost coefficients $CAPEX_{i,t}^{(k)}$ in the objective function.
3. **Retrieve Deployment**:
   Extract new capacity additions $NCAP_{i,s}^{(k)}$ from the solver result.
4. **Update Costs ($k+1$)**:
   Compute the updated capital cost coefficients for the next iteration:
   $$CAPEX_{i,t}^{(k+1)} = CAPEX_{i,0} \times \left( \frac{CumCapacity_{i,t-1}^{(k)}}{CumCapacity_{i,0}} \right)^{-b_i}$$
   with safeguards:
   * If $CumCapacity_{i,t-1}^{(k)} < CumCapacity_{i,0}$, clamp the ratio to $1.0$ (monotonicity guarantee: cost never increases with deployment).
5. **Convergence Test**:
   Check if the maximum relative change in capital costs across all technologies and years is below the tolerance:
   $$\max_{t,i} \frac{|CAPEX_{i,t}^{(k+1)} - CAPEX_{i,t}^{(k)}|}{\max(|CAPEX_{i,t}^{(k)}|, \epsilon)} < \text{tolerance}$$
   where $\epsilon = 1 \times 10^{-9}$.
6. **Iterate**:
   * If converged, stop and return the result.
   * If $k+1 \ge \text{max\_iterations}$, terminate and return status `NOT_CONVERGED` (`status = 3`, `status_label = "not_converged"`).
   * Otherwise, set $k = k+1$ and repeat from Step 2.

---

## 3. Configuration Schema

The endogenous learning block is configured inside the scenario options:

```yaml
endogenous_learning:
  enabled: true
  provenance: "PROJECT_PROPOSAL"
  tolerance: 0.001
  max_iterations: 20
  routes:
    Scrap-EAF:
      learning_rate: 0.15
      initial_cumulative_capacity_mt: 10.0
      learning_scope: "full_plant"
      provenance: "PROJECT_PROPOSAL"
```
