# COAL-DRI CHARGE RECONCILIATION
## India Steel Transition Model — Phase 25B
**Date:** 2026-08-16

**GAP 1 — Coal-DRI metallic charge ratio (DRI share of the metallic charge) for the IF and EAF routes.**

## 1. Objective

Establish whether a route-specific metallic charge ratio can be promoted for:

- **COAL-DRI-IF** (induction furnace charged with sponge iron / scrap / pig-cast iron)
- **COAL-DRI-EAF** (electric arc furnace charged with DRI / scrap / hot metal)

Rule: do NOT use the IF ratio for EAF; do NOT use the national IF average for
the Coal-DRI-IF route without an explicitly justified scope; do NOT combine
populations.

## 2. Evidence classes (Phase 20/23/25 verified)

| Class | Source | Value (DRI share of metallic charge) | Population / boundary | Phase |
|---|---|---|---|---|
| A | IBM Indian Minerals Yearbook 2022 (sponge iron chapter) | ~0.40 DRI / ~0.50 scrap / ~0.10 pig-cast iron | National average over ALL IF units (847-1,032 units), FY2021-22 | 20/23/25 |
| B | CEEW 2024 "Decarbonising Coal-based Direct Reduced Iron Production" cluster survey | ~0.875 DRI+other / ~0.125 scrap (survey avg 12.5% scrap) | 30 surveyed plants in Bellary / Raipur / Raigarh clusters | 23/25 |
| C | BigMint / trade reporting FY2025 | ~0.59 DRI for IF (weighted route average) | Trade-reported market average | 23 |
| D | Technical/operational literature (IspatGuru, refining studies) | 0.70-0.80 DRI / 0.15-0.25 scrap / 0.05-0.10 pig iron | Plant-level operational guidance (dynamic, price-optimised) | 23 |

Phase 25B re-confirmed: **no new route-specific point value located.** The four
classes measure different populations; no single value passes Rule Zero.

## 3. Why the classes differ (definitional harmonisation)

- **Class A (IBM):** national statistical aggregate over all IF units, including
  many units that run on cheaper scrap-heavy charges; FY2021-22 basis.
- **Class B (CEEW):** surveyed cluster composition of *DRI-heavy* units
  (integrated DRI-IF units in the sponge-iron clusters); the ~12.5% scrap figure
  is an average of the surveyed cluster, not a national average.
- **Class C (BigMint):** trade-reported FY2025 weighted market average (59% DRI).
- **Class D (technical literature):** operational design guidance, which reflects
  price-optimised plant behaviour, not a statistical average.

These are four different measurements of four different populations — **not a
numerical contradiction** of a single quantity. Hence they cannot be averaged or
reconciled into one point value.

## 4. Derived intensities (ore / coal) — status

The previously derived 1.2 t/t ore and 0.92 t/t coal values were **invalidated**
(Phase 20) because their charge-basis interpretation was not source-supported.

Phase 25B: no defensible route-specific DRI charge basis was established, so:

- **iron ore intensity (Coal-DRI-IF / Coal-DRI-EAF): EXTERNAL_PENDING**
- **non-coking coal intensity: EXTERNAL_PENDING**
- CEEW 2024 DRI-plant-level intensities (ore 1.4-2.0 t/t DRI; coal 0.9-1.6 t/t
  DRI; electricity 55-65 kWh/t DRI; p.6 / Figs 5,7,9) are **per-tonne-DRI**
  values, NOT route-level per-tonne-crude-steel values. They are retained as
  per-tonne-DRI context only; a defensible route-level charge basis is required
  before conversion.

## 5. Status

| Route | Status | Basis |
|---|---|---|
| COAL-DRI-IF | **SCENARIO_ALTERNATIVES** | DRI_IBM = 0.40 and DRI_CEEW = 0.875 (and market 0.59-0.70) preserved as documented uncertainty-scenario constructions; no single point promoted |
| COAL-DRI-EAF | **DEFERRED** | No defensible EAF-specific DRI charge ratio located; IF charge data NOT borrowed (special rule) |

## 6. What remains / exact next evidence

- Official IBM/MoS **route-specific** (DRI-IF / coal-DRI-EAF) charge-ratio table
  with the model's system boundary (per-tonne crude steel basis, external scrap
  vs internal scrap distinguished).
- Plant-level charge-mix disclosures from integrated DRI-IF producers with
  annual charge composition (would establish a defensible plant-specific value
  and, with ≥2-3 compatible plants, a weighted route range with source-backed
  weights).
