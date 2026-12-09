# STEP 14 COMPLETION REPORT — VOL.4 BENCHMARK RECONSTRUCTION & CONSISTENCY ASSESSMENT

**Model:** India Steel Transition Model (NITI Aayog Vol.4-preserving framework)
**Status:** COMPLETE 2026-08-13
**Scope:** reconstruct the published Vol.4 (Industry volume) outcomes and assess, explicitly and honestly, which model outcomes reproduce Vol.4, which differ, and why — data vs model structure.

---

## 1. What Step 14 delivered

1. **Vol.4 benchmark register** — `configs/benchmark/vol4_register.yaml`
   (machine-readable single source of truth; only published quantities,
   derived values marked and documented).
2. **Benchmark module** — `src/steel_model/benchmark/`
   (`vol4_register.py`, `definitions.py`, `engine.py`, `attribution.py`,
   `ablation.py`, `plots.py`).
3. **Runner** — `scripts/step14_benchmark.py` → outputs in `data/benchmark/`:
   - `v4_benchmark.csv` / `.json` — 132 comparison rows (control, Mode-B,
     diagnostic runs; 44 rows × 3 run labels) with columns
     metric / year / scenario / ours / vol4 / difference_absolute /
     difference_percent / unit / definition / source / comparison_status /
     scientific_status / limitation.
   - `attribution.csv` — evidence-backed drivers for every MATERIAL
     DIFFERENCE.
   - `ablation.csv` / `.json` — one-layer-at-a-time ablation.
   - `plots/` — five compact plots (demand, tech mix 2070, CO2 intensity,
     green H2, ablation cost).
4. **Ablation config** — `configs/optimization/ablation_deployment.yaml`
   (identical to baseline except the deployment layer is enabled; used to
   demonstrate the deployment-layer infeasibility finding).
5. **Tests (59 new)** — `test_v4_benchmark.py`, `test_definition_harmonization.py`,
   `test_benchmark_status.py`, `test_difference_attribution.py`.
6. **Docs** — `V4_BENCHMARK_COMPARISON.md`, `DIFFERENCE_ATTRIBUTION.md`,
   `BENCHMARK_DATA_REGISTER.md`, this report; updates to
   `MODEL_FORMULATION.md`, `ARCHITECTURE.md`, `VALIDATION_PLAN.md`,
   `RESEARCH_RULES.md`, `CHANGELOG.md`.

## 2. Verification

- `python -m pytest -q` → **334 passed** (275 prior + 59 new).
- Control baseline objective reproduced: **506,663.0862 M USD** (byte-for-byte
  invariant through the benchmark work).
- Mode B = Mode A objective (506,663.0862 M USD); dynamic-scrap layer vacuous
  under the null Scrap-EAF scrap intensity.
- Diagnostic (physical Scrap-EAF scrap intensity 1.08 t/t): objective
  1,377,757.03 M USD, mix flips to 100% BF-BOF.
- +deployment ablation layer: **infeasible** (construction lead times with
  zero route-level existing capacity cannot serve 2024 demand).

## 3. Result summary (132 rows)

| Comparison status | Count | Scientific status | Count |
|---|---|---|---|
| MATCH | 15 | A | 15 |
| MATERIAL_DIFFERENCE | 48 | C | 60 |
| NOT_COMPARABLE | 54 | D | 27 |
| UNRESOLVED | 15 | E | 30 |

**Reproduced (MATCH/A):** demand anchors (144.29 / 624 / 821 Mt) and route
SECs (27.3, 1.4 GJ/t).

**Differs (MATERIAL_DIFFERENCE, attributed):** technology mix (CPS rows),
scrap share, CO2 intensity and total — all driven primarily by the null
Scrap-EAF scrap intensity (cornered 100% Scrap-EAF mix), secondarily by free
fleet replacement and the absence of CCUS.

**Not comparable (NOT_COMPARABLE / UNRESOLVED):** green H2 (route not
represented — H2 = 0 is *not represented*, never *unattractive*), final
energy and electricity (captive-power boundary), coal (model intensities
null), system cost (vs industry investment), industry investment (Vol.4
internal contradiction 3.4 vs 4.5 T, industry boundary), existing fleet
(route capacity not published).

## 4. Key findings

1. **Demand is the one fully reproduced Vol.4 outcome.**
2. **The cornered mix is attributable, not mysterious:** the missing
   Scrap-EAF scrap cost term is the dominant driver; a reproducible
   counterfactual (diagnostic config) flips the mix to 100% BF-BOF. This
   was already established in the Step 13 audit and is now encoded in the
   benchmark.
3. **H2-DRI-EAF, CCUS, existing fleet and investment are structurally not
   comparable** under the current data state — the labels say so explicitly.
4. **The +deployment layer is infeasible without route-level existing
   capacity**; the +learning layer is deferred (no fabricated rates). Neither
   is a model failure; both are data gates.

## 5. Pre-Step-15 gate (binding — HARD STOP)

Step 14 documented the differences without resolving them. The following
data gaps remain open (all previously registered; none fabricated):

- sourced Scrap-EAF scrap intensity and a physical scrap-availability
  mechanism (Step 13 §"Remaining gaps");
- Coal-DRI-EAF / Coal-DRI-IF / H2-DRI-EAF full-plant economics (incl. CCUS
  representation);
- route-level existing capacity / vintages;
- steel-route learning rates (M1 `b_elec` and endogenous rates).

**STOP:** Step 15 is NOT to be implemented. Do not add new data merely to
force agreement with Vol.4; do not modify Vol.4; do not fabricate H2-DRI
economics, route-level existing capacity, or M1 values. The next step, when
data arrives, is to re-run `scripts/step14_benchmark.py` and re-classify the
MATERIAL_DIFFERENCE / NOT_COMPARABLE rows that the new data unlocks.

This report is the final deliverable of Step 14.