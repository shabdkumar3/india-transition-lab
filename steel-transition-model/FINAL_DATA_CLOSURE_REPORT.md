# FINAL DATA CLOSURE REPORT
## India Steel Transition Model — Final Targeted Data Closure (Round 3)

**Date:** 2026-08-14
**Scope:** BF-BOF coking coal intensity, Scrap-EAF scrap intensity, route-level existing steel fleet, Coal-DRI charge-ratio check
**Discipline:** RULE ZERO provenance (exact source + exact tech/route + exact boundary + page/table + normalization + no contradiction)

---

## 1. Executive Summary

The final targeted data closure resolved **1 of 3** priority intensity groups
under RULE ZERO and closed the route-level fleet **aggregate** while explicitly
declaring the route-level **split** a gap:

| Priority group | RULE ZERO verdict | Value | Status |
|---|---|---|---|
| BF-BOF coking coal intensity | **PROMOTE** | **0.89 t/t** (IMC-2021: 161/181) | FROZEN (candidate override) |
| Scrap-EAF scrap intensity | **KEEP PENDING** | none (>= 1.0 boundary) | EXTERNAL_PENDING |
| Route-level existing fleet | **AGGREGATE CLOSED / SPLIT GAP** | BF 95.8 / EAF 36.61 / IF 68.8 Mt | FROZEN context; split GAP |
| Coal-DRI charge ratio (check) | **KEEP PENDING** | none (0.61/0.80 NOT promoted) | EXTERNAL_PENDING |

**Key result of the candidate run:** the data-closed candidate (`mode_a_data_closed`)
solves OPTIMAL with objective **506,663.0862 M USD** — identical to the official
baseline — because the costed corner solution keeps BF-BOF production at 0 in every
period, so the injected coking coal cost term never activates. The coking coal
promotion is therefore **correct but currently inert** within the 3-route costed
space; its policy-relevant effect would appear only if BF-BOF entered the optimal mix
(e.g. under a scrap-constrained scenario). This is recorded as a finding, not a defect.

---

## 2. RULE ZERO Verdicts

### 2.1 BF-BOF coking coal intensity — PROMOTED to 0.89 t/t

- **Source:** Report of the Inter-Ministerial Committee for augmentation and
  consumption of domestic coking coal (Mission Coking Coal), Ministry of Coal,
  Government of India, 2021. `http://coal.gov.in/sites/default/files/2021-01/IMC-Report.pdf`
- **Evidence:** 161 Mt coking coal (10–11% ash) required for 181 Mt steel through the
  blast furnace route by FY2030 (NSP-2017 basis). Ratio **161/181 = 0.889 t/t**. Table 1,
  pp. 10-11/12 (verified extract temp `imc.txt` lines ~379-387).
- **Cross-check (kept as check only, not promoted):** CAG Performance Audit of SAIL Blast
  Furnaces (Report No. 38 of 2025): SAIL coke consumption 397–496 kg/THM + CDI 38–127
  kg/THM (per tonne **hot metal**, requires conversion to per-crude-steel).
- **Caveats:** FY2030 planning-demand basis; ex-PCI; likely slightly understates current
  actual. Working range 0.60–0.95.
- **How it enters the model:** NOT into the shared registry (baseline invariance).
  Recorded in `data/external/external_parameter_freeze.yaml` and exercised via the
  candidate config's `provenance_gating.intensity_overrides`
  (`configs/optimization/baseline_data_closed.yaml`), same pattern as the diagnostic
  scrap override.
- **Supersedes:** the prior web-derived 0.65 (coke rate 450–550 kg/THM × 1.4 × 0.9),
  an SEC single-fuel shortcut, now **INVALIDATED**.

### 2.2 Scrap-EAF scrap intensity — KEPT EXTERNAL_PENDING

- **Evidence examined:** worldsteel fact sheet "Steel and raw materials" — 880 kg
  recycled steel (2012/2018 sheet) and 710 kg (current page) per 1000 kg crude steel.
- **RULE ZERO failure:** both figures describe the **blended recycled-EAF route**
  (scrap + DRI + hot metal/granulated iron), NOT the model's **pure-scrap Scrap-EAF**
  route. Process-boundary mismatch → do NOT promote 0.88 or 0.71.
- **Pure-scrap requirement:** scrap ≥ 1.0 t/t steel (yield < 100%).
- **Current treatment:** registry value stays null (EXTERNAL_PENDING). The diagnostic
  value 1.08 (`diagnostic_scrap_intensity.yaml`) remains EXPLICIT_DIAGNOSTIC_OVERRIDE
  only — never frozen.
- **Prior 1.1 value:** INVALIDATED (was 1/0.91 reciprocal with no cited source).

### 2.3 Route-level existing steel fleet — AGGREGATES CLOSED, SPLIT IS A GAP

**Closed (FROZEN_EXTERNAL, context):** FY2023-24 route-level capacity aggregates
(GSI/MoS Sept-2024):
- BF hot-metal ironmaking capacity: **95.8 Mt** (55 units)
- EAF steelmaking capacity: **36.61 Mt** (34 units)
- IF steelmaking capacity: **68.8 Mt** (1,032 units)

**Plant-level promotions (FROZEN_EXTERNAL, primary citations):**
- SAIL total 19.676 MTPA operating; Bhilai 6.16, Rourkela 3.8, Durgapur 2.2, Bokaro 4.6,
  IISCO 2.5 (Rajya Sabha reply 27.03.2026 AU3982 / Lok Sabha Apr-2023 LU 5356); SAIL BF
  hot-metal capacity 23.07 MTPA across 28 BFs (CAG-2025 Table-2/§1.7)
