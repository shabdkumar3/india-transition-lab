# FINAL DATA RESOLUTION REPORT
## India Steel Transition Model — Phase 20 (FINAL SCIENTIFIC DATA RESOLUTION)
**Date:** 2026-08-15

## 1. Scope and stop condition

Phase 20 set out to close four empirical gaps as far as scientifically
possible, under RULE ZERO evidence discipline. A parameter is promoted to
FROZEN_EXTERNAL only with exact source / route / boundary / unit / basis /
year / page / normalization and no unresolved contradiction. Otherwise it
stays EXTERNAL_PENDING. **Gaps may be conclusively documented as unresolved
— this phase does not force every gap to close numerically.**

Stop condition checklist (all satisfied):

1. Four gaps closed or conclusively documented — **YES** (§2–§5)
2. Parameter registries synchronized — **YES** (freeze YAML/CSV, fleet
   register, uncertainty registry, tech cards, candidate configs)
3. All required runs execute — **YES** (§6)
4. Uncertainty study re-run — **YES** (24 scenarios + 2 controls, all feasible)
5. Completeness matrix regenerated — **YES** (`PARAMETER_COMPLETENESS_MATRIX.csv/.json`)
6. Full test suite passes — **YES** (473 tests)
7. Official baseline invariant — **YES** (506,663.08615429624 M USD)
8. Final interpretability report exists — **YES** (`FINAL_MODEL_INTERPRETABILITY_REPORT.md`)

## 2. GAP 1 — Existing Indian fleet / route split

**Outcome: partially closed, residual GAP documented.**

- Route aggregates resolved: GSI / MoS Sept-2024 publication title identified
  and cited (BF hot-metal **95.8 Mt / 55 units**, EAF **36.61 Mt / 34 units**,
  IF **68.8 Mt / 1,032 units**, FY2023-24) — FROZEN_EXTERNAL context.
- Plant register expanded: JSW total domestic crude capacity **34.2 MTPA**
  added as FROZEN_EXTERNAL company aggregate (JSW Integrated Report 2024-25),
  site-level split NOT inferred. SAIL/RINL/Tata/JSPL/NMDC plant entries retained.
- National context: 200.33 Mt (MoS AR 2025-26 Table 3.2.2 / JPC).
- Fleet aggregation: known plant capacity 60.176 Mt; + JSW aggregate 34.2 =
  94.376 Mt known company capacity; **reconciliation gap 105.954 Mt**
  (= 200.33 − 94.376) reported as-is — route totals are NOT forced to equal
  the national aggregate.
- Residual gap: EAF feedstock split (NG-DRI vs Coal-DRI vs Scrap) untabulated;
  JPC FY2025 crude-capacity split gated; BF hot-metal vs crude boundary.
  Model input stays 0.0 per route (no fabrication).

## 3. GAP 2 — Scrap-EAF scrap intensity

**Outcome: CLOSED — promoted to FROZEN_EXTERNAL.**

- Value **1.05 t scrap / t crude steel** for the pure-scrap EAF route.
- Source: Xylia et al. (2018), Energy Efficiency 11(5):1055-1075, **Table 2
  p. 1063** (EAF scrap input per tonne crude steel); corroborated by IEA
  Iron & Steel Technology Roadmap 2020 Ch. 1 (metallic input 1.05–1.2 t/t,
  extract line 1086).
- Boundary: scrap charged / tonne crude steel out (melt yield ~95.2 %).
- worldsteel 0.88/0.71 rejected: BLENDED recycled-EAF route, boundary
  mismatch. Diagnostics 1.08/1.10 invalidated.
- Uncertainty bounds 1.0 / 1.15 retained; base 1.05 recorded in the pathway
  registry (FROZEN_EXTERNAL). Model entry via candidate override only.

## 4. GAP 3 — Coal-DRI charge + ore/coal intensities

**Outcome: UNRESOLVED — contradiction documented, scenarios preserved.**

- IBM (IMYB 2022) IF charge ~0.40 DRI vs CEEW (2024) ~0.875 — genuine
  conflict after definition harmonisation (C2). Neither promoted.
- Previously tested 0.61 / 0.80 and derived 1.2 / 0.92 remain invalidated.
- Coal/ore per-t-DRI: CEEW-supported 1.4–1.6 range, midpoint 1.5 used only
  as disclosed scenario construction.
