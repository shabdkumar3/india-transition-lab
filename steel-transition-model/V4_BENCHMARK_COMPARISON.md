# V4 BENCHMARK COMPARISON (STEP 14)

**Model:** India Steel Transition Model (NITI Aayog Vol.4-preserving framework)
**Scope:** Reconstruction of the published Vol.4 (Industry volume) outcomes and an explicit consistency assessment of the model against them.
**Status:** COMPLETE 2026-08-13 — reconstruction first, assessment second. Differences are REPORTED, never silently reconciled.

---

## 0. Method

Step 14 compares the model against Vol.4 by (1) extracting the *published*
Vol.4 quantities into a machine-readable register
(`configs/benchmark/vol4_register.yaml`, single source of truth), (2)
defining a comparable-quantities table (ours / Vol.4 / unit / definition /
time / scenario / source / comparable / reason) and (3) classifying every
row with an explicit comparison and scientific status. The full
machine-readable table is `data/benchmark/v4_benchmark.csv` (132 rows across
the control, Mode-B and diagnostic runs).

Rules enforced (Step 14 §19): no modification of Vol.4, no new data to force
agreement, no fabrication of H2-DRI economics / route-level existing
capacity / M1 values. H2 = 0 means *not represented*, never *unattractive*.

---

## 1. Comparable-quantities definition

| # | Our quantity | Vol.4 quantity | Unit | Definition | Time | Scenario | Comparable | Reason |
|---|---|---|---|---|---|---|---|---|
| 1 | model demand (balance-driven production) | crude steel production anchors | Mt | crude steel production | 2024/2050/2070 | both (identical) | YES | same quantity, same unit, same steel measure |
| 2 | route share of 2070 production | technology mix 2070 (prose p.66) | share | share of crude steel production | 2070 | CPS/NZS | PARTIAL | NZS BF-BOF is CCS-equipped (no CCUS in model); H2-DRI not represented; NG-DRI (NZS) not published |
| 3 | Scrap-EAF share of production | scrap utilisation share (Table 3.1 / Fig 3.36) | share | share of steel from scrap-based EAF | 2050/2070 | CPS/NZS | YES (after harmonization) | same definition; result is a degenerate corner |
| 4 | sector CO2 intensity (Scope-1) | derived intensity 2.54×(1−reduction) (p.68) | tCO2/t crude steel | sector-average CO2 per tonne | 2050/2070 | CPS/NZS | YES | both sector-average intensities; Vol.4 value is a documented derivation from published numbers |
| 5 | annual steel CO2 | derived total = intensity × demand | Mt CO2/yr | annual CO2 | 2050/2070 | CPS/NZS | YES (derived Vol.4 side) | arithmetic reconstruction of published numbers, documented |
| 6 | steel green H2 use | green H2 in steel (p.132) | Mt H2/yr | H2 consumed in steelmaking | 2050/2070 | CPS/NZS | NO | H2-DRI-EAF full-plant economics EXTERNAL_PENDING; M1 deferred |
| 7 | steel final energy (enabled routes only) | steel sector final energy (p.66) | Mtoe/yr | sector final energy incl. captive | 2025/2070 | CPS/NZS | NO | boundary: Vol.4 includes captive power and all six routes |
| 8 | route SEC | route SEC (p.15 Fig 2.8) | GJ/t crude steel | route-specific energy | 2025 | both | YES | identical Vol.4-sourced values on the technology cards |
| 9 | electricity (route only) | electricity incl. captive (p.67) | Mtoe/yr | electricity in steelmaking | 2050/2070 | CPS/NZS | NO | captive boundary missing in model |
| 10 | coal use | coal use (p.67) | Mtoe/yr | coal in steelmaking | 2050/2070 | CPS/NZS | NO | model coal intensities EXTERNAL_PENDING (null) |
| 11 | discounted system cost (enabled-route subset) | industry investment (USD tn) | M USD vs USD tn | system cost vs investment | 2024–2070 | CPS/NZS | NO | annualised vs overnight CAPEX, boundary, and quantity differ |
| 12 | route-level existing capacity | (not published as route capacity) | Mt/yr | base-year fleet | 2024 | both | NO | Vol.4 publishes no route-capacity table |

---

## 2. Comparison classes (documented thresholds)

