# RESOURCE_DATA_GAP.md
## Step 5 — Resource / Intensity Engine: Data Gap Register

**Model**: India Steel Transition Model  
**Step**: 5 — Resource / Intensity Engine  
**Status**: ACTIVE — parameters below must be resolved before Step 6 MILP

---

## 1. Separation Architecture (Enforced in Code)

| Layer | Variable | Unit | Scope |
|:------|:---------|:-----|:------|
| `EnergySECRecord` | `EnergySEC(i,t)` | GJ/t steel | System summary only — not used as intensity |
| `ResourceIntensityRecord` | `ResourceIntensity(i,r,t)` | Physical unit/t steel | Per-route, per-resource |
| `H2ElectrolysisRecord` | `ElecH2` | MWh/t H2 | **System-level only** — never embedded in route |
| `EmissionsRecord` | `CO2(i, type, t)` | tCO2/t steel | Separated: combustion + process |

**Critical separation enforced by test suite:**

- `electricity_h2` must NOT appear as a route-level `ResourceIntensityRecord`
- `ElecForH2Steel(t) = H2Intensity × 55 MWh/t H2` is combined **only** in `ResourceRegistry.calculate_elec_for_h2_steel()`
- `EnergySEC` fields use strict `GJ/t steel` unit enforcement
- `DERIVED` records must carry `derivation_formula`; `[V4]` records must reference Vol. 4 in `source`

---

## 2. Complete Technology × Parameter × Provenance Matrix

### 2.1 Energy SEC `EnergySEC(i,t)` in GJ/t steel

| Technology | Value | Provenance | Source |
|:-----------|:------|:-----------|:-------|
| BF-BOF | **27.30** | `[V4]` | Vol. 4 p. 15 |
| Coal-DRI-EAF | 26.20 | `[DERIVED]` | Vol. 4 Fig 2.8 sub-components |
| Coal-DRI-IF | 26.00 | `[DERIVED]` | Vol. 4 Fig 2.8 sub-components |
| NG-DRI-EAF | 12.70 | `[DERIVED]` | Vol. 4 Fig 2.8 sub-components |
| H2-DRI-EAF | 12.80 | `[DERIVED]` | Vol. 4 Fig 2.8 sub-components *(excluding electrolysis)* |
| Scrap-EAF | **1.40** | `[V4]` | Vol. 4 p. 15 |

> **Note**: `[DERIVED]` SEC values for DRI routes are computed from sub-component decompositions in Fig 2.8. The aggregate route-level SEC is not stated on a single printed line in Vol. 4 for these routes. Values are internally consistent with the figure but should be verified against the original figure data when available.

---

### 2.2 Resource Intensities `ResourceIntensity(i,r,t)`

#### Iron Ore (t ore / t steel)

| Technology | Value | Provenance | Status |
|:-----------|:------|:-----------|:-------|
| BF-BOF | 1.45 (working) | `[EXTERNAL_PENDING]` | Requires IEA/MoS confirmation |
| Coal-DRI-EAF | 1.40 (working) | `[EXTERNAL_PENDING]` | Requires IEA/MoS confirmation |
| Coal-DRI-IF | 1.40 (working) | `[EXTERNAL_PENDING]` | Requires IEA/MoS confirmation |
| NG-DRI-EAF | 1.40 (working) | `[EXTERNAL_PENDING]` | Requires IEA/MIDREX benchmark |
| H2-DRI-EAF | 1.40 (working) | `[EXTERNAL_PENDING]` | Requires IEA/Hybrit benchmark |
| Scrap-EAF | 0.0 | `[V4]` | No iron ore — scrap-only route |

**Audit finding**: Previously classified as `[DERIVED]` from "stoichiometric mass balance." The mass balance formula was not explicitly stated in Vol. 4. All iron ore intensities reclassified to `[EXTERNAL_PENDING]`. Working values retained as estimates only.

#### Scrap (t scrap / t steel)

| Technology | Value | Provenance | Status |
|:-----------|:------|:-----------|:-------|
| BF-BOF | 0.15 | `[V4]` | Vol. 4 p. 15 |
| Coal-DRI-EAF | 0.20 | `[V4]` | Vol. 4 p. 15 |
| Coal-DRI-IF | 0.15 | `[V4]` | Vol. 4 p. 15 |
| NG-DRI-EAF | 0.20 | `[V4]` | Vol. 4 p. 15 |
| H2-DRI-EAF | 0.20 | `[V4]` | Vol. 4 p. 15 |
| Scrap-EAF | **null** | `[EXTERNAL_PENDING]` | EAF melt yield not sourced from Vol. 4 |

