# UNCERTAINTY-BOUNDED PATHWAY STUDY — INDIA STEEL TRANSITION MODEL

**Step 18 · Final Report**

**Date:** 2026-08-14
**Scope:** How the three remaining *unresolved* empirical parameters affect
pathway conclusions under the Vol.4-consistent Mode B policy scenarios (CPS / NZS).
**Deliverables:** this report · `data/uncertainty/pathway_scenarios.csv` ·
`data/uncertainty/pathway_scenarios.json` · `data/uncertainty/robustness_metrics.json`
· plots: `technology_range.png`, `h2_range.png`, `co2_range.png`,
`investment_range.png`, `cost_range.png`.

---

## 1. Purpose and scientific contract

The objective of this study is **not** to create a new optimizer, new ML, or new
MILP mathematics. It is to determine how the remaining unresolved empirical
parameters affect pathway conclusions, and to classify which conclusions are
stable versus which depend on still-unresolved evidence.

Rule Zero is respected throughout: **no parameter is frozen**. The three
dimensions are exercised only as source-supported *scenario bounds* or *discrete
scenario alternatives*, each carrying explicit provenance. The official Mode A
baseline (**506,663.0862 M USD**) is re-verified, never modified.

| Frozen decision | Status |
|---|---|
| Scrap-EAF scrap intensity | SCENARIO BOUNDS ONLY (no base promoted) |
| Coal-DRI-IF DRI charge ratio | DISCRETE SCENARIO ALTERNATIVES (no base) |
| Existing fleet (per-route) | SCENARIO CONSTRUCTIONS with disclosure |
| Coal-DRI-EAF | DEFERRED — never enabled (no defensible charge value) |
| H2-DRI-EAF | EXTERNAL_PENDING — H2 = 0 is a representation limit |
| Official Mode A baseline | Re-verified: **506,663.08615429624 M USD** |

---

## 2. Three uncertainty dimensions

### 2.1 Scrap-EAF scrap intensity (t/t steel)

| Level | Value | Basis |
|---|---|---|
| `SCRAP_LOW` | 1.0 t/t | physical lower bound for pure-scrap EAF |
| `SCRAP_HIGH` | 1.15 t/t | source-supported upper working value |

**No `SCRAP_BASE`.** 1.08 is diagnostic-only; the 92.5% EAF yield is not
source-backed; worldsteel 0.88/0.71 describe the *blended* recycled-EAF route
(boundary mismatch) and are **not** used.

### 2.2 Coal-DRI-IF DRI charge ratio (t DRI / t steel)

| Alternative | Value | Source |
|---|---|---|
| `DRI_IBM` | 0.40 | IBM IMYB 2022 — IF metallic charge ~40% DRI |
| `DRI_CEEW` | 0.875 | CEEW 2024 cluster survey — IF DRI + other ~87.5% |

The two sources **conflict**; neither 0.61 nor 0.80 is promoted. Per-tonne-DRI
coal/ore intensities use the midpoint **1.5** of the CEEW source-supported range
1.4–1.6 (disclosed construction value). Derived per-tonne-steel intensities are
scenario constructions, never frozen.

Coal-DRI-IF is enabled **only** in DRI scenarios using the documented CEEW
EXTERNAL full-plant economics (`external_parameter_freeze.yaml`: capex 61.5,
opex 26.0 USD/t; availability 0.85 `PROJECT_PROPOSAL`). This is a scenario
exercise, not a freeze.

### 2.3 Existing fleet scenarios (Mt, per route)

| Fleet | BF-BOF | NG-DRI-EAF | Scrap-EAF | Basis |
|---|---|---|---|---|
| `FLEET_CONSERVATIVE` | 57.9 | 0.0 | 36.61 | documented plants only (SAIL 19.676 + RINL 7.3 + Tata 20.6 + JSPL 9.6 + NMDC 3.0); JSW excluded as PROJECT_PROPOSAL |
| `FLEET_CENTRAL` | 95.8 | 9.0 | 27.61 | GSI/MoS Sept-2024 BF hot-metal capacity (55 BF units, FY23-24); AM/NS Hazira 9.0 |
| `FLEET_ALTERNATIVE` | 112.7 | 9.0 | 27.61 | central +15% BOF scrap interpretation of hot-metal basis |

