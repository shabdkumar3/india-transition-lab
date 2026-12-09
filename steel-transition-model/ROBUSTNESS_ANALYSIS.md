# ROBUSTNESS ANALYSIS — Step 13

**Model:** India Steel Transition Model
**Status:** RECREATED 2026-08-13 from actual `data/sensitivity/` outputs (was missing despite CHANGELOG claim — see STEP13_SCIENTIFIC_SANITY_AUDIT.md Finding 0.1).

---

## 1. Definition of the metrics

The module implements three "robustness" metrics
(`src/steel_model/uncertainty/sensitivity.py`):

| Metric | Definition |
|---|---|
| `calculate_technology_presence_frequency` | fraction of feasible scenarios where a route's 2050 share ≥ 5% |
| `calculate_feasibility_rate` | feasible / total scenario runs |
| `calculate_cost_robustness` | fraction of feasible scenarios within ±15% of the BASE objective |

## 2. What the outputs actually show

`data/sensitivity/oat_results.csv` (11 parameters × low/high + BASE):

- **Technology mix is invariant:** share_Scrap-EAF = 1.0 in every run at
  2030/2050/2070; BF-BOF and NG-DRI-EAF are 0.0 in every run.
- **Only 2 parameters move the objective:** `price_electricity`
  (479,547 low → 588,010 high) and `capex_Scrap-EAF`
  (446,406 low → 566,920 high). BASE = 506,663.0862 M USD.
- `discount_rate` moves the objective (850,294 @ 0.05 → 303,281 @ 0.12) but is
  pure present-value scaling with an unchanged mix.
- **8 parameters are inert** (objective identical to BASE): `price_iron_ore`,
  `price_scrap`, `price_natural_gas`, `price_hydrogen`, `price_coking_coal`,
  `price_non_coking_coal`, `capex_BF-BOF`, `capex_NG-DRI-EAF`.

`data/sensitivity/scenarios_results.csv` mirrors this: every scenario corners
onto 100% Scrap-EAF.

## 3. Interpretation (mandatory)

1. **Invariance is NOT robustness.** An invariant technology mix across
   scenarios, produced by a linear least-cost LP with an unconstrained route,
   is a **degenerate corner solution**, not a robust optimum.
2. **Inert parameters are diagnostic signals.** In particular, an inert
   `price_scrap` (200–300 USD/t) is the direct signature that the Scrap-EAF
   scrap intensity is null (EXTERNAL_PENDING) and the scrap cost term is
   absent. STEP13_SCIENTIFIC_SANITY_AUDIT.md §1 proves the mix flips to 100%
   BF-BOF (objective 1,377,757 M USD) as soon as a physical scrap intensity
   (1.08 t/t) is injected.
3. The `technology_presence_frequency` = 1.0 for Scrap-EAF and 0.0 for the
   other routes must therefore be reported as "Scrap-EAF is the unconstrained
   least-cost corner of an incomplete route subset", never as "Scrap-EAF is
   robust".

## 4. Post-remediation reporting requirement

Every future Step 13 run must attach `data_completeness`
(`existing_route_capacity_available`, `route_transition_interpretability`,
`technology_space_completeness`, per-route `scrap_intensity`) to its metrics so
the reader can see the gating state without re-deriving it. The diagnostic
override run (`configs/optimization/diagnostic_scrap_intensity.yaml`) is the
canonical sensitivity probe for the missing scrap term.
