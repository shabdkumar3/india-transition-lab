# STEP 13 REMEDIATION REPORT

**Model:** India Steel Transition Model (NITI Aayog Vol.4-preserving framework)
**Date:** 2026-08-13
**Status:** REMEDIATION COMPLETE. Scientific classifications from STEP13_SCIENTIFIC_SANITY_AUDIT.md are UNCHANGED — the 100% Scrap-EAF result remains NOT interpretable; this report makes the data gating provenance-visible, corrects documentation, and adds diagnostic + regression coverage. **Step 14 has NOT been started.**

**Hard stops observed:** no parameters invented, Vol.4 untouched, M1 untouched, no false robustness claims introduced.

---

## 1. Root cause of the 100% Scrap-EAF result

The control MILP corners onto Scrap-EAF because its effective per-tonne cost is
≈ **112.11 USD/t** vs ≈ **304.86** (BF-BOF) and ≈ **440.16** (NG-DRI-EAF). That
cost is only that low because two cost terms are structurally absent:

1. **Scrap charge intensity for Scrap-EAF is NULL** (`Scrap-EAF/scrap`,
   `value: null`, provenance `EXTERNAL_PENDING`). The `RES_scrap` cost term
   enters as 0, so the ≈ 250 USD/t × 1.05–1.15 t/t scrap cost (≈ 262–288
   USD/t) does not exist.
2. **VOM is 0 for every route** (EXTERNAL_PENDING).

The mix is a **degenerate corner of a restricted 3-route LP**, not an economic
conclusion. Injecting a physical scrap intensity (1.08 t/t) flips 2050 to 100%
BF-BOF (objective 1,377,757.03 vs 506,663.09 M USD).

## 2. Provenance bug (Task 1) — RESOLVED

**Bug:** `resource_registry.get_intensity_value` returned the stored value
regardless of provenance, while its docstring implied EXTERNAL_PENDING/UNKNOWN
return `None`. EXTERNAL_PENDING records retaining a working value (BF-BOF ore
1.45, NG-DRI ore 1.40) silently entered the cost basis; null records entered as
0. The loader did not enforce the registry's own "must not enter production
model as [V4]" rule.

**Fix:**
- New policy module `src/steel_model/schema/provenance_policy.py`:
  - optimization-eligible: `V4, TIMES, DERIVED, EXTERNAL`;
  - conditional: `PROJECT_PROPOSAL` (needs `allow_proposal_parameters: true`);
  - not eligible: `EXTERNAL_PENDING, UNKNOWN` (need an explicit allowance or
    override, otherwise **the load fails loudly** — never a silent zero);
  - `resolve_intensity` returns a provenance-visible `IntensityGateDecision`.
- `load_baseline_inputs` gates **every** intensity and emissions record; a
  missing allowance raises an aggregated `ValueError` listing each violation.
- Structurally absent records (no registry claim) are surfaced as `absent` —
  coefficient 0 is the physical default, surfaced not fabricated.
- Configs now carry a `provenance_gating` block (`baseline.yaml`,
  `mode_b_dynamic_scrap.yaml`) with exactly 4 explicit allowances:
  `BF-BOF/iron_ore`, `BF-BOF/coking_coal`, `NG-DRI-EAF/iron_ore`,
  `Scrap-EAF/scrap`.
- `resource_registry.get_intensity_value` docstring corrected: it returns the
  raw stored value; **provenance eligibility is enforced at the optimization
  layer** (behavior unchanged).
- Baseline objective invariance verified through the gate: **506,663.0862**
  (no coefficient changed).

## 3. Scrap-intensity diagnostic path (Task 2) — ADDRESSED

New `configs/optimization/diagnostic_scrap_intensity.yaml`: a byte-for-byte
baseline copy plus one `provenance_gating.intensity_overrides` entry
(`Scrap-EAF/scrap = 1.08`, provenance `EXPLICIT_DIAGNOSTIC_OVERRIDE`). The
counterfactual that previously required an in-memory edit is now reproducible
from config and is provenance-visible in every result and in
`data_limitations`. It is **never** a frozen scientific fact.

## 4. Scrap price path (Task 3) — RESOLVED

`price_scrap` was inert in OAT because the scrap intensity was null. New tests
(`tests/test_scrap_price_path.py`) prove:
- with the null intensity, `price_scrap` does **not** move the objective;
- with a physical intensity, it moves it by the closed-form scrap-cost
  difference `(P2 − P1) × Σ df(t) × demand(t)`, and the chain
  `RES_scrap = ACT × intensity` reproduces the objective delta.

The price parameter was always present and correct; the missing **intensity
path** is what made it inert. The fix is the diagnostic override + the gate
record, not a change to `price_scrap` itself.

## 5. Existing-capacity limitation (Task 4/5) — ADDRESSED (documentation + surfacing)

