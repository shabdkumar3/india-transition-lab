# UNCERTAINTY VALIDATION — Step 13

**Model:** India Steel Transition Model
**Status:** RECREATED 2026-08-13 from actual test suite (was missing despite CHANGELOG claim — see STEP13_SCIENTIFIC_SANITY_AUDIT.md Finding 0.1).
**Baseline check:** `python -m pytest -q` → **254 passed** (Step 13 remediation re-run, 2026-08-13).

---

## 1. Validation scope

Step 13 validation is split across the existing suite and the Step 13
remediation additions.

## 2. Uncertainty-module tests

| Test file | What it asserts |
|---|---|
| `tests/test_uncertainty_registry.py` | Registry loads; bounds valid; eligible vs ineligible split; ineligible parameters never enter OAT. |
| `tests/test_sensitivity.py` | `apply_overrides` semantics (incl. natural-gas ÷1.055); metrics schema for optimal and failed runs. |
| `tests/test_scenario_runner.py` | OAT + scenario matrix run end-to-end; BASE reproduced; robustness metric helpers behave. |
| `tests/test_uncertainty_regression.py` | Step 13 outputs stable; invariant mix reported as invariant; no fabricated robustness claims. |

## 3. Step 13 remediation tests (added 2026-08-13)

| Test file | What it asserts |
|---|---|
| `tests/test_provenance_gating.py` | V4/DERIVED/EXTERNAL pass; PROJECT_PROPOSAL needs explicit enablement; EXTERNAL_PENDING/UNKNOWN refuse to load without an explicit allowance or override; removing the Scrap-EAF/scrap allowance from a baseline copy raises `ValueError`; baseline objective invariance preserved through the gate. |
| `tests/test_scrap_price_path.py` | `price_scrap` is inert when the scrap intensity is null (audit finding); with a physical intensity it moves the objective by the closed-form scrap-cost difference `(P2−P1)·Σ df(t)·demand(t)`; the chain `RES_scrap = ACT·intensity` reproduces the objective delta. |
| `tests/test_step13_diagnostics.py` | Existing-route capacity surfaced (`existing_route_capacity_available=False`, `route_transition_interpretability=False`); the Task-5 interpretation wording present; technology space reported `INCOMPLETE`; Scrap-EAF flagged economically incomplete while BF-BOF/NG-DRI-EAF complete; "economically unattractive" strictly absent; the diagnostic override is provenance-visible. |
| `tests/test_step13_docs.py` | The five Step 13 documentation artifacts exist on disk (this document set). |

## 4. Invariants re-verified

- Mode A objective: **506,663.0862 M USD**, reproduced byte-for-byte through the
  provenance gate (baseline invariance).
- Mode B objective: identical to Mode A at the same frozen coefficients
  (dynamic scrap is a physical accounting enrichment; `tests/test_scrap_regression.py`).
- 254 tests passing, including all pre-existing Step 8–13 suites.

## 5. Known boundaries (what validation does NOT prove)

Passing tests assert feasibility, positivity, provenance gating and objective
invariance. They do **not** prove the physical adequacy of the technology mix —
that is exactly the gap flagged by STEP13_SCIENTIFIC_SANITY_AUDIT.md and
addressed only at the data level by STEP13_REMEDIATION_REPORT.md.
