# ML System Specification

**Step**: 12 — M1 Electrolyser Learning Implementation & Audit
**Audit date**: 2026-08-13
**Status**: DEFERRED (dataset missing, scientific stop condition active)

Approval rule (from FINAL_ML_DECISION_MATRIX.md): a module is approved only if
it is genuinely needed, not in Vol.4/TIMES, not reliably derivable, external
data exhausted, sufficient historical data exists, target identifiable, and
temporal validation possible. No candidate met the bar for ML_REQUIRED or
ML_POSSIBLE; exactly one statistical module (M1) is approved but its
implementation is currently deferred due to the missing cost-vs-capacity database.

---

# APPROVED MODULE M1 — Electrolyser Learning-Curve Estimator

*(Decision: STATISTICAL_MODEL_PREFERRED — log-linear regression, NOT ML proper.
This is the only approved module; all other candidates are DEFER,
EXTERNAL_DATA_REQUIRED, DERIVABLE, or DO_NOT_USE_ML.)*

**Step 7B audit result**: APPROVED_AS_ELECTROLYSER_LEARNING (Option A).
M1 learns ONLY the electrolyser component learning exponent b_elec. See
M1_TRANSFERABILITY_AUDIT.md (transferability/identifiability audit),
M1_INTERFACE_SPEC.md (exact output schema, trajectory function, config
gating, conflict blocking), M1_DECISION_SUMMARY.md (one-page decision).
Schema/interface contract implemented (spec-only) in
`src/steel_model/ml/m1_spec.py` and config flags in
`src/steel_model/schema/config.py`; guardrail tests in
`tests/test_ml_guardrails.py`.

## 1. Scientific motivation

The H2-DRI-EAF route has a frozen electrolyser CAPEX cross-section from
IEA Roadmap 2020 (285–1067, central 452 USD/kWe at 2019 USD). Mode B's
endogenous-learning equation (MODEL_FORMULATION §7) requires a learning
exponent b_i per route. For the electrolyser component, authoritative public
historical cost-vs-deployment data exists (IRENA, IEA Global Hydrogen Review,
DOE Hydrogen Program; Schmidt et al. 2017; David et al. 2024) — roughly 15–20
years of project/aggregate observations. A Wright's-law log-log regression can
estimate the learning exponent b and learning rate LR = 1 − 2^(−b). This is
the one place where statistical estimation adds genuine value over the frozen
cross-section.

Do NOT apply M1 to steel routes: no cost-vs-cumulative-capacity series exists
for BF-BOF/DRI-EAF/Scrap-EAF, and steel cost is feedstock/policy driven, not
learning-by-doing (DO_NOT_USE_ML per decision matrix).

## 2. Exact target variable

- **b** — the learning exponent in:
  CAPEX_t = CAPEX_0 × (CumCap_t / CumCap_0)^(−b)
- Equivalently the **learning rate** LR = 1 − 2^(−b) (cost reduction per
  doubling of cumulative capacity), reported alongside b.
- Estimated from: log(CAPEX_elec) = α − b · log(CumCap_elec) + ε, fit by OLS
  (minimum model). Units: b dimensionless; CAPEX in 2019 USD/kWe.

## 3. Training data

- **Sources (to be curated, NOT yet collected)**: IRENA "Green Hydrogen Cost
  Reduction" series; IEA Global Hydrogen Review annual snapshots; DOE Hydrogen
  Program cost data; Schmidt et al. (2017); David et al. (2024) "Experience
  Curves for Electrolysis Technologies".
- **Observations**: ~20–40 project/aggregate cost observations, 2000–2024,
  annual or project-level snapshots, global (Europe/China/US weight).
- **Basis**: USD/kWe (or USD/kW) capital cost vs cumulative installed capacity
  (GW). Must be converted to a common 2019 USD basis to match Step 6.
- **Segmentation**: fit alkaline and PEM separately (learning rates differ:
  alkaline ~15–25%, PEM ~25–45% in literature); decide ex ante which
  technology family the Indian H2-DRI electrolyser supply represents.

## 4. Features

- Primary: log(cumulative electrolyser capacity) — the only feature Wright's
  law requires.
- Diagnostic covariates (NOT mandatory): technology vintage, plant scale,
  manufacturing-process generation (manual vs automated stack assembly),
  material-price index. These diagnose structural breaks; they must not
  degrade the parsimonious log-log fit unless walk-forward validation
  improves.

## 5. Model family