**Audit finding (Scrap-EAF)**: Previously derived as `1.0 / 0.925 = 1.08 t/t`. The 92.5% melt yield is an industry assumption, not sourced from Vol. 4. Set to `null`. Requires MoS or IEA Indian EAF yield data. Working range: 1.05–1.15 t/t.

#### Coking Coal (t / t steel) — BF-BOF only

| Technology | Value | Provenance | Status |
|:-----------|:------|:-----------|:-------|
| BF-BOF | **null** | `[EXTERNAL_PENDING]` | Derivation from total SEC invalid |

**Audit finding**: Previously derived as `27.3 GJ/t / 29.3 GJ/t = 0.75 t/t`. This derivation incorrectly treats the entire BF-BOF multi-fuel SEC as coking coal alone. BF-BOF uses coking coal + coke oven gas + BF gas, each with different calorific values. Value set to `null`. **Requires dedicated MoS/JPC coal balance data.** Working range: 0.60–0.85 t/t.

#### Non-Coking Coal (t / t steel) — Coal-DRI routes

| Technology | Value | Provenance | Status |
|:-----------|:------|:-----------|:-------|
| Coal-DRI-EAF | **null** | `[EXTERNAL_PENDING]` | Single-fuel SEC derivation invalid |
| Coal-DRI-IF | **null** | `[EXTERNAL_PENDING]` | Single-fuel SEC derivation invalid |

**Audit finding**: Previously derived as `22.5 GJ/t / 28.0 GJ/t = 0.80 t/t`. Same single-fuel shortcut problem. **Requires JPC/MoEFCC or IEA India DRI coal survey.** Working range: 0.70–0.95 t/t.

#### Natural Gas (GJ / t steel) — NG-DRI-EAF only

| Technology | Value | Provenance | Status |
|:-----------|:------|:-----------|:-------|
| NG-DRI-EAF | **10.70** | `[V4]` | Vol. 4 p. 16 Fig 2.8 |

#### Hydrogen (kg H2 / t steel) — H2-DRI-EAF only

| Technology | Value | Provenance | Status |
|:-----------|:------|:-----------|:-------|
| H2-DRI-EAF | **55.0** | `[V4]` | Vol. 4 p. 65 |

#### Electricity — Route-Only (MWh / t steel)

| Technology | Value | Provenance | Status |
|:-----------|:------|:-----------|:-------|
| BF-BOF | 0.05 | `[V4]` | Vol. 4 p. 15 auxiliaries |
| Coal-DRI-EAF | 0.65 | `[DERIVED]` | Fig 2.8 sub-component / 3.6 |
| Coal-DRI-IF | 0.70 | `[DERIVED]` | Fig 2.8 sub-component / 3.6 |
| NG-DRI-EAF | 0.55 | `[DERIVED]` | Fig 2.8 sub-component / 3.6 |
| H2-DRI-EAF | 0.60 | `[DERIVED]` | Fig 2.8 EAF sub-component only *(excludes electrolysis)* |
| Scrap-EAF | 0.40 | `[DERIVED]` | SEC 1.4 GJ/t / 3.6 (justified: SEC = elec-only for this route) |

#### H2 Electrolysis (MWh / t H2) — System-level ONLY

| Parameter | Value | Provenance | Status |
|:----------|:------|:-----------|:-------|
| `H2ElectrolysisRecord` | **55.0** | `[V4]` | Vol. 4 p. 65 |
| `ElecForH2Steel` = 55 kg/t * 55 MWh/t H2 / 1000 | **3.025 MWh/t steel** | `[DERIVED]` | Combined at system level only |

---

### 2.3 Emissions `CO2(i, type, t)` in tCO2/t steel

| Technology | Combustion | Process | Combustion Prov. | Process Prov. |
|:-----------|:----------:|:-------:|:-----------------|:--------------|
| BF-BOF | 1.29 | 1.25 | `[V4]` p. 15 | `[V4]` p. 15 |
| Coal-DRI-EAF | 1.40 | 0.85 | `[V4]` p. 15 | `[V4]` p. 15 |
| Coal-DRI-IF | 1.45 | 0.85 | `[V4]` p. 15 | `[V4]` p. 15 |
| NG-DRI-EAF | 0.55 | 0.45 | `[V4]` p. 15 | `[V4]` p. 15 |
| H2-DRI-EAF | 0.05 | 0.00 | `[V4]` p. 15 | `[V4]` p. 65 |
| Scrap-EAF | 0.05 | 0.00 | `[V4]` p. 15 | `[V4]` p. 15 |

