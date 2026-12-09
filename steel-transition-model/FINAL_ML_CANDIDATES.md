# Final ML Candidates

**Step**: 7A — Final ML Candidate Scientific Audit
**Generated**: 2026-08-13, AFTER the Step 6 audit and the Step 7A candidate audit.
**Status**: ML REMAINS DEFERRED — no ML_REQUIRED or ML_POSSIBLE candidate.
One statistical module is approved (electrolyser learning curve). Do NOT train ML.

This document is the candidate list view of `FINAL_ML_DECISION_MATRIX.md`
(the authoritative 13-column decision record) and `ML_SYSTEM_SPEC.md` (the
only approved modules). Every candidate below was audited against the seven
criteria: genuinely needed, not in Vol.4/TIMES, not reliably derivable,
external data exhausted, sufficient historical data, identifiable target,
temporal validation possible.

## Decision summary

| Candidate | Data availability | Decision | Why |
|---|---|---|---|
| Electrolyser learning rate (b, LR) | LIMITED (20–40 obs, 2000–2024, global) | **STATISTICAL_MODEL_PREFERRED** — the only approved module (M1) | Real cost-vs-deployment data exists; OLS Wright's law suffices; feeds H2-DRI CAPEX trajectory in Mode B |
| Steel-route learning rates (BF-BOF, DRI-EAF, Scrap-EAF) | INSUFFICIENT | DO_NOT_USE_ML | No cost-vs-cumulative-capacity series; steel cost is feedstock/policy/scale driven, not learning-by-doing |
| Diffusion / route adoption speed | LIMITED→INSUFFICIENT (route mix ~15–20 yr, IF post-2004) | DEFER | Too few observations, structural breaks, no Bass literature; logistic only after data acquired |
| Deployment ceiling / build-out rate | INSUFFICIENT | DEFER (parametric first) | Policy/industrial-capacity driven; Step 9 parametric ramp |
| Future CAPEX (full series) | n/a | DO_NOT_USE_ML | IEA/CEEW projections exist; else endogenous learning via M1's b — never an arbitrary ML CAPEX series |
| Future OPEX | INSUFFICIENT | DO_NOT_USE_ML (parametric) | Energy/labour dominated; no learning link; scenario ranges |
| SEC improvement | n/a | DO_NOT_USE_ML | Engineering bounds; Vol.4 SEC frozen |
| Technology lifetime | SUFFICIENT (literature) | DO_NOT_USE_ML (EXTERNAL) | External technical parameter; IEA 25/40 FROZEN |
| Existing technology capacity split | INSUFFICIENT (stored) | EXTERNAL_DATA_REQUIRED | JPC capacity-by-route acquisition; never ML |
| Asset vintages | INSUFFICIENT | EXTERNAL_DATA_REQUIRED | Plant registries; represent uncertainty explicitly |
| Physical scrap generation | n/a | DERIVABLE | Stock-flow cohort equation; never ML |
| Scrap collection / processing behaviour | INSUFFICIENT | DEFER | No empirical Indian time series; policy-driven; revisit after data |
| BF-BOF coking coal intensity | INSUFFICIENT for ML | EXTERNAL_DATA_REQUIRED (then DERIVABLE) | Mass balance once coke-rate anchored (JPC primary) |
| Coal-DRI non-coking coal intensity | INSUFFICIENT | EXTERNAL_DATA_REQUIRED (then DERIVABLE) | Kiln coal balance once survey acquired (CEEW primary) |
| Scrap-EAF gross scrap charge | SUFFICIENT (yield lit.) | DERIVABLE | Gross charge = 1 / metallic yield (88–94%) |
| DRI ore intensity | INSUFFICIENT (stored) | DERIVABLE (EXTERNAL anchor) | Mass balance from ore Fe grade; MIDREX/CEEW anchor |
| Fuel / resource prices | n/a | DO_NOT_USE_ML (parametric) | Scenario assumptions; price forecasting not a valid target |

## Approved modules (spec in ML_SYSTEM_SPEC.md)

- **M1 — Electrolyser learning-curve estimator** (STATISTICAL_MODEL_PREFERRED;
  Step 7B decision: **APPROVED_AS_ELECTROLYSER_LEARNING**, Option A):
  OLS log-log (Wright's law) on historical electrolyser cost-vs-deployment;
  outputs {b_elec, LR_elec, uncertainty, provenance} consumed by the outer
  sequential learning loop in Mode B. M1 learns ONLY the electrolyser
  component (electrolyser = 50–70% of H2-DRI plant CAPEX, Vogl 2018); it does
  NOT transfer to shaft furnace / EAF / total-plant CAPEX (no experience curve
  exists for those bespoke assets). Provenance label:
  GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO. Baseline-frozen IEA
  2020 cross-section (452 USD/kWe, 2019 USD) stays; b only shapes the
  post-2024 trajectory. Interface contract in M1_INTERFACE_SPEC.md; audits in
  M1_TRANSFERABILITY_AUDIT.md and M1_DECISION_SUMMARY.md. No training code
  until Step 11.

## Supersession note (registry ML flags vs Step 7A decisions)

`PARAMETER_SOURCE_OF_TRUTH.md` was frozen in Step 6 and still carries
Step 6-era ML-candidate flags on several rows: "Possible" on the pending
intensity rows (registry Section 4: BF-BOF coking coal, Coal-DRI non-coking
coal, Scrap-EAF gross scrap charge) and "Yes" on the provisional intensity
rows (registry Section 10, including DriOreIntensity). Those flags are
SUPERSEDED by the Step 7A audit: the intensity candidates are now classified
DERIVABLE or EXTERNAL_DATA_REQUIRED with NO ML role (see
FINAL_ML_DECISION_MATRIX.md). The frozen registry is not rewritten here; the
authoritative ML decisions for this step are this file,
FINAL_ML_DECISION_MATRIX.md, and ML_SYSTEM_SPEC.md. When the registry is
next unfrozen, its ML-candidate cells should be reconciled to these
decisions.

## Explicit non-candidates (verified during Steps 6 + 7A)

- SEC, emission factors, H2 electrolysis intensity, demand anchors, route
  CAPEX/OPEX (IEA FROZEN), electrolyser CAPEX/OPEX (IEA FROZEN), energy prices
  (IEA FROZEN), India capacity/production/shares (JPC FROZEN), lifetimes/ages
  (IEA FROZEN) — none are ML candidates.
- Steel-route learning, future CAPEX/OPEX series, SEC improvement, technology
  lifetime, fuel/resource prices — DO_NOT_USE_ML.
- Tech-wise capacity, asset vintages, coking coal, coal-DRI coal intensities —
  EXTERNAL_DATA_REQUIRED (acquisition, not ML).
- Diffusion, deployment ceiling, scrap collection — DEFER.

## Re-opening a deferred candidate

A DEFER candidate may be re-opened ONLY through the 7-criteria audit gate
(RESEARCH_RULES.md §5): new data must be stored under `data/external/` with a
manifest entry, the candidate re-scored in the decision matrix, and a new
module spec written — all before any training.

## Double-counting guardrails (carried forward)

- Endogenous learning (via M1's b) must NOT be combined with an exogenous
  declining cost curve for the same parameter; if exogenous curves are active,
  M1 is disabled.
- ML output is a downstream parameter only — it never directly determines the
  final technology mix.
- Mode A never enables learning or dynamic scrap.
- Temporal validation is mandatory for any future time-dependent candidate;
  random shuffling of future observations into training is prohibited.
