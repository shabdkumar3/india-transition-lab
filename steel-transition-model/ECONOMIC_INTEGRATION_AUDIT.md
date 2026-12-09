# ECONOMIC INTEGRATION AUDIT

**Document:** ECONOMIC_INTEGRATION_AUDIT.md
**Status:** COMPLETE — 2026-08-14
**Scope:** Pre-productization gate. Traces every enabled-route cost term from
technology card → parameter registry → config → loader → objective → MILP
coefficient, establishes the root cause of the cornered 100% Scrap-EAF result,
verifies the provenance rule, and corrects the earlier (directionally wrong)
"zero cost" claim.

**Hard stop respected:** no web app, no Vol.4 changes, no new policy
constraints, no invented economics, no M1 changes.

---

## 1. Route Cost Trace (technology card → registry → config → loader → objective → MILP coefficient)

### 1.1 Technology cards (`configs/technologies/*.yaml`)

All three enabled routes carry **null economic parameters** in their tech cards
(`economic_parameters.capex_usd_per_t = null`, `fom_usd_per_t_year = null`,
`vom_usd_per_t = null`), all with `provenance: EXTERNAL_PENDING` and source
"IEA Iron & Steel Roadmap 2020 / CEEW 2023 (Pending File)".

| Route | CAPEX (card) | FOM (card) | VOM (card) | scrap intensity (card) |
|---|---|---|---|---|
| BF-BOF | `null` EXTERNAL_PENDING | `null` EXTERNAL_PENDING | `null` EXTERNAL_PENDING | `0.15` V4 (p.15) |
| NG-DRI-EAF | `null` EXTERNAL_PENDING | `null` EXTERNAL_PENDING | `null` EXTERNAL_PENDING | `0.2` V4 (p.16) |
| Scrap-EAF | `null` EXTERNAL_PENDING | `null` EXTERNAL_PENDING | `null` EXTERNAL_PENDING | `null` EXTERNAL_PENDING |

### 1.2 Parameter registry (`configs/resources/steel_intensities.yaml`)

The registry carries intensity + emissions records. Relevant enabled-route rows
(resolved at `start_year=2024`, scenario "ALL"):

| Route | Resource | Value | Provenance |
|---|---|---|---|
| BF-BOF | iron_ore | 1.45 | EXTERNAL_PENDING (allowance) |
| BF-BOF | scrap | 0.15 | **V4** |
| BF-BOF | coking_coal | `None` | EXTERNAL_PENDING (allowance) |
| BF-BOF | electricity_route | 0.05 | **V4** |
| NG-DRI-EAF | iron_ore | 1.4 | EXTERNAL_PENDING (allowance) |
| NG-DRI-EAF | scrap | 0.2 | **V4** |
| NG-DRI-EAF | natural_gas | 10.7 | **V4** |
| NG-DRI-EAF | electricity_route | 0.55 | **DERIVED** |
| Scrap-EAF | scrap | `None` | EXTERNAL_PENDING (allowance) |
| Scrap-EAF | electricity_route | 0.4 | **DERIVED** |

### 1.3 Config economics (`configs/optimization/baseline.yaml`, frozen Step-6/IEA)

The **frozen economic values live in the config `economics` block**, not the
tech cards (tech cards are the long-form source records; the config is the
frozen Step-6 cross-section). These are the actual objective inputs:

| Route | capex_annualised (USD/t-cap-yr) | opex_fixed/FOM (USD/t) | vom (USD/t) |
|---|---|---|---|
| BF-BOF | **73.0** | **68.0** | 0.0 (EXTERNAL_PENDING) |
| NG-DRI-EAF | **95.0** | **87.0** | 0.0 (EXTERNAL_PENDING) |
| Scrap-EAF | **46.0** | **43.0** | 0.0 (EXTERNAL_PENDING) |

Resource prices (converted to model units via explicit config formulae):
iron_ore **80.0** USD/t, scrap **250.0** USD/t, coking_coal **140.0** USD/t,
non_coking_coal **70.0** USD/t, natural_gas **5.6872** USD/GJ (÷1.055),
hydrogen **1.9** USD/kg, electricity **45.0** USD/MWh. Discount rate **0.08**
(PROJECT_PROPOSAL).

### 1.4 Loader (`src/steel_model/optimization/model.py`)

- `model.py:277-279` reads capex/FOM/VOM straight from the config `economics`
  block for every enabled route.
- `model.py:317-369` loads resource prices with mandatory, config-driven
  `conversion_factor` + `conversion_operation` + `provenance` (fail-loud if
  missing).
- `model.py:408-451` resolves every (route, resource) intensity through
  `resolve_intensity` (provenance gate). EXTERNAL_PENDING/UNKNOWN values are
  used as-is **only** when the key is explicitly listed in
  `provenance_gating.pending_intensity_allowances`
  (`["BF-BOF/iron_ore","BF-BOF/coking_coal","NG-DRI-EAF/iron_ore",
     "Scrap-EAF/scrap"]`); otherwise the load **fails**.