| Class | Threshold | Meaning |
|---|---|---|
| **MATCH** | relative difference ≤ 1% | anchor/rounding agreement after harmonization |
| **CLOSE** | 1% < relative difference ≤ 10% | quantitative agreement within decadal-scale noise |
| **MATERIAL_DIFFERENCE** | relative difference > 10% | beyond noise; requires attribution (Step 14 §12) |
| **UNRESOLVED** | one side missing / data-limited | cannot be quantified honestly |
| **NOT_COMPARABLE** | unit/definition/boundary/scenario mismatch or feature not represented | comparing would be meaningless |

Threshold rationale is stored in code
(`src/steel_model/benchmark/definitions.py`, `THRESHOLD_RATIONALE`) so the
classification is reproducible, not arbitrary. Thresholds apply ONLY after
harmonization confirms shared definition, unit, boundary and scenario.

Harmonization helpers (also tested): crude-vs-finished steel, production-vs-capacity,
annualised-vs-overnight CAPEX, scenario equality, route representation,
CCUS representation, and unit conversions (TWh↔Mtoe, GJ/t×Mt→PJ).

---

## 3. Results by domain (control run)

### 3.1 Demand — **MATCH / A**

| Year | Model (Mt) | Vol.4 (Mt) | Status |
|---|---|---|---|
| 2024 | 144.29 | 144.29 | MATCH / A |
| 2050 | 624.00 | 624.00 | MATCH / A |
| 2070 | 821.00 | 821.00 | MATCH / A |

The loader (`derive_annual_demand`) interpolates linearly between the three
published anchors; the anchors reproduce exactly. Demand is the one fully
reproduced Vol.4 outcome.

### 3.2 Technology mix 2070 — **MATERIAL_DIFFERENCE (CPS) / NOT_COMPARABLE (NZS)**

| Route | CPS Vol.4 | Model | Status | NZS Vol.4 | Model | Status |
|---|---|---|---|---|---|---|
| BF-BOF | 0.50 | 0.00 | MATERIAL_DIFFERENCE / D | 0.10 (CCS-equipped) | 0.00 | NOT_COMPARABLE / E |
| NG-DRI-EAF | 0.07 | 0.00 | MATERIAL_DIFFERENCE / D | not published | 0.00 | UNRESOLVED / E |
| H2-DRI-EAF | 0.25 | 0.00 | NOT_COMPARABLE / E | 0.50 | 0.00 | NOT_COMPARABLE / E |
| Scrap-EAF | 0.18 | 1.00 | MATERIAL_DIFFERENCE / D | 0.40 | 1.00 | MATERIAL_DIFFERENCE / D |

The control model corners on 100% Scrap-EAF (route presence in the enabled
set, free fleet replacement, null Scrap-EAF scrap cost term). The
H2-DRI-EAF rows are **NOT_COMPARABLE**, not a rejection: the route's
full-plant economics are EXTERNAL_PENDING and M1 is deferred. The CPS rows
for represented routes (BF-BOF, NG-DRI-EAF, Scrap-EAF) are legitimate
MATERIAL_DIFFERENCE comparisons and are attributed in
DIFFERENCE_ATTRIBUTION.md.

### 3.3 Scrap share — **MATERIAL_DIFFERENCE / D**

| Year | CPS Vol.4 | Model | NZS Vol.4 | Model |
|---|---|---|---|---|
| 2050 | 0.20 | 1.00 | 0.30 | 1.00 |
| 2070 | 0.20 | 1.00 | 0.40 | 1.00 |

100% scrap-based production is an artifact of the cornered mix: Mode A has
no physical scrap-availability constraint and the Scrap-EAF scrap intensity
is null (so scrap cost ≈ 0).

### 3.4 CO2 — **MATERIAL_DIFFERENCE / C**

| Quantity | 2050 CPS | 2070 CPS | 2050 NZS | 2070 NZS |
|---|---|---|---|---|
| Intensity — model (tCO2/t) | 0.05 | 0.05 | 0.05 | 0.05 |
| Intensity — Vol.4 derived (tCO2/t) | 1.4224 | 0.9652 | 0.6604 | 0.1270 |
| Total — model (Mt CO2/yr) | 31.2 | 41.05 | 31.2 | 41.05 |
| Total — Vol.4 derived (Mt CO2/yr) | 887.58 | 792.43 | 412.09 | 104.27 |

Model intensity is a *valid arithmetic projection of the degenerate mix*
(100% Scrap-EAF at ~0.05 tCO2/t), not a valid projection of the sector. CCUS
is not represented. The Vol.4 total is derived from published intensity ×
published demand (documented in BENCHMARK_DATA_REGISTER.md).

