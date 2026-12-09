# UNCERTAINTY MODEL SPEC — Step 13

**Model:** India Steel Transition Model (NITI Aayog Vol.4-preserving framework)
**Status:** RECREATED 2026-08-13 from actual implementation (CHANGELOG claimed this artifact; it was missing from the repository — see STEP13_SCIENTIFIC_SANITY_AUDIT.md Finding 0.1).
**Scope:** This document specifies the uncertainty/sensitivity module exactly as implemented in `src/steel_model/uncertainty/`. It does not over-claim.

---

## 1. Purpose

The Step 13 module exposes the baseline MILP to bounded parameter variation and
reports how the objective and technology mix respond. Its purpose is **cost
sensitivity analysis under a documented, gated parameter subset** — not a
demonstration of technology robustness (see §7).

## 2. Entry points

| Module | Responsibility |
|---|---|
| `steel_model.uncertainty.registry` | Loads `configs/optimization/uncertainty_registry.yaml`; validates bounds; exposes eligible parameters. |
| `steel_model.uncertainty.sensitivity` | `apply_overrides`, `extract_scenario_metrics`, `ScenarioRunner`, robustness metric helpers, CSV/JSON exporters. |
| `steel_model.schema.provenance_policy` | Step 13 remediation: provenance gate applied to every registry intensity entering optimization coefficients. |

## 3. Parameter registry contract

Each registered parameter carries:
`parameter_id`, `base_value`, `lower_bound`, `upper_bound`, `unit`,
`provenance`, `uncertainty_basis`, `source`.

- A parameter is **OAT-eligible** only when both bounds are non-null
  (`UncertaintyRegistry.get_eligible_parameters`).
- Bounds are validated: `lower_bound <= upper_bound` (pydantic model_validator).
- Parameters without a published range (`fom_BF-BOF`, `sec_BF-BOF`,
  `sec_H2-DRI-EAF`, `scrap_collection_rate`, `b_elec`) are registered but
  **ineligible** — they never enter the OAT loop. `b_elec` is DEFERRED (M1 data
  gap); it is null and never leaks a synthetic value.

## 4. Override semantics (`apply_overrides`)

Overrides act on a deep copy of `BaselineInputs`; the source inputs are never
mutated.

| parameter_id | effect |
|---|---|
| `discount_rate` | replaces `inputs.discount_rate` |
| `price_iron_ore` / `price_scrap` | replaces the USD/t model-unit price |
| `price_natural_gas` | replaced by `value / 1.055` (USD/MBtu → USD/GJ) |
| `price_electricity` | replaces `electricity_route` USD/MWh |
| `price_hydrogen` | replaces USD/kg |
| `price_coking_coal` / `price_non_coking_coal` | replaces USD/tce model-unit price |
| `capex_<ROUTE>` | replaces that route's annualised CAPEX USD/t |

Unit strings are metadata; conversion is applied **only** through the explicit
config-driven factor/operation. Nothing is inferred from unit names.

## 5. Metrics schema (`extract_scenario_metrics`)

For an optimal run: `objective`, `technology_mix` (share of demand per route
per year), `capacity`, `production`, `H2`, `electricity`, `coal` (coking +
non-coking), `gas`, `ore`, `scrap`, `CO2`, `investment`, and (Step 13
remediation) **`data_completeness`**:

```json
{
  "existing_route_capacity_available": false,
  "route_transition_interpretability": false,
  "technology_space_completeness": "INCOMPLETE",
  "scrap_intensity": { "<route>": { "status": "...", "value": null } }
}
```

Infeasible runs return the same schema with nulls — downstream consumers can
never mistake a failed run for a result.

## 6. Scenario definitions

`ScenarioRunner.run_scenario_matrix` runs: `BASE`, `HIGH_H2_COST`,
`LOW_H2_COST`, `HIGH_ELECTRICITY_COST`, `LOW_ELECTRICITY_COST`,
`HIGH_CAPEX`, `LOW_CAPEX`, `HIGH_SCRAP_COST`, `LOW_SCRAP_COST`.
`run_oat_sensitivity` runs low/high for every OAT-eligible parameter plus BASE.

## 7. Boundaries (what this module does NOT claim)

- Only 2 of 11 eligible parameters move the objective: `price_electricity`
  and `capex_Scrap-EAF`. All others are inert because the routes they price are
  unused or — for `price_scrap` — because the Scrap-EAF scrap intensity is
  null (EXTERNAL_PENDING). See STEP13_SCIENTIFIC_SANITY_AUDIT.md §7.
- An invariant technology mix across scenarios is **cost sensitivity, not
  technology robustness**. Mix output must not be compared to Vol.4 until the
  Step 13 remediation gate (STEP13_REMEDIATION_REPORT.md) is lifted.