Every fleet scenario discloses source, derivation, coverage and remaining
unknown in `pathway_scenarios.json` (`fleet_disclosure`). The route-level fleet
split remains unresolved: `existing_capacity_data_available = False` and
`route_transition_interpretability = False` are preserved honestly. Aggregate
200.333 Mt (JPC FY2024-25 crude capacity) is carried as documented context only
(never used as a split). All scenarios exercise fleet through configuration
(`SurvivingExisting`), with no change to the MILP mathematics.

---

## 3. Scenario matrix and execution

**Design:** for each policy (CPS, NZS) × 2 scrap levels × 2 DRI alternatives ×
3 fleet scenarios = **12 valid scenarios per policy** (24 total), plus 2
CONTROL runs (no uncertainty overrides) anchoring the comparison = **26 runs**.

**Dynamic scrap gate (deliberate, documented):** the Step 9 dynamic-scrap module
has near-empty historical cohorts (only 2021/2022), zero import allowance, and
PROJECT_PROPOSAL collection/yield parameters: with any positive scrap intensity
injected, its scrap-balance constraint is infeasible, which would answer nothing
about the dimensions under test. It is therefore disabled in the scenario family
(exactly as the established diagnostic config does), while the Mode B policy
rules (Gate A / C / F) still apply. With null scrap intensity the scrap balance
was vacuous anyway, so CONTROL runs reproduce the official baseline **exactly**:

```
CONTROL_CPS = 506663.08615429624 M USD
CONTROL_NZS = 506663.08615429624 M USD
```

**Execution:** config-driven scenario construction → temp config → deterministic
HiGHS solve. **All 26 runs optimal** (feasibility rate 1.0 over the 24 valid
scenarios). Full suite: **449 tests pass**, including 23 new pathway tests.

---

## 4. Robustness metrics (year 2050; 24 valid, 24 feasible scenarios)

Language discipline: results are reported as *fraction of tested scenarios*,
never as probabilities.

| Technology | Presence (≥5% share) | Share mean | Share min | Share max | Fraction ≥50% (dominance) | Classification |
|---|---|---|---|---|---|---|
| BF-BOF | 1.00 | 0.749 | 0.473 | 1.000 | 0.833 | **ROBUST** |
| Coal-DRI-IF | 0.50 | 0.251 | 0.000 | 0.527 | 0.167 | **CONDITIONALLY_ROBUST** |
| Scrap-EAF | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | UNRESOLVED |
| Coal-DRI-EAF | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | UNRESOLVED |
| NG-DRI-EAF | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | UNRESOLVED |
| H2-DRI-EAF | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | UNRESOLVED |

**Cost:** mean 1,345,152; min 1,266,919; max 1,406,478 M USD; relative spread
**11.0%** across the 24 tested scenarios.

**Interpretation of the cost level:** scenario objectives (~1.27–1.41M M USD)
sit well above the 506,663 baseline because every DRI scenario *enables the
Coal-DRI-IF route* with its CEEW EXTERNAL full-plant economics — the cost jump
is driven by enabling that route (consistent with the previously documented
all-six-route candidate at 1,379,979.75 M USD), not by the scrap/fleet
perturbations per se. The CONTROL runs (route subset unchanged) reproduce the
baseline exactly.

---

## 5. Answers to study questions A–F

### A. Does Scrap-EAF remain dominant once defensible scrap-intensity scenarios are used?

**NO.** Scrap-EAF mean 2050 share is **0.000** across all 24 tested scenarios
(min 0.000, max 0.000). The 100% Scrap-EAF corner of the official baseline is a
degenerate artifact of the null scrap-cost/intensity treatment in the baseline
route subset; with any defensible scrap intensity (1.0 or 1.15 t/t) injected,
Scrap-EAF is never selected in any tested scenario. **Scrap-EAF dominance does
not survive defensible scrap-intensity bounds.**