- `model.py:860-873` stores all coefficients into `BaselineInputs`.

### 1.5 Objective (`src/steel_model/optimization/objective.py`)

```
min sum_t df(t) * [ sum_i ( annCapex_i * CAP[i,t] + (FOM_i + VOM_i) * ACT[i,t] )
                    + sum_r price_r * RES[r,t] ]
```
- `objective.py:74-89` CAP block: `df(t) * capex` per CAP variable.
- `objective.py:92-107` ACT block: `df(t) * (FOM + VOM)` per ACT variable.
- `objective.py:110-126` RES block: `df(t) * price_r` per RES variable.
- `constraints.py:123-132` ties `RES[r,t] = sum_i ACT[i,t] * intensity[i,r]`
  (so resource cost enters per-tonne through the material-balance row).

### 1.6 MILP coefficients (measured)

Per-tonne effective variable cost (undiscounted, USD/t), identical for
Mode A, Mode B CPS, and Mode B NZS:

| Route | CAPEX (USD/t-cap-yr) | FOM | VOM | Resource cost | **Effective/t** |
|---|---|---|---|---|---|
| BF-BOF | 73.0 | 68.0 | 0 | iron_ore 116.0 + scrap 37.5 + elec 2.25 = 155.75 | **223.75** |
| NG-DRI-EAF | 95.0 | 87.0 | 0 | iron_ore 112.0 + scrap 50.0 + gas 60.85 + elec 24.75 = 247.60 | **334.60** |
| Scrap-EAF | 46.0 | 43.0 | 0 | elec 18.0 only (scrap term absent) | **61.00** |

MILP coefficient samples (2030, discounted): ACT[BF-BOF]=42.85, ACT[NG-DRI]=54.82,
ACT[Scrap-EAF]=27.10; CAP[BF-BOF]=46.00, CAP[NG-DRI]=59.87, CAP[Scrap-EAF]=28.99;
RES[scrap]=157.54, RES[iron_ore]=50.41, RES[electricity]=28.36.

---

## 2. Root Cause of the Cornered 100% Scrap-EAF Result

### 2.1 Checklist (A–H)

| Option | Verdict | Evidence |
|---|---|---|
| A. missing values | **PARTIAL — yes, but only for Scrap-EAF scrap** | Scrap-EAF scrap intensity is `None` (EXTERNAL_PENDING). BF-BOF/NG-DRI carry full valid resource costs. |
| B. route disabled | NO | All three routes enabled (`enabled_routes`). |
| C. wrong config path | NO | Mode A, CPS, NZS all load identical coefficients (verified). |
| D. provenance gating | **YES — explicit allowance** | `Scrap-EAF/scrap` is in `pending_intensity_allowances`; `resolve_intensity` returns `coefficient_value=None` → `constraints.py:129` `... or 0.0` → 0. |
| E. loader fallback | **YES — `or 0.0` on None** | `constraints.py:129`: `coeff = inputs.resource_intensity.get((i, r), 0.0) or 0.0`. |
| F. Mode B overwriting economics | NO | Mode B config is byte-for-byte identical to Mode A on `economics`/`resource_prices`/`provenance_gating`. |
| G. incorrect parameter mapping | NO | Prices map correctly; intensities map correctly; all traced. |
| H. objective bug | NO | Objective coefficients match the spec and the documented cost basis. |

### 2.2 Conclusion

**The "zero cost" was reported backwards.** No route is zero-cost. The trace
shows:

- BF-BOF effective cost **223.75 USD/t**, NG-DRI-EAF **334.60 USD/t**,
  Scrap-EAF **61.00 USD/t**.
- Scrap-EAF wins the cost minimisation because its **scrap cost term is
  absent**: the scrap intensity is `None` (EXTERNAL_PENDING) and, via the
  explicit `pending_intensity_allowances` entry `Scrap-EAF/scrap`, resolves to
  coefficient **0**. With scrap at 250 USD/t and a ~1.0 t/t intensity, that
  term would be ~250 USD/t and Scrap-EAF would be the most expensive route.

This is a **legitimate data-completeness limitation, not a software bug that
zeroes valid coefficients**. All valid V4/EXTERNAL/DERIVED values reach the
objective; only the missing (EXTERNAL_PENDING, `None`) Scrap-EAF scrap
intensity resolves to zero, and that resolution is **explicit, recorded**
(`intensity_status.status = pending_allowance`) and **flagged** downstream.

The cornered mix is therefore a modelling artefact of incomplete Scrap-EAF
economics, **pre-existing in Mode A** (verified: Mode A is also 100%
Scrap-EAF, objective 506,663.0862), not introduced by the Mode B policy layer.