---

## 3. Step 5 Audit Corrections Summary

| Parameter | Old Classification | New Classification | Reason |
|:----------|:------------------|:-------------------|:-------|
| Iron ore intensities (all DRI routes) | `[DERIVED]` | `[EXTERNAL_PENDING]` | Mass balance formula not explicitly stated in Vol. 4 |
| BF-BOF coking coal (0.75 t/t) | `[DERIVED]` | `[EXTERNAL_PENDING]` + null | Single-fuel SEC derivation invalid for multi-fuel BF-BOF |
| Coal-DRI coal (0.80 t/t) | `[DERIVED]` | `[EXTERNAL_PENDING]` + null | Same single-fuel shortcut error |
| Scrap-EAF scrap (1.08 t/t) | `[DERIVED]` | `[EXTERNAL_PENDING]` + null | EAF yield 92.5% not sourced from Vol. 4 |

---

## 4. External Data Required (Priority Queue)

| Parameter | Required Source | Priority |
|:----------|:---------------|:---------|
| BF-BOF coking coal intensity | MoS/JPC Annual Coal Reports or IEA India BF benchmarks | HIGH |
| Coal-DRI non-coking coal intensity | MoS/JPC, IEA India DRI coal survey, or MoEFCC India GHG inventory | HIGH |
| Iron ore intensities (all routes) | IEA Iron & Steel Technology Roadmap 2020, or MoS process data | HIGH |
| Scrap-EAF melt yield | IEA / IISI / Indian EAF plant benchmarks | MEDIUM |
| Electricity intensities (DRI routes) | Verify vs independent IEA or IEEFA DRI electricity benchmarks | MEDIUM |

---

## 5. Unit / Definition Ambiguities

| Ambiguity | Description | Resolution |
|:----------|:------------|:-----------|
| Natural gas unit | NG-DRI-EAF uses `GJ/t steel` | Correct: GJ is the appropriate physical unit for gas on energy basis. Conversion to m3 requires calorific value (not yet sourced). |
| H2 unit (route vs electrolysis) | Route: `kg H2/t steel`; Electrolysis: `MWh/t H2` | Enforced structurally — different Pydantic record types, different units, combined only in `ResourceRegistry.calculate_elec_for_h2_steel()`. |
| SEC vs electricity intensity | SEC = system energy summary; electricity = specific input | Separation enforced by distinct Pydantic models (`EnergySECRecord` vs `ResourceIntensityRecord`) and test `test_sec_separated_from_intensities`. |
| Process vs combustion CO2 | Both are Scope 1 but different source categories | Tracked in separate `EmissionsRecord` entries per `emission_type`. Must not be summed without explicit documentation. |

---

## 6. Parameters Not Applicable (by route design)

| Parameter | Technology | Reason |
|:----------|:-----------|:-------|
| hydrogen | BF-BOF, Coal-DRI-EAF, Coal-DRI-IF, NG-DRI-EAF, Scrap-EAF | No H2 input |
| coking_coal | All DRI routes + Scrap-EAF | Only BF-BOF uses coking coal |
| non_coking_coal | BF-BOF, NG-DRI-EAF, H2-DRI-EAF, Scrap-EAF | Only Coal-DRI routes use rotary kiln |
| natural_gas | BF-BOF, Coal-DRI-*, H2-DRI-EAF, Scrap-EAF | Only NG-DRI-EAF uses gas reforming |
| iron_ore | Scrap-EAF | No ore reduction step — scrap melting only |
| electricity_h2 | All routes (route-level) | System-level parameter only, never route-level |

---

## 7. Time-Dependence Policy

No year-by-year technology improvement trajectories have been introduced in Step 5.

All records are **time-invariant** (base year 2024, `year_end = null`).

Future time dependence may be introduced in later steps only through:
- External projection datasets (e.g., IEA NZE technology improvement curves)
- Endogenous learning (Step 6+)
- Scenario-specific trajectories (CPS vs NZS)

These must be introduced with explicit provenance records.
