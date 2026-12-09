# FINAL MODE / POLICY AUDIT

**Phase 25D — Final Backend Closure**
**Repository:** `D:\niti\steel-transition-model`
**Status:** COMPLETE — Mode A and Mode B rules verified against config; policy
rules traceable; non-rules explicit.

---

## 1. Mode A — unconstrained least-cost

- Config: `configs/runs/mode_a_baseline.yaml` → `configs/optimization/baseline.yaml`.
- `enabled_routes = [BF-BOF, NG-DRI-EAF, Scrap-EAF]`; Coal-DRI-EAF, Coal-DRI-IF,
  H2-DRI-EAF are NOT in the costed space (NOT_REPRESENTED by design).
- No policy constraints: no carbon price, no emissions cap, no NCAP cutoff,
  no hard scrap floor (all confirmed in `explicit_non_rules` of the Mode B
  config and by `tests/test_milp_baseline.py`).
- Official objective: **506,663.08615429624 M USD, OPTIMAL** — invariant across
  all prior phases; re-verified this phase.
- M1 disabled; dynamic scrap disabled (`dynamic_scrap.enabled = false`).

## 2. Mode B — policy layer (`configs/optimization/mode_b_policy.yaml`)

`mode_b_policy.enabled = true`, provenance EXTERNAL. Scenario policies:

**CPS (Current Policy Scenario):**
- NCAP cutoff: Coal-DRI-IF → 2030 (no new IF capacity after 2030)
- H2-DRI-EAF entry: 2035
- (NG-DRI-EAF and BF-BOF uncapped; no scrap waypoints)

**NZS (Net Zero Scenario):**
- NCAP cutoffs: Coal-DRI-IF → 2030; NG-DRI-EAF → 2040; BF-BOF → 2060
- H2-DRI-EAF entry: 2030
- Scrap waypoints (diagnostic only): 2025 → 20%, 2050 → 30%, 2070 → 40%
  of demand via scrap-based routes

**Explicit non-rules (traceability, Gap 18):**
- carbon price: NOT_IMPOSED (Vol.4 provides no numeric carbon price)
- emissions cap: NOT_IMPOSED (no source-supported steel cap)
- coal-DRI-EAF cutoff: NOT_IMPOSED (Gate B: Vol.4 names only Coal-DRI-IF)
- hard scrap floor: NOT_IMPOSED (Gate C: waypoints are diagnostics only)
- green electricity numeric: EXTERNAL_PENDING (no numeric grid/captive data)

The scrap waypoints remain **diagnostic only** — they do not impose a hard
floor (MODE_B_APPROVAL_GATES.md Gate C).

## 3. Deployment parameters (Gap 15)

- Horizon: 2024–2070; start years 2024 for the three enabled routes;
  H2-DRI-EAF entry governed by Mode B route_start_years (2030 NZS / 2035 CPS).
- Lifetime: uniform 25 years (PROJECT_PROPOSAL; tech cards cite IEA Roadmap
  2020 for individual route lifetimes — not independently frozen).
- Availability: 0.9 for all three enabled routes (PROJECT_PROPOSAL).
- NCAP = 0 after the per-scenario cutoff years is the Mode B interpretation
  (no capacity addition after cutoff); retirement follows the 25-year lifetime
  (existing-capacity retirement treated via the aggregate; route-level
  retirement vintages are fleet-limited — see FINAL_FLEET_AUDIT.md).

## 4. Demand anchors (Gap 14)

CPS and NZS share the same demand anchors: **2024 = 144.29 Mt, 2050 = 624.0 Mt,
2070 = 821.0 Mt** (annual interpolation documented in
DEMAND_AUDIT_FINAL.md). India-only, crude steel basis. No silent conversion;
the interpolation formula is documented in the demand module
(`tests/test_demand.py`).

## 5. Emissions / benchmark consistency (Gaps 17, 19)

- Emissions enter the objective at carbon price = 0 (no monetisation) — they
  are reported, not priced. The emission factors are V4-frozen per route plus
  the CEA grid factor 0.727.
- Benchmark comparisons state COMPARABLE / PARTIALLY_COMPARABLE /
  NOT_COMPARABLE per boundary (V4_BENCHMARK_COMPARISON.md); e.g. worldsteel
  blended scrap intensities are NOT_COMPARABLE against the pure-scrap route
  boundary.

## 6. Conclusions

1. Mode A is a clean unconstrained least-cost problem; its objective is frozen.
2. Mode B policy rules are explicit, scenario-labelled, and traceable to
   config; non-rules are documented so nothing is silently imposed.
3. The scrap waypoints are diagnostic and gated — no hard scrap floor exists.
4. Reproducibility: both modes run through the deterministic CLI
   (`python -m steel_model.run --config ...`), covered by
   `tests/test_run_pipeline.py` and `tests/test_reproducibility.py`.
