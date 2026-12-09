# Mathematical Model Formulation

This document presents the detailed mathematical formulation of the techno-economic optimization engine for the Indian steel sector transition, with explicit modeling origins documented.

---

## 1. Sets and Indices
- $t \in T = \{2024, 2025, \dots, 2070\}$: Modeling years. `[TIMES-SUPPORTED]`
- $i \in I = \{\text{BF-BOF}, \text{Coal-DRI-EAF}, \text{Coal-DRI-IF}, \text{NG-DRI-EAF}, \text{H2-DRI-EAF}, \text{Scrap-EAF}\}$: Steel routes. `[INFERENCE]`
- $r \in R = \{\text{iron\_ore}, \text{scrap}, \text{coal}, \text{natural\_gas}, \text{hydrogen}, \text{electricity}\}$: Key energy and material resources. `[INFERENCE]`
- $s \in S = \{\text{CPS}, \text{NZS}\}$: Scenario definitions. `[INFERENCE]`

---

## 2. Decision Variables
- $ACT_{i,t} \geq 0$: Steel production level of route $i$ in year $t$ (Mt steel/year). `[TIMES-SUPPORTED]`
- $CAP_{i,t} \geq 0$: Total installed capacity of route $i$ in year $t$ (Mt capacity/year). `[TIMES-SUPPORTED]`
- $NCAP_{i,t} \geq 0$: New capacity commissioned for route $i$ in year $t$ (Mt capacity/year). `[TIMES-SUPPORTED]`
- $RCAP_{i,t} \geq 0$: Route $i$ capacity retired in year $t$ (Mt capacity/year). `[TIMES-SUPPORTED]`
- $H2Steel_t \geq 0$: Steel route hydrogen demand in year $t$ (Mt). `[PROJECT-IMPLEMENTATION]`
- $H2AllocatedToSteel_t \geq 0$: Hydrogen allocated to steel sector in year $t$ (Mt). `[PROJECT-IMPLEMENTATION]`
- $RES_{r,t} \geq 0$: Consumption of resource $r$ in year $t$ (physical units). `[TIMES-SUPPORTED]`
- $Shortfall_{i,t} \geq 0, \ \text{Overshoot}_{i,t} \geq 0$: Diagnostic benchmark share deviation slacks. `[PROJECT-IMPLEMENTATION]`
- $CumCap_{i,t} \geq 0$: Cumulative installed capacity of route $i$ up to year $t$ (Mt). `[TIMES-SUPPORTED]`

---

## 3. Demand Trajectory Modeling

### 3.1 Mode A: Published Benchmark Anchors `[V4]`
Mode A operates strictly on the published Vol. 4 crude steel demand anchor points:
\[
Demand_t^{\text{published}} = 
\begin{cases}
144.29 & \text{for } t = 2024 \\
624.00 & \text{for } t = 2050 \\
821.00 & \text{for } t = 2070 \\
\text{Undefined} & \text{for } t \notin \{2024, 2050, 2070\}
\end{cases}
\]

### 3.2 Mode B: Derived Annual Optimization Trajectory `[PROJECT-IMPLEMENTATION]`
Mode B requires an annual time series constructed using one of two explicit candidate methods:
1. **Piecewise Linear Interpolation**:
   - 2024–2050: $+18.45$ Mt / year
   - 2050–2070: $+9.85$ Mt / year
2. **S-Curve Logistic Projection**:
   Calculated per Section 3.3.

Mode A must not enable dynamic scrap or endogenous learning assumptions in the configuration layer.

### 3.3 S-Curve Calibration Formulation `[INFERENCE]`
Per-capita **finished steel consumption** $S_{\text{finished},t}$ (kg finished steel/capita) follows the logistic saturation function:
\[
\ln\left( \frac{S_{\text{finished},t}}{S_{o,\text{finished}} - S_{\text{finished},t}} \right) = a \cdot \ln\left( \frac{GDP_t}{Capita_t} \right) + b
\]
Where:
- $S_{o,\text{finished}} = 450.0$ kg finished steel/capita (Stated saturation limit for finished steel, Vol. 4 p. 64). `[V4]`
- $S_{\text{crude},t} = \frac{Demand_t^{\text{derived}} \cdot 10^9}{Population_t \cdot 10^6}$ (kg crude steel/capita). `[DERIVED]`
- $S_{\text{finished},t} = S_{\text{crude},t} \cdot \text{YieldFactor}$ (where $\text{YieldFactor} \approx 0.888$ is `[PROJECT PROPOSAL]`).