### 3.5 Green hydrogen — **NOT_COMPARABLE / E**

| Year | CPS Vol.4 | NZS Vol.4 | Model |
|---|---|---|---|
| 2050 | 2.0 Mt | 13.0 Mt | 0.0 |
| 2070 | 13.3 Mt | 28.2 Mt | 0.0 |

Model H2 = 0 means the H2-DRI-EAF route is **not represented** (full-plant
economics EXTERNAL_PENDING, M1 deferred). This is explicitly never
interpreted as economic unattractiveness.

### 3.6 Energy — **NOT_COMPARABLE / C (boundary) and UNRESOLVED**

| Quantity | 2025 CPS | 2070 CPS | 2070 NZS |
|---|---|---|---|
| Final energy — model (Mtoe) | 5.44 | 27.45 | 27.45 |
| Final energy — Vol.4 (Mtoe) | 69 | 251 | 155 |
| Electricity — model (Mtoe) | — | 28.24 | 28.24 |
| Electricity — Vol.4 (Mtoe, incl. captive) | — | 41 | 17 |
| Coal — model | null | null | null |
| Coal — Vol.4 (Mtoe) | 55 | 160 | 26 |

Boundary mismatch dominates: Vol.4 final energy includes captive power and
all six routes; the model tracks route SEC on the three enabled routes
only. Coal is UNRESOLVED (model intensities EXTERNAL_PENDING).

### 3.7 Route SEC — **MATCH / A**

BF-BOF 27.3 GJ/t and Scrap-EAF 1.4 GJ/t (p.15 Fig 2.8) are reproduced
verbatim on the technology cards.

### 3.8 Economic — **NOT_COMPARABLE / D, E**

| Quantity | Model | Vol.4 | Status |
|---|---|---|---|
| Discounted system cost | 506,663.09 M USD | — | NOT_COMPARABLE / D |
| Industry investment | — | NZS 6.1 T USD (2025–2070) | NOT_COMPARABLE / E |

Vol.4 publishes industry *investment* (USD trillion, industry-wide), not a
steel *system cost*; CAPEX bases (annualised vs overnight) and boundaries
differ. The register records the internal Vol.4 contradiction: **CPS 3.4 T
(prose p.106) vs 4.5 T (Table E1)**.

### 3.9 Existing fleet — **NOT_COMPARABLE / E**

The model carries route-level existing capacity = 0 (unresolved). Vol.4
publishes a 2023–24 production *mix* (Fig 2.7) but no route *capacity*
table. The model therefore does **not** reconstruct the 2024 fleet; this is
a documented data limitation, not a claim about the fleet.

---

## 4. Overall status counts (132 rows, 3 run labels)

| Comparison status | Count | Scientific status | Count |
|---|---|---|---|
| MATCH | 15 | A | 15 |
| MATERIAL_DIFFERENCE | 48 | C | 60 |
| NOT_COMPARABLE | 54 | D | 27 |
| UNRESOLVED | 15 | E | 30 |

Every MATERIAL_DIFFERENCE row carries an attribution (DIFFERENCE_ATTRIBUTION.md);
every NOT_COMPARABLE row states the boundary/representation reason inline.

---

## 5. Ablation (one layer at a time)

| Layer | Objective (M USD) | 2070 mix | Status |
|---|---|---|---|
| Vol.4 benchmark (target) | — | 10% BF-BOF+CCS / 50% H2 / 40% scrap | published |
| control (Mode A) | 506,663.09 | 100% Scrap-EAF | solved |
| + scrap (Mode B) | 506,663.09 | 100% Scrap-EAF | solved — vacuous (scrap constraint not binding) |
| + deployment | — | — | INFEASIBLE (no route-level existing capacity under lead times) |
| + learning | — | — | DEFERRED (rates EXTERNAL_PENDING; not fabricated) |

## 6. Key conclusions

1. **Reproduced:** demand anchors (MATCH/A) and route SECs (MATCH/A).
2. **Not reproduced — attributable:** technology mix and scrap share
   (missing scrap cost term + free fleet replacement), CO2 (cornered mix,
   no CCUS).
3. **Not comparable by design:** H2, final energy, electricity, coal,
   system cost, investment, existing fleet.
4. The Step 13 gate conditions (sourced Scrap-EAF scrap intensity, physical
   scrap availability, frozen full-plant economics, route-level existing
   capacity) remain **unmet**; Step 14 documents the consequences
   explicitly rather than removing the gate.