- **OLS on log-log** (Wright's law): log CAPEX ~ log CumCap. This is the
  minimum model and the baseline.
- Escalate to a richer model ONLY if diagnostic residuals show nonlinearity
  and walk-forward validation improves out-of-sample error materially. In no
  case use a neural network; at most a piecewise log-log with a structural
  break at the manual→automated manufacturing transition.

## 6. Baseline model

- **Baseline 1**: frozen IEA 2020 cross-section held flat over the horizon
  (no learning).
- **Baseline 2**: exogenous IEA/CEEW cost-reduction trajectory (if one is
  acquired).
- M1 must beat both baselines on out-of-sample metrics before its b enters
  the model; otherwise use the baseline.

## 7. Train / validation / test strategy

- **Temporal split** (mandatory): fit on early years, validate on later years
  (e.g. fit ≤2015, validate 2016–2020, test 2021–2024), or strict
  **walk-forward** one-step-ahead with expanding window.
- NEVER random-shuffle future observations into training (temporal leakage
  rule — see RESEARCH_RULES.md §5).
- Report fit range explicitly; document that b is estimated on a historical
  cross-sector sample and transferred to steel-sector H2 demand.

## 8. Evaluation metrics

- Out-of-sample RMSE and MAPE on log-CAPEX (and USD/kWe back-transformed).
- Bias at the recent end (systematic over/under-shoot of current cost).
- Comparison vs baselines 1 and 2 (ΔRMSE must be meaningful for the
  downstream LCOS, not merely statistically detectable).
- For LR: report 95% interval; sanity-check against literature (15–45%).

## 9. Uncertainty

- Prediction interval on CAPEX_t from residual bootstrap / quantile regression
  on the log-log fit.
- Propagate the b interval into LCOS via scenario runs (b_min, b_central,
  b_max), consistent with the project's parametric-scenario convention
  (PROJECT_SPEC §3 Mode B).
- Flag material-price noise and structural breaks as dominant uncertainty
  sources; do not hide them in the interval.

## 10. Failure conditions

- Fewer than ~15 usable observations, or time span < 10 years → do not fit
  (return to frozen IEA cross-section).
- Non-negative/absurd b (LR outside 0–45% bounds) → reject.
- Walk-forward error worse than flat baseline → reject.
- Structural break causing non-stationarity that a single exponent cannot
  represent → use piecewise fit or fall back to exogenous trajectory.

## 11. Physical constraints

- 0 < LR < 1, equivalently b > 0: cost must decline (or stay flat) with
  deployment — no cost inflation from learning.
- CAPEX_t must remain non-negative and bounded below by a physical floor
  (stack material cost); enforce a floor, e.g. ≥ 25% of CAPEX_0 unless the
  data justifies lower.
- b applies ONLY to the electrolyser component of H2-DRI-EAF, never to other
  routes, and never in Mode A.

## 12. Optimizer interface

- M1 output = parameter set {b_elec, LR_elec, uncertainty_interval,
  provenance, source_ids, n_observations, time_span, segment, model_form,
  currency_basis, validation_metrics, mode="MODE_B"} — exact schema in
  M1_INTERFACE_SPEC.md §2 and `src/steel_model/ml/m1_spec.py`.
- Consumed by the outer sequential learning loop (MODEL_FORMULATION §7):
  CAPEX_{H2-DRI-electrolyser,t} = CAPEX_0 × (CumCap_{t−1}/CumCap_0)^(−b_elec).
- The MILP decision variables (ACT, CAP, NCAP, RCAP) are untouched; learning
  updates CAPEX between linear iterations only.
- If exogenous IEA/CEEW cost curves are active for the electrolyser, M1 is
  DISABLED (no double counting of learning — see RESEARCH_RULES §4/§5).
  Enforced in configuration: `use_m1_electrolyser_learning` and
  `use_exogenous_electrolyser_cost_curve` are mutually exclusive.
- M1 is disabled in Mode A (config validator + tests).

## 13. Provenance

- Every fitted value is recorded with: source IDs (IRENA/IEA/DOE/Schmidt/
  David), observation count, time span, currency basis (2019 USD), segment
  (alkaline/PEM), model form, and validation result — appended to
  PARAMETER_SOURCE_OF_TRUTH.md as [ML_ESTIMATED] rows when implemented (Step
  11), never before.
- Estimated b does NOT override the frozen IEA 2020 cross-section for 2024;
  it only shapes the post-2024 trajectory in Mode B.

## 14. Reproducibility

- Fixed random seed; pinned data snapshot (versioned file under
  `data/external/` with manifest entry); exact equation and OLS code reviewed;
  metrics script reproducible; walk-forward split parameters documented.
- Full re-run must reproduce b, LR, intervals, and the baseline comparison.

---

# NOT APPROVED (explicitly excluded from this spec)

| Candidate | Decision | Why excluded from the spec |
|---|---|---|
| Steel-route learning rates | DO_NOT_USE_ML | No cost-vs-cumulative-capacity data; cost is feedstock/policy driven |
| Diffusion / adoption speed | DEFER | India route-mix history too short (~15–20 yr, IF post-2004), no Bass literature |
| Deployment ceiling | DEFER (parametric) | Policy-driven; parametric ramp first (Step 9) |
| Future CAPEX series | DO_NOT_USE_ML | IEA/CEEW projections exist; else endogenous learning via M1 parameter |
| Future OPEX | DO_NOT_USE_ML | Parametric scenario ranges |
| SEC improvement | DO_NOT_USE_ML | Engineering bounds; Vol.4 frozen |
| Technology lifetime | DO_NOT_USE_ML | External technical parameter (IEA 25/40 FROZEN) |
| Tech-wise capacity | EXTERNAL_DATA_REQUIRED | JPC data acquisition |
| Asset vintages | EXTERNAL_DATA_REQUIRED | Plant registries |
| Physical scrap generation | DERIVABLE | Stock-flow cohort equation |
| Scrap collection behaviour | DEFER | No empirical time series yet |
| Fuel/resource prices | DO_NOT_USE_ML | Scenario assumptions; price forecasting not a valid target |

Deferred candidates may be re-opened ONLY via the same 7-criteria audit gate
(see RESEARCH_RULES.md §5) after their data prerequisites are satisfied.