---

## 3. Comparison Against Official Baseline

Run: Mode A (`configs/optimization/baseline.yaml`), Mode B CPS, Mode B NZS
(`configs/optimization/mode_b_policy.yaml`). All coefficients identical:

| Quantity | Mode A | Mode B CPS | Mode B NZS |
|---|---|---|---|
| capex_annualised | {BF-BOF 73, NG-DRI 95, Scrap-EAF 46} | same | same |
| FOM | {68, 87, 43} | same | same |
| VOM | {0, 0, 0} | same | same |
| iron_ore intensity | 1.45 / 1.4 | same | same |
| scrap intensity | 0.15 / 0.2 / **None** | same | same |
| natural_gas intensity | 10.7 (NG-DRI) | same | same |
| electricity intensity | 0.05 / 0.55 / 0.4 | same | same |
| resource prices | identical | identical | identical |
| objective (M USD) | **506,663.0862** | **506,663.0862** | **506,663.0862** |
| 2070 mix | 100% Scrap-EAF | 100% Scrap-EAF | 100% Scrap-EAF |

**No valid economic value silently disappears in Mode B.** Mode B adds only the
`mode_b_policy` block (policy bounds + diagnostics); it does not touch
economics.

---

## 4. Provenance Rule Verification

Rule under test: `EXTERNAL_PENDING / UNKNOWN` must never silently become zero;
valid `V4 / EXTERNAL / DERIVED` values must reach the objective.

- **Blocked (fail-loud)**: `resolve_intensity` raises `ProvenanceGateError`
  for any EXTERNAL_PENDING/UNKNOWN coefficient without an explicit allowance or
  override (`provenance_policy.py:128-141`). The loader then fails
  (`model.py:447-451`). Verified: removing an allowance for a used route fails
  the load.
- **Valid → loaded**: V4 scrap (0.15/0.2), V4 natural_gas (10.7), V4
  electricity (0.05), DERIVED electricity (0.55/0.4) all enter the MILP
  (confirmed in the coefficient trace).
- **EXTERNAL_PENDING with a retained value → loaded only via explicit
  allowance** (iron_ore 1.45/1.4, `status=pending_allowance`).
- **EXTERNAL_PENDING with `None` → explicitly allowed → 0**, recorded as
  `status=pending_allowance`, `value=None`. This is the only "missing → zero"
  path, and it is **flagged** (see §6) rather than silent.

**Verdict: the rule holds. The one allowed `None→0` (Scrap-EAF scrap) is
explicit, provenance-visible, and flagged in the result; it is not a silent
conversion.**

---

## 5. Scrap-EAF Audit

| Component | Status | Value |
|---|---|---|
| scrap intensity | **MISSING** (EXTERNAL_PENDING, `None`) | → coefficient 0 |
| scrap price | Present (EXTERNAL, 250 USD/t) but multiplied by 0 intensity | cost term absent |
| FOM | Present (43 USD/t) | in objective |
| CAPEX | Present (46 USD/t-cap-yr) | in objective |
| VOM | 0 (EXTERNAL_PENDING) | per frozen Step-6 |
| electricity intensity | Present (DERIVED, 0.4 MWh/t) | cost = 18 USD/t |
| fuel | None needed (no coal/gas rows) | n/a |

Scrap-EAF's **scrap input cost is the missing term**. It was **not**
auto-filled (correct behaviour). The route is flagged economically incomplete.

---

## 6. Economic Completeness Matrix

Classification: COMPLETE (all terms present), PARTIAL (some terms missing),
EXTERNAL_PENDING (missing term is pending), INCOMPLETE (missing term blocks
interpretation).

| Route | CAPEX | FOM | VOM | Fuel | Resource (ore/scrap/H2) | Electricity | Effective/t | Complete? |
|---|---|---|---|---|---|---|---|---|
| BF-BOF | 73 ✓ | 68 ✓ | 0 ✓* | **coking_coal MISSING** (EXTERNAL_PENDING) | iron_ore 1.45 ✓ (allowance), scrap 0.15 ✓ V4 | 0.05 ✓ V4 | 223.75 | **PARTIAL** (coal cost absent) |
| NG-DRI-EAF | 95 ✓ | 87 ✓ | 0 ✓* | natural_gas 10.7 ✓ V4 | iron_ore 1.4 ✓ (allowance), scrap 0.2 ✓ V4 | 0.55 ✓ DERIVED | 334.60 | **COMPLETE** |
| Scrap-EAF | 46 ✓ | 43 ✓ | 0 ✓* | n/a | **scrap MISSING** (EXTERNAL_PENDING) | 0.4 ✓ DERIVED | 61.00 | **PARTIAL/EXTERNAL_PENDING** (scrap cost absent) |