- RINL Vizag 7.3 (MoS AR 2024-25 §5.3)
- Tata Steel (India) 20.6 (MoS AR 2024-25 §6.2 via JPC); Kalinganagar 3→8 (ramp = proposal)
- JSPL 9.6 crude (BF 7.3 + DRI 3.12)
- NMDC Nagarnar 3.0 (production from Sep-2023)

**Remaining GAP (no fabrication):** the model's `existing_capacity_per_route_mt`
stays 0 for all enabled routes because:
1. The loader flag `existing_capacity_data_available` is hardcoded `False`
   (`src/steel_model/optimization/model.py:312`).
2. Mapping the aggregates to enabled-route **crude-steel** capacity requires the EAF
   feedstock split (NG-DRI-EAF vs Scrap-EAF vs Coal-DRI-EAF) and BF hot-metal→crude
   conversion, neither of which is tabulated in the acquired sources.
3. JPC Annual Statistics 2024-25 (the official route-wise **capacity** source) is
   gated behind portal registration.

### 2.4 Coal-DRI charge-ratio check — KEPT EXTERNAL_PENDING (conflict unresolved)

- **IBM IMYB 2022 (primary, national average):** IF metallic charge ≈ 40% sponge iron
  + 10% cast/pig iron + ~50% steel melting scrap (847 IFs, 35.21 Mt crude steel, FY21-22).
- **CEEW 2024 (cluster survey):** IF scrap utilisation ~12.5% average (30 plants,
  ~14% capacity).
- **Conflict:** the two sources disagree on scrap share by ~4× → the DRI charge ratio
  (0.61 for IF, 0.80 for EAF) is **NOT promoted**. CEEW coal rate 1.4–1.6 t/t DRI is
  per-tonne-DRI (not per-tonne-steel), so non-coking coal intensities 1.2/0.92 and iron
  ore intensities 1.2/0.92 for the coal-DRI routes remain **INVALIDATED** pending the
  charge-ratio resolution.

---

## 3. What Changed (files)

| File | Change |
|---|---|
| `data/external/parameters/external_parameters.yaml` | Coking coal promoted 0.60/0.89/0.95 FROZEN (IMC-2021); DRI coal + EAF scrap → EXTERNAL_PENDING; fleet records added (95.8/36.61/68.8/SPLIT-FY25) |
| `data/external/source_manifest.yaml` | Added IMC-2021, CAG-2025, WSA, IBM-IMYB-2022, MOS-GSI-2024, JPC-STATS-2024-25 (gated); CEEW IF-scrap conflict note |
| `data/external/external_parameter_freeze.yaml` + `.csv` | Coking coal 0.65→0.89 (IMC); scrap 1.1 and coal-DRI 1.2/0.92, 0.92 iron ore → null + EXTERNAL_PENDING + INVALIDATED notes |
| `configs/resources/steel_intensities.yaml` | Annotation-only (values stay null → baseline invariance) |
| `data/external/assets/india_steel_fleet_register.yaml` + `.csv` | Round 3: promoted plant-level entries, aggregate capacities, charge-ratio audit record |
| `configs/optimization/baseline_data_closed.yaml` | **Rewritten** — clone of official baseline + `intensity_overrides` BF-BOF/coking_coal=0.89; 3 routes; existing capacity 0 |
| `configs/runs/mode_a_data_closed.yaml` | **Rewritten** — dropped `intensities_path` (stale registry), `allow_external_pending`, 6-route `diagnostic_overrides` |
| `tests/test_data_closure.py` | New — 12 tests (registry invariance, override, freeze files, fleet register, invalidation guard) |
| Docs: `FINAL_DATA_CLOSURE_REPORT.md`, `DATA_CLOSURE_MASTER_REGISTER.md`, `DATA_CLOSURE_GAPS.md`, `PARAMETER_FREEZE_CHANGELOG.md` | New |

---

## 4. Model Runs (2026-08-14)

| Run | Status | Objective (M USD) | Mix |
|---|---|---|---|
| `mode_a_baseline` (official, hash `d1084149`) | OPTIMAL | 506,663.0862 | 100% Scrap-EAF |
| `mode_a_data_closed` (candidate, hash `7fe99c61`) | OPTIMAL | 506,663.0862 | 100% Scrap-EAF |
| `mode_b_policy_cps` (hash `2e5a9924`) | OPTIMAL | 506,663.0862 | 100% Scrap-EAF |
| `mode_b_policy_nzs` (hash `8bf4d29c`) | OPTIMAL | 506,663.0862 | 100% Scrap-EAF |

All four runs share the same data hash (`d8b92675...`), confirming the candidate now
reads the shared registry (stale `steel_intensities_data_closed.yaml` is no longer
referenced). The cornered 100% Scrap-EAF mix is the pre-existing, documented
degeneracy (missing scrap cost term), not a closure artifact.

**Finding:** Coal-DRI-IF and Coal-DRI-EAF remain OUTSIDE the costed space in both the
official and candidate configurations (no frozen full-plant economics), so the
data-closure action on their intensities (invalidation + EXTERNAL_PENDING) has no
numerical effect until those routes are economically enabled.

---

## 5. Verification

- `python -m pytest -q` → **426 passed** (414 prior + 12 new data-closure tests)
- `python -c "import steel_model"` → OK
- Official baseline objective byte-for-byte invariant: **506,663.0862 M USD**

---

## 6. Hard Stop

This completes the final targeted data closure. Per project guardrail, work now
stops. No further source acquisition, no ML, no web app, no MILP equation changes,
no invention of carbon prices / DRI ratios / plant vintages. Unresolved gaps are
recorded in `DATA_CLOSURE_GAPS.md` for future rounds if the client acquires the gated
JPC data.