### B. Does Coal-DRI-IF remain dominant once unresolved DRI charge assumptions are handled honestly?

**CONDITIONALLY.** Coal-DRI-IF mean 2050 share is **0.251** across tested
scenarios (min 0.000, max 0.527), present in 50% of tested scenarios and above
the 50% dominance threshold in 16.7%. The split is driven entirely by the DRI
charge alternative:
- `DRI_IBM` (0.40 charge): Coal-DRI-IF mean 2050 share ~0.5 (BF-BOF ~0.5) — the
  route is cost-competitive.
- `DRI_CEEW` (0.875 charge): Coal-DRI-IF share 0.000 — the route is priced out;
  BF-BOF supplies 100%.

This is a **scenario result, not a frozen parameter conclusion**. The conflict
between IBM and CEEW is unresolved, and the CEEW full-plant economics are
EXTERNAL, so the claim is conditional on both.

### C. Does existing-fleet uncertainty materially change the transition?

**YES — material on system cost.** Within-family objective spreads:
- `FLEET_CONSERVATIVE`: 10.56%
- `FLEET_CENTRAL`: 8.93%
- `FLEET_ALTERNATIVE`: 8.22%

All exceed the 5% materiality line. The direction is counterintuitive: as the
fleet moves CONSERVATIVE → CENTRAL → ALTERNATIVE (higher BF-BOF existing
capacity), the minimum objective rises 1.267M → 1.291M → 1.300M M USD — more
existing BF-BOF capacity does *not* lower cost within this family (surviving
capacity must be retired and replaced, and costs are co-determined by the
DRI-route economics in every scenario). **Fleet uncertainty materially moves
system cost within tested bounds** (max 10.6% within-family spread).

### D / E. Which technology conclusions remain stable under CPS and NZS?

**Identical under both policies.** BF-BOF is the only stable technology:
presence frequency **1.0**, mean 2050 share **0.7489** under CPS and under NZS
(12-scenario denominator per policy, controls excluded for consistency). The
policy difference (H2-DRI-EAF availability 2035 vs 2030) does not change the
optimal mix in any tested scenario because H2-DRI-EAF remains EXTERNAL_PENDING
(H2 = 0 everywhere) and no carbon price / emissions cap is imposed.

### F. Which conclusions depend on still-unresolved evidence?

| Conclusion | Status |
|---|---|
| Scrap-EAF non-dominance | ROBUST across tested bounds — but depends on scrap cost/intensity being resolved (dynamic scrap parameters are PROJECT_PROPOSAL) |
| BF-BOF structural role | ROBUST across tested coverage |
| Coal-DRI-IF cost-competitiveness | CONDITIONALLY_ROBUST — depends on the IBM/CEEW charge conflict **and** on CEEW EXTERNAL full-plant economics |
| Any H2 / NG-DRI / Coal-DRI-EAF conclusion | UNRESOLVED — H2-DRI-EAF EXTERNAL_PENDING; NG-DRI-EAF economics unresolved; Coal-DRI-EAF deferred |
| Route-level fleet split | UNRESOLVED — `route_transition_interpretability` stays FALSE (JPC FY25 gated) |
| Scrap availability | UNRESOLVED — dynamic scrap cohort/collection parameters are PROJECT_PROPOSAL |

---

## 6. Conclusion classification (summary)

| Technology | Classification | Evidence base |
|---|---|---|
| BF-BOF | **ROBUST** | present in 100% of tested feasible scenarios; never below 47% |
| Coal-DRI-IF | **CONDITIONALLY_ROBUST** | present in 50% of tested scenarios; DRI-charge-driven |
| Scrap-EAF | **UNRESOLVED** | 0 share in all tested scenarios (dominance does not survive bounds) |
| Coal-DRI-EAF | **UNRESOLVED** | deferred — no defensible charge value |
| NG-DRI-EAF | **UNRESOLVED** | not selected under tested coverage |
| H2-DRI-EAF | **UNRESOLVED** | EXTERNAL_PENDING — representation limit, not economic rejection |

