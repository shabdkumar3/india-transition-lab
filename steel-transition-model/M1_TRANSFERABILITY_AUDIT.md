# M1 Transferability, Identifiability & Optimizer-Interface Audit

**Step**: 7B — M1 pre-implementation audit
**Audit date**: 2026-08-13
**Status**: COMPLETE — final decision: **APPROVED_AS_ELECTROLYSER_LEARNING** (Option A)
**Scope**: AUDIT ONLY. No training code, no OLS fitting, no MILP changes, no Vol.4 changes.

This audit examines whether an empirically estimated electrolyser learning rate
can legitimately transfer into the economics of India's H2-DRI steel transition,
and defines the exact interface through which it enters the optimizer.

---

## 1. Current M1 definition (restated)

- **Target**: electrolyser learning exponent `b_elec` with
  `CAPEX_elec,t = CAPEX_elec,0 × (CumCap_t / CumCap_0)^(−b_elec)` and
  `LR_elec = 1 − 2^(−b_elec)`.
- **Estimation**: OLS log-log (Wright's law) on historical electrolyser
  cost-vs-deployment data.
- **Consumer**: the outer sequential learning loop (Mode B only) →
  H2-system economics → technology optimization.
- **Forbidden outputs**: H2-DRI share, technology mix, production, capacity
  choice, emissions, final pathway.

## 2. Core scientific question

**Does b_elec = b_H2DRI?** NO. The audit distinguishes four distinct
quantities:

| Quantity | Definition | Empirical evidence | Can M1 estimate it? |
|---|---|---|---|
| A. Electrolyser manufacturing learning | Cost per kWe of electrolyser stacks vs cumulative GW deployed | YES — rich literature (Schmidt 2017, David 2024, IRENA); LR ≈ 12–25%+ | **YES — this is M1's exact target** |
| B. H2 production cost learning | USD/kg H2; dominated by electricity price, then electrolyser CAPEX, efficiency, stack lifetime, CF | Partial — H2 LCOE is electricity-dominated, not a pure learning curve | NO — M1 must not claim to estimate B |
| C. H2-DRI plant CAPEX learning | USD/t capacity for the whole plant (shaft + EAF + electrolyser + BOP) | **NONE** — no experience curve exists for bespoke shaft/EAF assets | NO — Option C rejected |
| D. Overall H2-DRI steel cost learning | LCOS USD/t steel; multi-component, site-specific | NONE | NO |

**Conclusion**: M1 estimates A only. It is a *component-level* learning rate.
B, C and D involve electricity prices, bespoke industrial assets, project
scale-up and site integration — none of which share electrolyser
experience-curve dynamics.

## 3. Decompose the H2-DRI cost chain

```
Renewable electricity
   ↓ (PriceElectricity, V4/IEA frozen)
Electrolyser  ←—— M1 modifies CAPEX_elec ONLY here
   ↓ (55 MWh/t H2, V4 frozen; electrolyser CAPEX/OPEX, IEA frozen)
H2 production (levelised H2 cost, USD/kg — electricity dominated)
   ↓ (H2 storage/transport where modelled)
H2-DRI shaft furnace (NO learning curve — bespoke asset)
   ↓
EAF (mature steel asset)
   ↓
Steel
```

**M1's reach: electrolyser CAPEX only.** Everything downstream of the
electrolyser is governed by frozen parameters (electricity price, 55 MWh/t H2,
shaft/EAF economics) — none of which M1 may touch.

### Option evaluation

| Criterion | A: electrolyser CAPEX only | B: electrolyser-derived H2 cost | C: total H2-DRI plant CAPEX |
|---|---|---|---|
| Causal interpretation | Clean: modular manufactured component, Wright's-law regular | Conflates electricity price, efficiency, stack life with learning | Cross-technology transfer unsupported; no data |
| Source support | Strong (IRENA/IEA/DOE/Schmidt/David) | Partial; H2 cost is electricity-dominated (Vogl 2018) | **None** |
| Data requirements | ~20–40 cost-vs-deployment obs | Requires H2 LCOE decomposition; more assumptions | Requires plant-level series that do not exist |
| Double-counting risk | None if exogenous curves disabled | Overlaps frozen PriceHydrogenIndia (1.7–2.1 USD/kg) | Overlaps H2-DRI full-plant CAPEX (EXTERNAL_PENDING) |
| Interaction with Step 6 data | Anchors to IEA 452 USD/kWe (p.108) | Could drift from frozen H2 price | Conflicts with EXTERNAL_PENDING CAPEX rows |
| Interaction with endogenous learning | Single learning module, one component | Risk of second learning signal | Risk of double learning on same plant cost |
| MILP compatibility | Clean: parameter trajectory input | Requires extra H2-cost equation | Contradicts frozen/pending cost rows |

**DECISION: OPTION A.** Option C rejected outright (no evidence of
cross-technology learning transfer; web/technical literature confirms the
shaft furnace and EAF are bespoke assets with no experience curve). Option B
rejected (double-counts the frozen India H2 price and conflates learning with
electricity price). A single exception: the 50–70% share of electrolyser in
H2-DRI plant CAPEX (Vogl et al. 2018) means Option A still moves total-plant
economics materially, but it does so through one well-identified component.

## 4. Step 6 cost registry compatibility

Frozen registry constraints: CAPEX/OPEX already annualised; no
re-annualisation; combined FOM+VOM excl. energy/labour; no double counting;
exogenous curves disable endogenous learning.

**Structural choice — SELECTED: LEARNING with BASE fallback.**

| Structure | Description | Verdict |
|---|---|---|
| BASE | CAPEX_elec,t = exogenous trajectory (IEA/CEEW future cost curve) | Used ONLY as fallback when no M1 |
| LEARNING | CAPEX_elec,t = CAPEX_elec,0 × (CumCap/CumCap_0)^(−b_elec), anchored at frozen IEA 452 USD/kWe | **SELECTED for Mode B when M1 enabled** |
| HYBRID | exogenous baseline + statistically estimated adjustment | REJECTED — double counts learning |

- **Mutual exclusion is enforced in configuration**: `use_m1_electrolyser_learning`
  and `use_exogenous_electrolyser_cost_curve` cannot both be true
  (validation error — see M1_INTERFACE_SPEC.md §6).
- M1's CAPEX_elec,0 anchor is the frozen IEA 2020 electrolyser CAPEX (central
  452 USD/kWe, 2019 USD) — the SAME value that already enters Mode B costs;
  M1 only shapes the post-2024 trajectory, never the 2024 cross-section.