The S-curve model is used for diagnostic assessment only and does not overwrite baseline demand data.

---

## 4. Resource Intensities and Specific Energy Consumption

- $EnergySEC_{i,t}$: Specific Energy Consumption of route $i$ in year $t$ (GJ / t steel). `[TIMES-SUPPORTED]`
- $ResourceIntensity_{i,r,t}$: Consumption intensity of resource $r$ per unit production of route $i$ (e.g. t iron ore/t steel, t scrap/t steel, t $\text{H}_2$/t steel, MWh electricity/t steel). `[TIMES-SUPPORTED]`

Total resource consumption:
\[
RES_{r,t} = \sum_{i \in I} ACT_{i,t} \cdot ResourceIntensity_{i,r,t} \quad \forall r \in R, \ t \in T
\]

---

## 5. Steel-Specific Hydrogen System Scope `[PROJECT-IMPLEMENTATION]`

- **Steel-route $\text{H}_2$ demand** (Mt):
  \[
  H2Steel_t = \sum_{i \in I} ACT_{i,t} \cdot ResourceIntensity_{i,\text{H}_2,t}
  \]
- **Allocation & Supply Bounds**:
  \[
  H2Steel_t \leq H2AllocatedToSteel_t \leq H2NationalSupply_t
  \]
- **Electricity required for steel H2 production** (MWh):
  \[
  Elec_{H2,steel,t} = H2AllocatedToSteel_t \cdot 55 \text{ MWh/t}
  \]
  *(Where $55$ MWh / t $\text{H}_2$ is directly stated in Vol. 4 p. 104).*

---

## 6. Dynamic Scrap Cohort Accounting (Mode B Only) `[PROJECT-IMPLEMENTATION]`

Pure cohort formulation over historical 1990–2023 cohorts and post-2024 cohorts:
\[
EOLScrapGen_t = \sum_{\tau = 1990}^{2023} Production_{\text{hist}}(\tau) \cdot \omega(t - \tau) + \sum_{\tau = 2024}^{t-1} \left(\sum_{i \in I} ACT_{i,\tau}\right) \cdot \omega(t - \tau)
\]
\[
UsableDomesticScrap_t = EOLScrapGen_t \cdot CollectionRate_t \cdot ProcessingYield_t
\]
\[
RES_{\text{scrap},t} \leq UsableDomesticScrap_t + ScrapImports_t
\]

---

## 7. Endogenous Learning & Linear Resolution (Mode B Only) `[PROJECT-IMPLEMENTATION]`

Outer Sequential Iteration loop:
\[
CAPEX_{i,t}^{(k+1)} = CAPEX_{i,0} \cdot \left( \frac{CumCap_{i,t-1}^{(k)} + BaselineCap_{i,0}}{BaselineCap_{i,0}} \right)^{-b_i}
\]

### 7.1 Learning exponent b_i sourcing (Step 7A/7B audits) `[ML_ESTIMATED / PARAMETRIC]`

