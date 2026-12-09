# MODE B APPROVAL GATES (Step 17B)

**Document:** MODE_B_APPROVAL_GATES.md  
**Status:** DECIDED — 2026-08-14  
**Governing source:** NITI Aayog Vol. 4 — Scenarios towards Viksit Bharat and Net Zero: Sectoral Insights: Industry, February 2026 (`data/external/extracted/vol4_industry.txt`)

This document FREEZES the approval decisions for the Mode B policy availability
rules. Each gate records: the approval status, the exact interpretation that was
approved, and the configuration/code that enforces it. Nothing outside the
approved interpretation is implemented.

---

## Gate A — New-Capacity Cutoff Semantics

**STATUS: APPROVED.**

Interpret "no new capacity after year X" as:

```
NCAP[i, t] = 0  for all t > X
```

Existing installed capacity remains allowed to operate until its documented
retirement/natural lifetime (the capacity-evolution constraints treat existing
capacity separately; a NCAP upper-bound of 0 never retires or curtails existing
plant).

**Enforcement:**
- `build_bounds()` in `src/steel_model/optimization/variables.py` sets
  `ub[NCAP[i,t]] = 0` for every `t > ncap_cutoff_years[i]`.
- `load_baseline_inputs()` reads `mode_b_policy.scenario_policies.<scenario>.ncap_cutoff_years`.
- Verified in `tests/test_mode_b_policy.py` (NCAP = 0 for `t > cutoff`, `inf` otherwise).

---

## Gate B — Coal-DRI-EAF Cutoff

**STATUS: NOT APPROVED.**

Do **NOT** impose the Coal-DRI-IF 2030 cutoff on Coal-DRI-EAF. Vol. 4 explicitly
identifies Coal-DRI-IF, but does not explicitly impose the same cutoff on
Coal-DRI-EAF. Coal-DRI-EAF remains unconstrained by this specific policy rule
unless new source evidence is found.

**Enforcement:**
- `configs/optimization/mode_b_policy.yaml` contains **no** `Coal-DRI-EAF`
  entry in `ncap_cutoff_years`.
- `load_baseline_inputs()` raises a `ValueError` if a `Coal-DRI-EAF` cutoff is
  ever added to `mode_b_policy.ncap_cutoff_years` (fail-loud, never silent).
- The specification record `configs/policy/mode_b_policy.yaml` marks
  `Coal-DRI-EAF` as `NOT_APPROVED`.

---

## Gate C — NZS Scrap Waypoints

**STATUS: APPROVED — Interpretation A.**

Treat Vol. 4 NZS scrap waypoints

```
20% (2025)
30% (2050)
40% (2070)
```

as **POST-SOLVE BENCHMARK DIAGNOSTICS**, not hard MILP constraints.

**Do NOT implement:**

```
ACT[Scrap-EAF, t] >= ScrapFloor[t] * Demand[t]
```

unless separately approved later.

Instead report, per waypoint year, the model scrap share vs the Vol.4 waypoint
with a `MATCH / BELOW / ABOVE` diagnostic status.

**Enforcement:**
- Waypoints live in `mode_b_policy.scrap_waypoints.NZS` (diagnostics only).
- `generate_scrap_waypoint_diagnostics()` in
  `src/steel_model/explainability/diagnostics.py` computes
  `model_scrap_share = ACT[Scrap-EAF,t] / D[t]` and classifies
  `MATCH` (±1 pp) / `BELOW` / `ABOVE`.
- No scrap-floor constraint row is ever added to the MILP.
- `mode_b_policy.explicit_non_rules.hard_scrap_floor = NOT_IMPOSED`.

---

## Gate D — Scrap Floor as Hard Constraint

**STATUS: NOT APPROVED (not required for this iteration).**
Interpretation B (hard scrap floor) is explicitly rejected until separately
approved. Vol. 4's "full availability of required scrap inputs" statement
(`line 6078`) is treated as a scenario assumption, not a licence to add floors.

---

## Gate F — Source-Supported Policy Availability Rules

**STATUS: APPROVED (staged implementation).**

Implement **only** the directly source-supported policy availability rules:

| Scenario | Rule | Vol.4 source |
|---|---|---|
| CPS | H2-DRI-EAF available from **2035** | Table 3.1 p.65 line 4006 |
| CPS | Coal-DRI-IF new-capacity cutoff after **2030** | Table 3.1 p.65 line 4009 |
| NZS | H2-DRI-EAF available from **2030** | Table 3.1 p.65 line 4021 |
| NZS | Coal-DRI-IF new-capacity cutoff after **2030** | Table 3.1 p.65 line 4024 |
| NZS | NG-DRI-EAF new-capacity cutoff after **2040** | Table 3.1 p.65 line 4018 |
| NZS | BF-BOF new-capacity cutoff after **2060** | Table 3.1 p.65 line 4013 |

**Do NOT add** (unless separately source-supported and approved):
- carbon price
- emissions cap
- Coal-DRI-EAF cutoff (Gate B)
- hard scrap floor (Gate C/D)

Green-electricity numeric parameters remain **EXTERNAL_PENDING** until numeric
source data is acquired.

**Enforcement:**
- `mode_b_policy.scenario_policies.CPS|NZS` in
  `configs/optimization/mode_b_policy.yaml`.
- `route_start_years` override `start_years` for the relevant route when the
  route is enabled; otherwise the availability window is recorded as an inert
  policy fact (route not economically enabled in this run).
- `mode_b_policy.explicit_non_rules` documents each exclusion.

---

## Implementation Contract (frozen)

1. **Freeze decisions** — this document and `configs/policy/mode_b_policy.yaml`.
2. **Tests** — `tests/test_mode_b_policy.py` covers every policy bound above.
3. **Mode A preserved exactly** — `baseline.yaml` has no `mode_b_policy` block;
   its objective remains byte-for-byte invariant (506,663.0862 M USD).
4. **Separate configuration path** — Mode B policy runs via
   `configs/optimization/mode_b_policy.yaml` (dynamic scrap + policy), invoked
   by `configs/runs/mode_b_policy_cps.yaml` and `mode_b_policy_nzs.yaml`.
5. **Official baseline unmodified** — `configs/optimization/baseline.yaml` is
   untouched.
6. **M1 not modified** — no M1 code or configuration changes.
7. **No fabricated parameters** — every policy value carries a Vol.4 line
   reference; EXTERNAL_PENDING quantities stay EXTERNAL_PENDING.

---

## Result Reporting Contract

Each Mode B policy run reports:
- solver status
- objective (M USD)
- technology mix (production share by route)
- scrap share (Scrap-EAF / demand)
- H2 share (H2-DRI-EAF / demand, "not represented" when route disabled)
- data completeness
- benchmark diagnostics (Vol.4 links + Gate C scrap waypoints)

---

## Hard Stop

After Mode B implementation and validation, STOP. Do not begin web-app or
productization work.