- M1 does not touch annualised steel CAPEX (USD/t steel) rows; it operates on
  the electrolyser component (USD/kWe) only.

## 5. Initial cost basis — CAPEX_electrolyser,0

Verified anchor (from PARAMETER_SOURCE_OF_TRUTH.md §6 / external_parameters.yaml):

- **Value**: 452 USD/kWe (central); low/high 285/1067 USD/kWe (IEA p.108–109)
- **Currency**: USD; **base year**: 2019 (standardised Step 6)
- **Technology**: electrolyser (alkaline/PEM), component-level
- **Geography**: global IEA modelling value, applied to India scenario
- **System boundary**: installed electrolyser capital cost per kWe
- **Greenfield/installed**: yes (new-build)
- **Capacity basis**: per kWe installed capacity (NOT per t steel)
- **Annualised?**: NO — a capital cost per kWe, not an annuity
- **Projected future value?**: NO — 2020 cross-section (2019 USD)

Rules: never substitute the annualised steel CAPEX (USD/t crude steel) as an
electrolyser CAPEX; never annualise the USD/kWe component.

## 6. Historical data identifiability

**Dataset profile (target, not yet collected)**: ~20–40 project/aggregate
cost observations, 2000–2024, annual/project snapshots, global
(Europe/China/US), sources IRENA / IEA Global Hydrogen Review / DOE Hydrogen
Program / Schmidt 2017 / David 2024.

**Confounders to control**: scale economies (within-plant), technology
redesign (stack generations), commodity prices (nickel, PGM loadings),
manufacturing automation (manual → factory), policy subsidies, supply-chain
shocks. These are addressed by: (a) temporal validation (walk-forward),
(b) residual diagnostics, (c) the uncertainty interval — NOT by adding
covariates speculatively.