- **Electrolyser component (H2-DRI-EAF)**: b_elec was designed to be estimated by the approved
  statistical module M1 (ML_SYSTEM_SPEC.md) using OLS log-log (Wright's law) on
  historical electrolyser cost-vs-deployment data. However, during the Step 12 audit,
  the primary cost-vs-deployment dataset was found to be missing from the repository.
  To prevent data fabrication, **M1 implementation is deferred** (`status = DEFERRED` / `EXTERNAL_PENDING`).
  The model falls back to the constant baseline electrolyser cost (452 USD/kWe).
  If M1 is active, its provenance label is `GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO`
  and it is mutually exclusive with `use_exogenous_electrolyser_cost_curve`.
- **Steel routes (BF-BOF, Coal-DRI-EAF, Coal-DRI-IF, NG-DRI-EAF, Scrap-EAF)**: no
  learning curve is estimated — DO_NOT_USE_ML. IEA 2020 CAPEX cross-section
  stays FROZEN; route learning b is a parametric scenario variable at most.
- **Mode A**: never activates learning (b inactive) — enforced in config
  (schema/config.py: `use_m1_electrolyser_learning` and
  `use_exogenous_electrolyser_cost_curve` both blocked in Mode A; M1 also
  requires `use_endogenous_learning=True`, per M1_INTERFACE_SPEC.md).

---

## 8. Operating Capacity Constraint vs. PLF
\[
ACT_{i,t} \leq AvailabilityFactor_i \cdot CAP_{i,t} \quad \forall i \in I, \ t \in T \quad \text{[TIMES-SUPPORTED]}
\]
\[
Investment_t = \sum_{i \in I} \frac{NCAP_{i,t}}{0.80} \cdot CAPEX_{i,t} \quad \text{[INFERENCE]}
\]

---

## 9. ML Estimation Layer (Step 7A) `[ML_ESTIMATED]`

ML is an ESTIMATION LAYER only. The MILP remains the DECISION ENGINE.

- The only approved module is M1 (electrolyser learning-curve estimator,
  STATISTICAL_MODEL_PREFERRED). Its output is the parameter pair
  $\{b_{elec}, LR_{elec}\}$. However, its OLS fitting implementation is currently **DEFERRED**
  due to the lack of historical cost-vs-deployment data in the repository (M1_DATA_GAP.md).
- ML output enters the model ONLY as a coefficient inside the outer sequential
  learning loop (Section 7) or as a documented parameter to the objective
  (Section 10). ML never sets the final technology mix; decision variables
  ($ACT_{i,t}, CAP_{i,t}, NCAP_{i,t}, RCAP_{i,t}$) are never ML outputs.
- Approved / deferred / rejected candidates are recorded in
  FINAL_ML_DECISION_MATRIX.md; the module spec is ML_SYSTEM_SPEC.md; the
  re-opening gate is RESEARCH_RULES.md §5.

---

## 10. Objective Function & Levelized Cost of Steel (LCOS)

### 10.1 Objective Function `[TIMES-SUPPORTED]`
\[
\min \sum_{t \in T} \frac{1}{(1+d)^{t-2024}} \cdot \left[ \sum_{i \in I} \left( NCAP_{i,t} \cdot CAPEX_{i,t} + CAP_{i,t} \cdot FOM_i + ACT_{i,t} \cdot VOM_i \right) + \sum_{r \in R} RES_{r,t} \cdot ResCost_{r,t} + \text{Penalties}_t \right]
\]

### 10.2 LCOS Definition `[PROJECT-IMPLEMENTATION]`
\[
LCOS_t = \frac{\sum_{i \in I} \left( NCAP_{i,t} \cdot CAPEX_{i,t} + CAP_{i,t} \cdot FOM_i + ACT_{i,t} \cdot VOM_i \right) + \sum_{r \in R} RES_{r,t} \cdot ResCost_{r,t}}{Demand_t}
\]

---

## 11. Uncertainty and Sensitivity Analysis `[PROJECT-IMPLEMENTATION]`

### 11.1 Parameter Overrides
To preserve baseline reproducibility, parameter perturbations are applied in-memory to deep copies of the inputs without modifying baseline configuration files:
\[
P_{r,t} \leftarrow P_{r,t}^{\text{override}}
\]

### 11.2 Robustness Metrics
1. **Feasibility Rate**:
   \[
   \text{feasibility\_rate} = \frac{N_{\text{feasible}}}{N_{\text{total}}}
   \]
2. **Technology Presence Frequency**:
   \[
   \text{technology\_presence\_frequency}(i, S_{\text{thresh}}, t) = \frac{\sum_{s \in \text{Feasible}} \mathbb{I}\left(Share_{i,t,s} \ge S_{\text{thresh}}\right)}{N_{\text{feasible}}}
   \]
3. **Cost Robustness**:
   \[
   \text{cost\_robustness}(\epsilon) = \frac{\sum_{s \in \text{Feasible}} \mathbb{I}\left(\frac{|Obj_s - Obj_{\text{BASE}}|}{Obj_{\text{BASE}}} \le \epsilon\right)}{N_{\text{feasible}}}
   \]

---

## 12. Vol.4 Benchmark Comparison (Step 14) `[PROJECT-IMPLEMENTATION]`

### 12.1 Comparison classes (documented thresholds)
Every benchmark row is classified AFTER definition harmonization (crude vs
finished steel, production vs capacity, annualised vs overnight CAPEX,
scenario, route/CCUS representation, unit conversion):

- **MATCH**: relative difference $\le 1\%$.
- **CLOSE**: $1\% <$ relative difference $\le 10\%$.
- **MATERIAL_DIFFERENCE**: relative difference $> 10\%$ (requires attribution).
- **UNRESOLVED**: one side missing / data-limited.
- **NOT_COMPARABLE**: unit/definition/boundary/scenario mismatch or a
  feature not represented.

\[
\text{rel\_diff}(\text{ours}, \text{vol4}) = \frac{\text{ours} - \text{vol4}}{|\text{vol4}|}
\]

### 12.2 Demand reproduction
`derive_annual_demand` is piecewise-linear between the published anchors
(144.29 / 624 / 821 Mt). At the anchors the comparison is exact
(MATCH / A); intermediate years are model-constructed (Mode B only) and are
not compared against Vol.4 (not published numerically).

### 12.3 H2 and CCUS semantics
Model H2-DRI-EAF use of 0 is an absence of representation (route economics
EXTERNAL_PENDING, M1 deferred) and is classified NOT_COMPARABLE — never
interpreted as economic unattractiveness. Vol.4 NZS BF-BOF share assumes
CCUS; with no CCUS representation the row is NOT_COMPARABLE.

### 12.4 Reproducibility
The Vol.4 side of every comparison comes from
`configs/benchmark/vol4_register.yaml` (validated on load). The engine
(`src/steel_model/benchmark/engine.py`) never alters model coefficients to
force agreement; runner `scripts/step14_benchmark.py` regenerates
`data/benchmark/`. See V4_BENCHMARK_COMPARISON.md and
DIFFERENCE_ATTRIBUTION.md.

---

## 13. Pathway Explainability & Diagnostics (Step 15) `[PROJECT-IMPLEMENTATION]`

### 13.1 Constraint Pressure Formulation
For any physical capacity, deployment, or resource constraint, the pressure $P_t$ is computed as:
\[
P_t = \frac{\text{Used}_t}{\text{Available}_t}
\]
Where $\text{Available}_t = 0.0$ or is undefined, $P_t = \text{null}$ to prevent division by zero. A constraint is binding if:
\[
|\text{Available}_t - \text{Used}_t| \le 10^{-5}
\]

### 13.2 Objective-Compatible Cost Decomposition
For any route $i$ and year $t$, total effective cost is decomposed as:
\[
\text{TotalCost}_{i,t} = \text{CAPEX}_{i,t} \cdot \text{CAP}_{i,t} + \text{FOM}_i \cdot \text{ACT}_{i,t} + \text{VOM}_i \cdot \text{ACT}_{i,t} + \sum_{r \in R} \text{ACT}_{i,t} \cdot \text{Intensity}_{i,r,t} \cdot \text{Price}_r
\]
If any intensity or cost parameter is `null` (e.g. Scrap-EAF scrap intensity), the decomposed cost component and the total effective cost are propagated as `null` (UNAVAILABLE), preventing zero-replacement.

### 13.3 Technology Shift Detection
A shift is detected when absolute share change $\ge \tau_{\text{abs}}$ (5 pp) AND relative change $\ge \tau_{\text{rel}}$ (50%), or when a technology crosses appearance ($>1\%$) / disappearance ($<0.5\%$) thresholds, or NCAP grows $\ge 50\%$ YoY. Thresholds are explicit in `ShiftThresholds` dataclass, not hard-coded.

### 13.3 Driver Decomposition
For each detected shift, drivers are classified from a controlled vocabulary of 9 categories:
- COST_COMPETITIVENESS, EXISTING_ASSET_RETIREMENT, RESOURCE_AVAILABILITY
- SCRAP_AVAILABILITY, DEPLOYMENT_CONSTRAINT, EMISSIONS_CONSTRAINT
- LEARNING_EFFECT, DEMAND_GROWTH, DATA_AVAILABILITY_LIMITATION

Each attribution carries evidence (non-empty string), confidence (HIGH/MEDIUM/LOW), and supporting data. **Causality is never claimed** — evidence must use "associated with", "consistent with", "supported by", "may", "could", "suggests". Empty evidence raises ValueError.

### 13.4 Vol.4 Integration
Every MATERIAL_DIFFERENCE and NOT_COMPARABLE row from the Step 14 benchmark is linked to diagnostic drivers, limiting data, and active constraints. The interpretation layer explicitly does not upgrade scientific status (D/C remain D/C).

### 13.5 Ablation Interpretation
Ablation layers (Control → +Scrap → +Deployment → +Learning → +M1) are explicitly diagnosed:
- SCRAP: implemented but vacuous (scrap intensity null)
- DEPLOYMENT: implemented but infeasible (zero existing route capacity)
- LEARNING: implemented but deferred (steel learning rates EXTERNAL_PENDING)
- M1: implemented but data absent (0 real observations)

---

## 14. Hard Stop
Step 16 is NOT implemented. The diagnostic layer is an interpretation layer over actual MILP results — it does not replace the optimizer, introduce causal inference, or fabricate data. Re-run `scripts/step15_diagnostics.py` when registered data gaps are filled.