The model has **no route-level existing capacity** (`existing_capacity_per_route_mt`
= 0 for all routes; the 200.333 Mt aggregate is context only). The 2024
solution therefore builds 160.3 Mt of new Scrap-EAF. Now surfaced on inputs and
every result:
- `existing_route_capacity_available = False`;
- `route_transition_interpretability = False`;
- interpretation line: *"New capacity pathway is not physically interpretable
  as a replacement of the actual 2024 Indian fleet because route-specific
  existing capacity is unresolved."*
- `data_completeness` block in every scenario/OAT metrics payload.

**Mode A scrap availability:** there is no physical scrap availability
constraint in Mode A (dynamic scrap is the Mode B gate). This remains a
documented limitation — it was not silently patched.

## 6. Missing route economics / technology-space completeness (Task 6) — ADDRESSED

Coal-DRI-EAF, Coal-DRI-IF and H2-DRI-EAF remain EXTERNAL_PENDING on full-plant
economics and are excluded from the costed baseline. Now every result carries
`technology_space_completeness = "INCOMPLETE"` and an interpretation line
stating that mix results are conditional on the enabled subset. H2 = 0 remains
a "not represented" data limitation, never an economic rejection.

## 7. Corrected data gating (summary of new fields)

| Field | Baseline (control) | Diagnostic | Mode B |
|---|---|---|---|
| objective (M USD) | 506,663.09 | 1,377,757.03 | 506,663.09 |
| 2050 mix | 100% Scrap-EAF | 100% BF-BOF | 100% Scrap-EAF |
| scrap 2050 (Mt) | 0 (term absent) | 93.6 | — |
| `Scrap-EAF/scrap` gate status | `pending_allowance` (None) | `value_override` (1.08) | `pending_allowance` (None) |
| `economically_complete[Scrap-EAF]` | False | True | False |
| `technology_space_completeness` | INCOMPLETE | INCOMPLETE | INCOMPLETE |
| `route_transition_interpretability` | False | False | False |
| gate allowances | 4 (explicit) | 4 + 1 override | 4 (explicit) |

## 8. Tests

`python -m pytest -q` → **275 passed** (254 pre-existing + 21 new).

| Test file | Coverage |
|---|---|
| `test_provenance_gating.py` | gate policy units; loader enforcement; removing an allowance fails loudly; baseline invariance; no silent zero |
| `test_scrap_price_path.py` | inert `price_scrap` with null intensity; closed-form price-path response; chain reproduction |
| `test_step13_diagnostics.py` | existing-capacity surfacing; Task-5 wording; technology-space INCOMPLETE; economically-complete flags; "economically unattractive" strictly absent; diagnostic override provenance-visible |
| `test_step13_docs.py` | the five Step 13 docs exist and are non-empty |

Pre-existing wording invariants preserved: interpretation keeps
"external_pending" / "not represented" / "model enrichment" / "imports are
excluded"; Mode B objective == Mode A == 506,663.0862.

## 9. Documentation reconciliation (Task 7)

The five artifacts claimed by CHANGELOG.md did not exist. Recreated from actual
code/data at repo root: `UNCERTAINTY_MODEL_SPEC.md`,
`UNCERTAINTY_DATA_REGISTER.md`, `UNCERTAINTY_VALIDATION.md`,
`ROBUSTNESS_ANALYSIS.md`, `STEP13_COMPLETION_REPORT.md`. All reference the real
implementation; none over-claim.

## 10. Remaining data gaps (UNCHANGED — the audit's classifications stand)

1. **Sourced Scrap-EAF scrap intensity** — the single largest driver of the
   current result; provably flips the mix.
2. **Physical scrap availability mechanism in mix runs** (Mode B dynamic scrap
   is ready but gated off in the Step 13 control).
3. **Full-plant economics for Coal-DRI-EAF, Coal-DRI-IF, H2-DRI-EAF**.
4. **Route-level existing capacity / vintages** (free fleet replacement in 2024).

## 11. Pre-Step-14 gate (binding)

Step 14 (Vol.4 benchmark comparison) MUST NOT proceed until items 1–4 of §10
are resolved with sourced data AND the provenance gate is satisfied (it is, as
of this report). A new Step 13 run can be produced at any time and must be
reported as **cost sensitivity under a gated, incomplete parameter subset**,
attaching the `data_completeness` payload.

## 12. Verification commands

```
python -m pytest -q                          # 275 passed
python -c "import steel_model; print('ok')"
python -c "from steel_model.optimization.model import load_baseline_inputs, BaselineMILP; \
  i=load_baseline_inputs('configs/optimization/baseline.yaml'); \
  r=BaselineMILP(i).solve(); print(r.objective_value)"          # 506663.09
python -c "from steel_model.optimization.model import load_baseline_inputs, BaselineMILP; \
  i=load_baseline_inputs('configs/optimization/diagnostic_scrap_intensity.yaml'); \
  r=BaselineMILP(i).solve(); print(r.objective_value)"          # 1377757.03, 100% BF-BOF
```
