# M1 Interface Specification

**Step**: 7B — M1 pre-implementation audit
**Date**: 2026-08-13
**Status**: FROZEN (specification) — interface contract for the approved
module M1 (APPROVED_AS_ELECTROLYSER_LEARNING, Option A). No training code.

This document is the exact contract between the M1 statistical module, the
configuration layer, and the downstream optimizer. It mirrors
`src/steel_model/ml/m1_spec.py` and the config flags in
`src/steel_model/schema/config.py`.

---

## 1. Purpose

M1 estimates the electrolyser **component** learning exponent b_elec from
historical electrolyser cost-vs-deployment data (OLS log-log, Wright's law).
Its output is a parameter/trajectory for the electrolyser CAPEX component of
H2-DRI-EAF (Mode B only). It never returns decision variables.

## 2. M1 output schema (exact)

```python
class M1Provenance(str, Enum):
    GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO = "GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO"

class M1Output(BaseModel):
    # learned quantity
    b_elec: float                    # learning exponent (dimensionless, > 0)
    LR_elec: float                   # = 1 - 2^(-b_elec), 0 < LR < 1
    uncertainty_interval: Tuple[float, float]   # (b_min, b_max), contains b_elec
    # provenance (mandatory, fixed enum)
    provenance: M1Provenance
    # data / fit metadata
    source_ids: List[str]            # IRENA/IEA/DOE/Schmidt/David identifiers
    n_observations: int              # fitted segment count
    time_span: str                   # e.g. "2000-2024"
    segment: str                     # "alkaline" | "pem" | "pooled_with_indicator"
    model_form: str                  # "OLS log-log (Wright's law)"
    currency_basis: str              # "2019 USD"
    # validation summary (populated at fit time)
    validation_metrics: dict
    mode: str                        # "MODE_B" (M1 disabled in Mode A)
```

Schema rules:
- `extra="forbid"` — the schema REJECTS any technology-mix, production,
  capacity, share, ACT, NCAP or emissions field (hard schema-level guarantee).
- Validators: `LR_elec == 1 - 2**(-b_elec)`; `0 < LR_elec < 1`;
  `uncertainty_interval[0] <= b_elec <= uncertainty_interval[1]`;
  `b_elec > 0`; `mode == "MODE_B"`; `n_observations >= 15` and
  `len(time_span years) >= 10` OR the output is not produced (fit refused).

## 3. Trajectory function

```
CAPEX_elec,t = CAPEX_elec,0 × (CumCap_{t−1} / CumCap_0)^(−b_elec)   for t ≥ 2025, Mode B
CAPEX_elec,2024 = 452 USD/kWe (frozen IEA 2020 central, 2019 USD)   [unchanged]
```

- `CAPEX_elec,0` is the frozen IEA 2020 electrolyser CAPEX (central 452
  USD/kWe, low 285, high 1067; 2019 USD).
- Cumulative deployment is the regressor used to ESTIMATE b and the
  cumulative-capacity state inside the outer sequential loop.
- M1 only shapes the post-2024 trajectory; the 2024 cross-section is
  invariant (Step 6 freeze).

## 4. Optimizer consumption

- The MILP consumes `CAPEX_elec,t` as an input cost coefficient for the
  electrolyser component of H2-DRI-EAF (Mode B).
- Decision variables ACT, NCAP, CAP, RCAP, shares, production and emissions
  are never produced or modified by M1.
- Learning is applied between linear MILP iterations (outer sequential loop),
  preserving linearity.

## 5. Mode A / Mode B gating (enforced in config)

`ScenarioConfig` flags (new in Step 7B):
- `use_m1_electrolyser_learning: bool = False`
- `use_exogenous_electrolyser_cost_curve: bool = False`

`ModelConfig` validator rules:
1. `MODE_A` + `use_m1_electrolyser_learning=True` → `ValidationError`
   ("M1 (electrolyser learning) cannot be enabled in Mode A").
   `MODE_A` + `use_exogenous_electrolyser_cost_curve=True` → `ValidationError`
   (Mode A reproduces the frozen Step 6 cross-section — electrolyser CAPEX
   452 USD/kWe, 2019 USD — with no time trajectory).
2. `use_m1_electrolyser_learning=True` + `use_exogenous_electrolyser_cost_curve=True`
   → `ValidationError` ("M1 and exogenous electrolyser cost curve are mutually
   exclusive — no double counting of learning").
3. `use_m1_electrolyser_learning=True` + `use_endogenous_learning=False` →
   `ValidationError` (M1 feeds the outer sequential learning loop; b_elec
   produced without the loop is incoherent).
4. Existing Mode A block for `use_endogenous_learning` and
   `use_dynamic_scrap` remains.

## 6. Double-counting block

- The two electrolyser-cost structures are mutually exclusive in config:
  BASE (exogenous trajectory) XOR LEARNING (M1). HYBRID is rejected at the
  config layer and documented in M1_TRANSFERABILITY_AUDIT.md §4.
- M1 is a single module; steel-route learning (DO_NOT_USE_ML), H2 price
  learning (frozen PriceHydrogenIndia), and H2-DRI full-plant CAPEX learning
  (Option C rejected) cannot be enabled alongside it.

## 7. Provenance

- `provenance` is fixed to
  `GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO` until India-specific
  electrolyser learning evidence exists.
- At fit time (Step 11), the fitted record is appended to
  PARAMETER_SOURCE_OF_TRUTH.md as `[ML_ESTIMATED]` rows with full metadata.

## 8. Tests (specification/config level — tests/test_ml_guardrails.py)

1. `test_m1_blocked_in_mode_a` — Mode A + M1 raises ValidationError.
   `test_exogenous_curve_blocked_in_mode_a` — Mode A + exogenous electrolyser
   cost curve raises ValidationError.
2. `test_m1_output_rejects_technology_mix` — M1Output with extra fields
   (e.g. `act_mt`, `technology_share`) raises ValidationError (extra=forbid).
3. `test_m1_output_schema_correct` — a valid M1Output round-trips with
   expected field values.
4. `test_m1_output_provenance` — provenance defaults to
   GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO and is required.
5. `test_m1_output_uncertainty_fields` — uncertainty_interval present,
   ordered, contains b_elec; LR consistency validated.
6. `test_m1_exo_endogenous_conflict_blocked` — M1 + exogenous curve together
   raise ValidationError.
7. `test_m1_requires_learning_loop` — M1 without `use_endogenous_learning`
   raises ValidationError.
8. `test_m1_allowed_in_mode_b_with_learning_loop` — valid Mode B configuration
   (M1 + endogenous learning loop) round-trips.