**Pooling decision — alkaline vs PEM**:

| Option | Verdict |
|---|---|
| A. Pooled (single b) | REJECTED — distinct LRs (alkaline 12–18%, PEM 20–25%+) |
| B. Separately estimated | **PREFERRED** — where n ≥ 15 per segment |
| C. Pooled with technology indicator | **FALLBACK** — if a segment has n < 15 |
| D. Rejected as too heterogeneous | REJECTED — both segments show identifiable learning in literature |

**Identifiability verdict**: SUFFICIENT for a single well-identified OLS
coefficient per segment (or pooled-with-indicator), PROVIDED ≥ ~15 usable
observations per fitted segment and ≥ ~10 years of time span (spec §10
failure conditions). If the curated dataset cannot meet this, M1 returns to
the frozen IEA cross-section (no fit).

## 7. Model complexity

| Model | Description | Verdict |
|---|---|---|
| M0 | Constant learning assumption (literature LR, no estimation) | Baseline fallback; no fit |
| **M1** | **OLS log-log Wright's law** | **SELECTED** — minimum identifiable model |
| M2 | OLS + covariates (vintage, scale, automation, material price) | Diagnostic only; escalate only if residuals show systematic structure AND walk-forward improves OOS materially |
| M3 | Complex ML (NN, GBM, XGBoost) | REJECTED — no evidence of systematic OOS improvement; violates minimum-model principle |

**Minimum-model principle holds**: M1 is chosen over M0 only if walk-forward
validation beats the constant-learning baseline; M2/M3 only if they beat M1
by an amount material to downstream LCOS.

## 8. Temporal validation

- **Chronological split or walk-forward** (expanding window, one-step-ahead).
- **NEVER random-shuffle** future observations into training.
- Metrics: **MAE, RMSE, R²** (log-space), **coefficient uncertainty** (SE/CI
  of b), **residual diagnostics** (heteroscedasticity, autocorrelation,
  break-point indication).
- If sample too small: state explicitly and do not fit.

## 9. Learning-rate interpretation

- `LR = 1 − 2^(−b)`: cost reduction per **doubling of cumulative capacity**.
  Example: b = 0.30 → LR ≈ 18.8%; b = 0.42 → LR ≈ 25%.
- **The regressor is cumulative installed electrolyser capacity (GW)**, i.e.
  cost vs *deployment*. This matches IRENA/IEA experience-curve practice for
  capacity-based technologies. It is NOT cost vs cumulative production, NOT
  cost vs manufactured units, NOT per-plant scale (scale economies are a
  confounder, not the target).
- The estimated b must be documented with its exact variable definition;
  b estimated against a different quantity is NOT interchangeable.

## 10. Global → India transfer

Available learning evidence is global. Treatments:

| Treatment | Verdict |
|---|---|
| A. Direct global learning (silent) | REJECTED — would mislabel global b as Indian |
| B. Global learning + India-specific baseline cost | **SELECTED** — global b applied to the frozen IEA 452 USD/kWe baseline (the India-application value already used in the model) |
| C. India-specific calibration | Not possible — no Indian electrolyser deployment cost series |
| D. Sensitivity range around global b | **SELECTED as companion** — b_central ± interval run as scenario bounds |

**Mandatory provenance label**:
`GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO`
(not "Indian learning rate"). Enforced in the M1 output schema (enum).

## 11. Structural breaks

- Test single-slope vs segmented-slope (e.g. break at the manual→automated
  manufacturing transition ~2015–2018).
- **Do not overfit**: only adopt segmentation if the break is economically
  interpretable, residual diagnostics support it, and walk-forward OOS
  improves materially.
- If the sample cannot support segmentation: **keep one coefficient and
  document the limitation** in provenance. The uncertainty interval must
  widen to reflect the unmodelled break risk.

## 12. Double-counting audit

Causal dependency diagram (where b_elec enters — and does NOT enter):

