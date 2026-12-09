# Technology Deployment Dynamics Specification (Step 10)

**Document:** DEPLOYMENT_MODEL_SPEC.md  
**Status:** IMPLEMENTED & VALIDATED  
**Model label:** `Mode B — physical feasibility mode with deployment dynamics`

This document specifies the mathematical formulations, variables, and parameters governing construction lead times, start year restrictions, and capacity ceilings in the India Steel Transition Model.

---

## 1. Objectives and Scientific Logic

The standard techno-economic optimization framework (Mode A) allows mathematically instantaneous technology deployment. For example, if a new technology becomes commercialized in 2030, the model can add 100 Mt of capacity in that exact year to satisfy demand or emissions targets.

In reality, major industrial installations require:
1. **Construction Lead Times**: The elapsed time between final investment decision (FID) and plant commissioning.
2. **Annual Additions Constraints**: Physical supply chain bottlenecks (construction equipment, specialized labor, engineering services) that limit the total new capacity that can be added nationwide in a single year.

This module represents these physical constraints to ensure deployment trajectories are physically feasible.

---

## 2. Variables and Parameters

### 2.1 Decision Variables
* $NCAP_{i,t}$: New capacity of technology route $i$ commissioned in year $t$ (Mt capacity/year).
* $CAP_{i,t}$: Installed operating capacity of route $i$ in year $t$ (Mt capacity/year).
* $ACT_{i,t}$: Production of route $i$ in year $t$ (Mt steel/year).
* $RET_{i,t}$: Retired capacity of route $i$ in year $t$ (Mt capacity/year).

### 2.2 Parameters
* $T_{\text{comm}, i}$: The commercialization/availability start year of route $i$.
* $L_i$: The construction lead time in years for route $i$. Loaded from route technology cards (default 3 years).
* $NCAPLimit_i$: The maximum annual capacity addition ceiling (Mt capacity/year). Loaded from scenario configuration.

---

## 3. Mathematical Formulation

### 3.1 Lead-Time Commissioning Delay (Variable Bounds)
New capacity additions ($NCAP_{i,t}$) cannot commission before the technology's commercialization year ($T_{\text{comm}, i}$) or before its construction lead time ($L_i$) relative to the model start year ($T_{\text{model\_start}}$) has elapsed:

$$NCAP_{i,t} = 0 \quad \forall t < \max(T_{\text{comm}, i}, T_{\text{model\_start}} + L_i)$$

This is enforced directly via the upper bound vector of the LP formulation:

$$ub[NCAP_{i,t}] = 0 \quad \forall t < \max(T_{\text{comm}, i}, T_{\text{model\_start}} + L_i)$$

### 3.2 Retirement Delayed Start (Variable Bounds)
Since new capacity additions are blocked for $t < \max(T_{\text{comm}, i}, T_{\text{model\_start}} + L_i)$, retirement of new capacity ($RET_{i,t}$) is structurally impossible until:

$$RET_{i,t} = 0 \quad \forall t - lifetime < \max(T_{\text{comm}, i}, T_{\text{model\_start}} + L_i)$$

Enforced via the upper bound vector:

$$ub[RET_{i,t}] = 0 \quad \forall t - lifetime < \max(T_{\text{comm}, i}, T_{\text{model\_start}} + L_i)$$

### 3.3 Annual Capacity Ceilings (Constraint Rows)
When deployment dynamics are enabled and a route-specific ceiling $NCAPLimit_i$ is configured, the annual capacity addition must satisfy:

$$NCAP_{i,t} \le NCAPLimit_i \quad \forall t \in \text{years}$$

Implemented in the constraint matrix as:

$$A_{\text{row}} \cdot x \le NCAPLimit_i$$

where the coefficient for variable column $NCAP_{i,t}$ is $+1.0$.

---

## 4. Existing Assets Exemption

Operational existing capacity ($SurvivingExisting_{i,t}$) is a historical given and is **not** subject to construction lead times. It can produce up to its physical availability from the start year of the optimization horizon ($2024$):

$$ACT_{i,t} \le \text{AvailabilityFactor}_i \cdot CAP_{i,t}$$

where $CAP_{i,2024} = SurvivingExisting_{i,2024}$. Existing assets are undelayed, allowing the model to satisfy early-period demand before new installations come online.

---

## 5. Mode Separation and Gates

### 5.1 Mode A (Control Run)
* `use_deployment_dynamics` is **explicitly gates-disabled** in the configuration (`ScenarioConfig`).
* All construction lead times ($L_i$) default to $0$ years.
* NCAP limits ($NCAPLimit_i$) are disabled.
* Start year restrictions enforce $NCAP_{i,t} = 0$ for $t < T_{\text{comm}, i}$ only.
* Objective function value remains byte-for-byte invariant to the deployment code additions ($506,663.0862$ M USD).

### 5.2 Mode B (Physical-Feasibility Mode)
* `use_deployment_dynamics` can be configured as `true`.
* Technology-specific construction lead times ($L_i$) are loaded from YAML technology cards.
* NCAP ceilings are enforced via optimization constraints.