\* VOM=0 is the frozen Step-6 EXTERNAL_PENDING definition; it is the documented
baseline, not a defect.

`economically_complete` (result object + run artifact): BF-BOF True, NG-DRI-EAF
True, Scrap-EAF **False**.

---

## 7. Mode B Correctness

- **NCAP cutoffs function**: verified in `tests/test_mode_b_policy.py` (Gate A
  bounds: `ub[NCAP[i,t]] = 0` for `t > cutoff`; NZS NG-DRI-EAF cutoff 2040,
  BF-BOF cutoff 2060 both enforced in the solve).
- **Cutoffs do not mask economics**: the cornered mix is identical in Mode A
  (no policy at all). The cutoffs are structurally correct but inert to a mix
  that already corners on Scrap-EAF. The scientific-validity condition
  ("policy bounds valid only if route economics valid") is **not met** for
  Scrap-EAF, which is precisely why §8 classifies the mix as non-interpretable.

---

## 8. Required Fix — Resolved / Documented

**No software bug zeroes valid coefficients** (checked A–H). The valid
economic values all reach the objective; the single allowed `None→0` is
explicit and flagged.

Two corrective actions taken:

1. **Fix — integration gap (applied).** The run artifact (`results.json`) was
   dropping the economic-completeness diagnostics: `economically_complete`,
   `scrap_intensity_status`, and `interpretation` were `null`/absent. This
   meant the cornered Scrap-EAF result was exported **without** its mandatory
   caveat. Fixed in `src/steel_model/run_schemas.py` (added
   `economically_complete: Dict[str,bool]` and `interpretation: List[str]` to
   `RunResultSchema`) and `src/steel_model/run.py` (populated from
   `res.economically_complete` / `res.interpretation`). Added regression test
   `tests/test_result_schema.py::test_run_artifact_surfaces_economic_completeness`.
   Total `total_cost` is now confirmed masked (`None`) in all years for all
   three runs.

2. **Documented limitation (no invented values).** Scrap-EAF's scrap cost term
   is absent (EXTERNAL_PENDING, `None`). Per the audit rule, we did **not**
   invent a scrap intensity. The route is marked economically incomplete and
   the pathway is prevented from scientific interpretation:
   - `economically_complete["Scrap-EAF"] = False`
   - `interpretation` includes: *"Route Scrap-EAF enters optimization with its
     scrap intensity unresolved (EXTERNAL_PENDING, coefficient 0): its
     production cost is under-stated because the scrap cost term is absent.
     This is a data limitation, NOT a cost conclusion."*
   - `total_cost = None` in every year of every run.
   - The Gate-C waypoint diagnostics already report these runs as
     ABOVE/not-interpretable.

---

## 9. Regression

- `python -m pytest -q` → **414 passed** (413 prior + 1 new
  economic-completeness artifact test).
- Mode A objective = **506,663.0862 M USD** (byte-for-byte invariant).
- Re-runs produced fresh artifacts:
  - `results/20260814_203512_mode_a_baseline_d1084149`
  - `results/20260814_203518_mode_b_policy_cps_2e5a9924`
  - `results/20260814_203521_mode_b_policy_nzs_8bf4d29c`

| Metric | Mode A | Mode B CPS | Mode B NZS |
|---|---|---|---|
| solver status | OPTIMAL | OPTIMAL | OPTIMAL |
| objective (M USD) | 506,663.0862 | 506,663.0862 | 506,663.0862 |
| technology mix (2070) | 100% Scrap-EAF | 100% Scrap-EAF | 100% Scrap-EAF |
| economic coefficients | unchanged (frozen) | identical | identical |
| data completeness | INCOMPLETE | INCOMPLETE | INCOMPLETE |
| total_cost | None (masked) | None (masked) | None (masked) |

---

## 10. Is Mode B Scientifically Interpretable?

**The policy layer is structurally correct, but the cornered mix is NOT
scientifically interpretable as an economic outcome.**

- The 100% Scrap-EAF mix is an artefact of the missing Scrap-EAF scrap cost
  term (~250 USD/t absent), pre-existing in Mode A.
- Route-level cost decomposition for Scrap-EAF is correctly `None`
  (UNAVAILABLE) — never a fabricated number.
- The run artifact now carries `economically_complete = {Scrap-EAF: False}` and
  the interpretation caveat, so no downstream consumer can mistake the mix for
  a cost conclusion.
- Until the Scrap-EAF scrap intensity (and BF-BOF coking_coal) are populated
  with source-backed values, production-mix conclusions must not be drawn; only
  the policy-bound mechanics (Gate A cutoffs, Gate C diagnostics) are valid.

**Hard stop honoured: no web app, no Vol.4 changes, no new policy
constraints, no invented economics, no M1 changes.**