Classification rules (no probability language): ROBUST = present ≥80% of tested
feasible scenarios and never below 5%; CONDITIONALLY_ROBUST = present 50–80%,
or always present but dipping below 5%; SENSITIVE = present <50% but non-zero in
at least one; UNRESOLVED = never selected under tested coverage.

---

## 6b. Reproduction

Regenerate everything with:

```
python scripts/step18_uncertainty_pathway.py
```

(runner in `scripts/step18_uncertainty_pathway.py`: re-verifies the official
baseline, runs the 26-scenario matrix, computes metrics, answers A–F, exports
CSV/JSON, and renders the five plots to `data/uncertainty/`.)

Run the full validation suite with:

```
python -m pytest
```

---

## 7. Verification and reproducibility

- **Baseline invariance:** official Mode A baseline re-verified in the runner
  and by `test_baseline_invariance` — **506,663.08615429624 M USD**,
  unchanged to rel 1e-9.
- **Control invariance:** both `CONTROL_*` records reproduce the baseline
  exactly (`verify_control_baselines`).
- **Reproducibility:** identical scenario re-runs produce identical objectives
  and technology mixes (deterministic HiGHS).
- **Registry as source of truth:** `pathway_uncertainty_registry.yaml` bounds
  must span every constructible scenario value; engine construction fails loudly
  on drift (`validate_registry_consistency`), tested by `test_registry_drift_is_detected`.
- **No synthetic M1 leakage:** `m1_enabled = False`; no b_elec anywhere.
- **No missing→zero:** infeasible records carry `None`, never silent zeros.
- **Full suite:** **449 tests pass** (incl. 23 new `tests/test_uncertainty_pathway.py`).
- **No science-honesty violations:** no frozen centres, no probability language,
  no fabricated values; every override carries provenance + rationale.

---

## 8. Outputs

| File | Content |
|---|---|
| `data/uncertainty/pathway_scenarios.csv` | flattened per-scenario key-year records (scenario_id, policy, scrap_level, dri_alternative, fleet_id, solver_status, objective, per-route shares 2030/2050/2070, H2/electricity/scrap/coal/gas/ore/CO2/investment) |
| `data/uncertainty/pathway_scenarios.json` | full nested records incl. parameter_overrides + fleet_disclosure |
| `data/uncertainty/robustness_metrics.json` | metrics + answers A–F |
| `data/uncertainty/plots/technology_range.png` | 2050 share range per technology |
| `data/uncertainty/plots/h2_range.png` | hydrogen use range 2030/2050/2070 |
| `data/uncertainty/plots/co2_range.png` | CO2 range 2030/2050/2070 |
| `data/uncertainty/plots/investment_range.png` | investment range 2030/2050/2070 |
| `data/uncertainty/plots/cost_range.png` | objective per scenario, coloured by policy |

---

## 9. Honest limitations

1. **Scenario bounds ≠ point estimates.** Scrap 1.0/1.15 and DRI 0.40/0.875 are
   source-supported scenario constructions, not frozen scientific truth.
2. **CEEW EXTERNAL economics for Coal-DRI-IF** are scenario-exercised; a real
   full-plant costing would change the conditional conclusion.
3. **Fleet scenarios are constructions**, not a resolved route-level split;
   hot-metal-to-crude boundary and EAF feedstock split remain gaps.
4. **Dynamic scrap is off** in the scenario family (documented infeasibility of
   the near-empty cohort module); scrap availability conclusions are therefore
   representation-limited.
5. **H2 = 0** is a representation limit (EXTERNAL_PENDING), never an economic
   rejection of hydrogen steelmaking.

**HARD STOP.** This report closes the Uncertainty-Bounded Pathway Study.
No web app / productization was undertaken.