```
                 ┌──────────────────────────────────────────────┐
                 │  M1 (OLS log-log on electrolyser data)      │
                 │  output: {b_elec, LR_elec, uncertainty}     │
                 └───────────────┬──────────────────────────────┘
                                 │  (ONLY when no exogenous electrolyser curve)
                                 ▼
   CAPEX_elec,t = CAPEX_elec,0 × (CumCap_t/CumCap_0)^(−b_elec)   ← ELECTROLYSER COMPONENT ONLY
                                 │
                                 ▼
   H2 production cost component (with frozen electricity price, 55 MWh/t H2)
                                 │
                                 ▼
   H2-DRI LCOS (Mode B)  ──►  MILP objective  (technology mix decided HERE, not by M1)
```

**Blocked overlaps**: exogenous electrolyser CAPEX trajectory (config
mutual-exclusion); H2-DRI total-plant CAPEX learning (never exists — Option C
rejected); external future CAPEX projections (BASE fallback only); separate H2
price learning (frozen PriceHydrogenIndia untouched); another learning module
(single module M1; steel-route learning is DO_NOT_USE_ML).

## 13. Downstream optimizer interface

See M1_INTERFACE_SPEC.md for the full contract. Summary:

```
M1 output  = { b_elec, LR_elec, uncertainty_interval,
               provenance, source_ids, n_observations, time_span,
               segment, model_form, currency_basis }
CAPEX_elec,t = CAPEX_elec,0 × (CumCap_t−1/CumCap_0)^(−b_elec)   (t ≥ 2025, Mode B)
```

- M1 returns **parameters only** — never ACT, NCAP, technology share,
  production, capacity choice, or emissions.
- The MILP consumes the electrolyser CAPEX *trajectory* as an input
  coefficient; the optimizer still chooses the H2-DRI deployment.
- Output schema rejects extra fields (technology mix etc.) at the schema
  level (pydantic `extra="forbid"`).

## 14. Mode A / Mode B

- **M1 DISABLED in Mode A** (benchmark-consistency diagnostic; no ML learning).
- **M1 may be enabled in Mode B** only.
- Enforced in configuration (`ModelConfig` validator) and covered by tests.

## 15. Final decision

**APPROVED_AS_ELECTROLYSER_LEARNING**

- Identifiable target: YES — electrolyser component learning exponent,
  well-established Wright's-law regularity.
- Enough historical data: CONDITIONAL — ≥15 obs / ≥10 yr per segment;
  otherwise no fit (fallback to frozen cross-section).
- Valid learning formulation: YES — OLS log-log, minimum model.
- Defensible cost basis: YES — frozen IEA 452 USD/kWe (2019 USD) anchor.
- No double counting: YES — config mutual exclusion with exogenous curves;
  electrolyser component only.
- Clear optimizer interface: YES — M1_INTERFACE_SPEC.md.
- Defensible India transfer: YES — global b applied to India-application
  baseline, labelled GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO,
  with sensitivity range.

**NOT approved**: H2 cost learning (B), H2-DRI plant learning (C), steel cost
learning (D) — each would conflate learning with electricity price, bespoke
asset economics, or cross-technology transfer that the evidence does not
support.

## 16. Deliverables mapping

- M1_TRANSFERABILITY_AUDIT.md (this file)
- M1_INTERFACE_SPEC.md (exact interface contract)
- M1_DECISION_SUMMARY.md (one-page decision record)
- Updates: ML_SYSTEM_SPEC.md, FINAL_ML_CANDIDATES.md, MODEL_FORMULATION.md,
  ARCHITECTURE.md, DATA_DICTIONARY.md, RESEARCH_RULES.md, CHANGELOG.md
- Specification/config tests (tests/test_ml_guardrails.py)

## 17. Test requirements (spec/config only)

`tests/test_ml_guardrails.py` verifies: M1 blocked in Mode A; M1 output
schema rejects technology-mix fields; M1 output schema correctness; b_elec
carries provenance; uncertainty fields exist; exogenous-vs-endogenous
electrolyser learning conflict is blocked.

## 18. Hard stop

No training pipeline, no OLS fitting code, no MILP changes, no endogenous
learning code, no neural network, no XGBoost, no diffusion model.