- **Coal-DRI-EAF = DEFERRED** (no defensible EAF-specific charge ratio; IF
  charge not borrowed) — C3.
- Coal-DRI-IF exercised as SCENARIO_ALTERNATIVES in the uncertainty study
  with documented CEEW economics; not frozen in official runs.

## 5. GAP 4 — H2-DRI-EAF full economics + component decomposition

**Outcome: PARTIALLY CLOSED — component split documented, full plant pending.**

- Electrolyser: CAPEX **452 USD/kWe** + OPEX **7 USD/kWe/yr** FROZEN_EXTERNAL
  (IEA Roadmap 2020 p. 108, extract line 5144).
- H2 storage/conditioning: bounds recorded, base absent (no page-level source).
- DRI shaft / EAF / BOP / EPC: no defensible page-level source → full-plant
  records (CAPEX_ANNUALISED_H2_DRI_EAF_PLANT, OPEX_FIXED_H2_DRI_EAF_PLANT)
  **demoted to EXTERNAL_PENDING (null)** — the $685 = 158+527 decomposition
  is not verifiable in the stored extract (C4).
- H2 cost chain verified: renewable electricity → electrolyser → H2 → DRI
  shaft → EAF. No electricity double-counting (electricity accounted via
  intensities).
- M1: may affect ONLY the electrolyser component; M1 remains **DEFERRED**
  (no real historical electrolyser dataset).

## 6. Model runs

| # | Run | Config | Status | Objective (M USD) |
|---|---|---|---|---|
| 1 | Official Mode A | `mode_a_baseline.yaml` | OPTIMAL | **506,663.08615429624** (invariant) |
| 2 | Candidate Data-Closed Mode A | `mode_a_data_closed_phase20.yaml` | OPTIMAL | 1,692,977.79 |
| 3 | CPS Mode B | `mode_b_policy_cps.yaml` | OPTIMAL | 506,663.09 |
| 4 | NZS Mode B | `mode_b_policy_nzs.yaml` | OPTIMAL | 506,663.09 |
| 5 | Uncertainty study | `step18_uncertainty_pathway.py` | 24 scenarios + controls feasible | mean 1,345,152 |

Run comparison highlights (2050):

- Official vs candidate Mode A: identical technology mix (Scrap-EAF 1.0) but
  the candidate now carries the real scrap cost (655.2 Mt scrap), raising the
  objective ~3.3× — the null-scrap-cost artifact is removed.
- CPS/NZS controls reproduce the baseline exactly (uncertainty overrides off).
- Uncertainty matrix: BF-BOF ROBUST (0.749 mean share), Coal-DRI-IF
  CONDITIONALLY_ROBUST (0.251), all other routes UNRESOLVED under tested
  coverage.

## 7. Regression tests added

- `test_phase20_candidate_has_scrap_override` / `test_phase20_candidate_loads_scrap_override`
  / `test_phase20_candidate_solves_deterministically`
- `test_tech_card_scrap_eaf_promoted` (schema-bucket EXTERNAL, freeze registry FROZEN_EXTERNAL)
- `test_pathway_registry_scrap_base_promoted` (base 1.05, bounds 1.0/1.15)
- `test_fleet_register_jsw_aggregate_added` (34.2, fleet aggregation 60.176/94.376/105.954)
- `test_m1_remains_deferred_phase20`
- `test_root_final_freeze_matches_data_external_source` (sync guard)
- Deliberate guardrail updates: `test_source_supported_bounds_no_frozen_centre`
  (scrap now has a source-backed centre), `test_resource_conflicts_are_resolved_against_step5_registry`
  (documented Scrap-EAF/scrap card-vs-registry divergence)

Full suite: **473 passed**.

## 8. Hard-rule compliance

- No MILP equation changes; no Vol.4 changes; no frontend changes.
- No carbon price; no new policy constraints (only approved Gate A/C/F).
- No fabricated fleet split, vintage, scrap intensity, or H2-DRI CAPEX.
- Official baseline.yaml untouched; shared registry byte-for-byte invariant.
- M1 NOT activated. Coal-DRI-EAF NOT enabled (DEFERRED).
- No unresolved contradiction hidden — all in `SOURCE_CONTRADICTIONS_FINAL.md`.
