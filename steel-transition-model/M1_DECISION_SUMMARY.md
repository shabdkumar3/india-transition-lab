# M1 Decision Summary

**Step**: 7B — M1 transferability, identifiability & optimizer-interface audit
**Date**: 2026-08-13
**Status**: AUDIT COMPLETE — specification frozen; implementation deferred to Step 11.

---

## Final decision

**APPROVED_AS_ELECTROLYSER_LEARNING**

M1 is approved ONLY as an electrolyser-component learning estimator
(Option A). It is NOT approved as H2-cost learning (B), H2-DRI plant learning
(C), or steel-cost learning (D) — those conflate learning with electricity
price, bespoke-asset economics, or unsupported cross-technology transfer.

## Exact learned quantity

The **electrolyser learning exponent b_elec** in
`CAPEX_elec,t = CAPEX_elec,0 × (CumCap_t / CumCap_0)^(−b_elec)`,
estimated by **OLS log-log (Wright's law)** on historical electrolyser
cost-vs-deployment data (regressor = cumulative installed capacity, GW).
`LR_elec = 1 − 2^(−b_elec)` is derived, not separately estimated.
b is a **cost vs cumulative deployment** coefficient — not cost vs
production, not per-plant scale (scale economies are a confounder).

## Exact input data

- ~20–40 historical electrolyser cost observations, 2000–2024, annual or
  project-level snapshots, global (Europe/China/US weight).
- Sources: IRENA "Green Hydrogen Cost Reduction", IEA Global Hydrogen Review,
  DOE Hydrogen Program, Schmidt et al. (2017), David et al. (2024).
- Segmented alkaline vs PEM (LR ≈ 12–18% vs 20–25%+); separately estimated
  where n ≥ 15, pooled-with-technology-indicator as fallback.
- 2019 USD basis; CAPEX in USD/kWe vs cumulative GW.

## Exact output

```
{ b_elec, LR_elec, uncertainty_interval (b_min, b_max),
  provenance = "GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO",
  source_ids, n_observations, time_span, segment,
  model_form = "OLS log-log (Wright's law)", currency_basis = "2019 USD",
  validation_metrics, mode = "MODE_B" }
```

Schema forbids any technology-mix, production, capacity, share, ACT, NCAP or
emissions field (pydantic `extra="forbid"`).

## Exact optimizer interface

- Trajectory: `CAPEX_elec,t = CAPEX_elec,0 × (CumCap_{t−1}/CumCap_0)^(−b_elec)`
  for t ≥ 2025 (Mode B); CAPEX_elec,2024 stays at the frozen IEA 452 USD/kWe
  (2019 USD).
- Consumed by the outer sequential learning loop as an input cost coefficient
  for the electrolyser component of H2-DRI-EAF; decision variables are never
  produced or modified.
- Config gating: `use_m1_electrolyser_learning` (Mode B only) mutually
  exclusive with `use_exogenous_electrolyser_cost_curve` (no double counting).

## Remaining uncertainty

- Cross-sector transfer: b is estimated on global electrolyser data and
  applied to an India scenario — provenance label
  GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO (never "Indian
  learning rate").
- Structural breaks (manual→automated manufacturing ~2015–2018, commodity
  prices, supply-chain shocks) are handled by residual diagnostics and a
  widened uncertainty interval; single-coefficient limitation documented if
  the sample cannot support segmentation.
- Conditionality: if the curated dataset fails n ≥ 15 / span ≥ 10 years per
  segment, NO fit is produced — the model falls back to the frozen IEA
  cross-section (M0 constant learning).

## Why this is (and is not) transferable

**IS transferable**: electrolyser stacks are modular, mass-manufactured
components with a well-documented Wright's-law cost-vs-deployment regularity;
they are 50–70% of H2-DRI plant CAPEX (Vogl et al. 2018), so a defensibly
estimated component learning rate materially and legitimately shapes Mode-B
H2-DRI economics — through the electrolyser component only, anchored at the
frozen IEA cost basis, without touching Vol.4 assumptions or decision
variables.

**IS NOT transferable**: electrolyser learning does NOT transfer to the shaft
furnace, EAF, gas handling, or total-plant CAPEX — those are bespoke steel
assets with no experience curve. M1 must never be applied to H2-DRI plant
CAPEX learning, H2 price learning, or steel-route learning.

---

**Answer to the Step 7B closing question** — *Exactly what quantity does M1
learn, why is it identifiable from the available data, and why is it
legitimate for that quantity to influence the steel-transition optimizer?*

M1 learns the **electrolyser-component learning exponent b_elec** — the
empirical rate at which electrolyser capital cost per kWe falls per doubling
of cumulative global installed capacity. It is identifiable because (1) the
target is a single well-defined coefficient in a log-log relationship,
(2) ~15–40 usable cost-vs-deployment observations spanning 2000–2024 exist
from authoritative public sources, and (3) temporal/walk-forward validation
can separate genuine learning from confounders (scale, redesign, commodity
prices, automation, subsidies, shocks) with an explicit uncertainty interval.
It is legitimate for the optimizer because it enters ONLY as a Mode-B cost
trajectory for the electrolyser component of H2-DRI-EAF — anchored at the
frozen IEA 2019-USD baseline, mutually exclusive with exogenous cost curves
(no double counting), disabled in Mode A, and structurally incapable of
returning technology-mix, production, capacity, or emissions quantities. The
MILP remains the decision engine; M1 supplies one better-informed input
parameter, nothing more.
