# DATA CLOSURE MASTER REGISTER
## India Steel Transition Model — Final Targeted Data Closure (Round 3)
**Date:** 2026-08-14

Master traceable record of every priority data item examined in the final targeted
data closure: source, evidence, normalization, RULE ZERO verdict, and where the value
now lives. Companion files: `FINAL_DATA_CLOSURE_REPORT.md`, `DATA_CLOSURE_GAPS.md`,
`PARAMETER_FREEZE_CHANGELOG.md`.

---

## 1. BF-BOF Coking Coal Intensity

| Field | Value |
|---|---|
| Parameter | Coking coal intensity, BF-BOF route |
| RULE ZERO verdict | **PROMOTE** |
| Promoted value | **0.89 t/t crude steel** (0.889) |
| Range | 0.60 (min) – 0.95 (max) |
| Source | IMC-2021 — Report of the Inter-Ministerial Committee for augmentation and consumption of domestic coking coal (Mission Coking Coal), Ministry of Coal, GoI |
| URL | http://coal.gov.in/sites/default/files/2021-01/IMC-Report.pdf |
| Page/Table | Table 1, pp. 10-11/12 |
| Evidence (exact) | 161 Mt coking coal (10–11% ash) for 181 Mt steel through blast furnace route by FY2030 (NSP-2017 basis) |
| Normalization | 161 / 181 = 0.889 t/t |
| Verification | Temp extract `imc.txt` lines ~379-387; two printed numbers, derived not invented |
| Confidence | MEDIUM |
| Caveats | FY2030 planning-demand basis; ex-PCI; likely slightly understates current actual |
| Cross-check (not promoted) | CAG-2025 SAIL audit: coke 397–496 kg/THM + CDI 38–127 kg/THM (per THM; needs crude-steel conversion) |
| Supersedes (INVALIDATED) | 0.65 = 450-550 kg/THM × 1.4 × 0.9 (SEC single-fuel shortcut, uncited) |
| Registry status | `configs/resources/steel_intensities.yaml` BF-BOF/coking_coal stays **null** (baseline invariance) |
| Frozen record | `data/external/external_parameter_freeze.yaml` → `INTENSITY_COKING_COAL_BF_BOF` = 0.89 EXTERNAL |
| Model entry | Candidate override: `configs/optimization/baseline_data_closed.yaml` → `intensity_overrides: [{route: BF-BOF, resource: coking_coal, value: 0.89, provenance: EXTERNAL}]` |
| Source manifest | `IMC-2021` |

---

## 2. Scrap-EAF Scrap Intensity

| Field | Value |
|---|---|
| Parameter | Scrap intensity, Scrap-EAF (pure-scrap) route |
| RULE ZERO verdict | **KEEP PENDING** |
| Value | none (null) |
| Source examined | worldsteel fact sheet "Steel and raw materials" (2018/current) |
| Evidence | 880 kg recycled steel (2012/2018 sheet) and 710 kg (current page) per 1000 kg crude steel |
| RULE ZERO failure | **Boundary mismatch**: figures are for the BLENDED recycled-EAF route (scrap + DRI/hot metal), NOT the model's pure-scrap route |
| Do NOT promote | 0.88 or 0.71 |
| Physical bound | pure-scrap Scrap-EAF requires scrap ≥ 1.0 t/t (yield < 100%) |
| Registry status | `configs/resources/steel_intensities.yaml` Scrap-EAF/scrap stays **null** (EXTERNAL_PENDING) |
| Frozen record | `external_parameter_freeze.yaml` → `INTENSITY_SCRAP_SCRAP_EAF` null EXTERNAL_PENDING (INVALIDATED note: 1/0.91 reciprocal uncited) |
| Diagnostic (not frozen) | 1.08 t/t in `configs/optimization/diagnostic_scrap_intensity.yaml` (EXPLICIT_DIAGNOSTIC_OVERRIDE) |
| Source manifest | `WSA-STEEL-RAW-MATERIALS` |

---

## 3. Route-Level Existing Steel Fleet

### 3.1 Aggregates — CLOSED (FROZEN_EXTERNAL context)

| Route | Capacity (Mt) | Units | Source | Note |
|---|---|---|---|---|
| BF (hot-metal ironmaking) | 95.8 | 55 | GSI/MoS Sept-2024 (FY2023-24) | IRONMAKING, not crude |
| EAF (steelmaking) | 36.61 | 34 | GSI/MoS Sept-2024 (FY2023-24) | feedstock split GAP |
| IF (steelmaking) | 68.8 | 1,032 | GSI/MoS Sept-2024 (FY2023-24) | dominant secondary route |

### 3.2 Plant-level — PROMOTED (FROZEN_EXTERNAL)

| Plant | Capacity (Mt) | Source |
|---|---|---|
| SAIL total | 19.676 | Rajya Sabha 27.03.2026 AU3982 / Lok Sabha Apr-2023 LU 5356 |
| SAIL Bhilai | 6.16 | same |
| SAIL Rourkela | 3.8 | same |
| SAIL Durgapur | 2.2 | same |
| SAIL Bokaro | 4.6 | same |
| SAIL IISCO | 2.5 | same |
| SAIL BF hot-metal (28 BFs) | 23.07 | CAG Report 38 of 2025, Table-2/§1.7 |
| RINL Vizag | 7.3 | MoS AR 2024-25 §5.3 |
| Tata Steel (India) | 20.6 | MoS AR 2024-25 §6.2 (via JPC) |
| Tata Kalinganagar | 3.0 (→8 proposal) | Tata Steel press release 20-Sep-2024 |
| JSPL total crude | 9.6 (= BF 7.3 + DRI 3.12) | JSPL disclosures |
| NMDC Nagarnar | 3.0 | NMDC disclosures (prod. from Sep-2023) |
| JSW Vijayanagar | 17.5 | stays PROJECT_PROPOSAL (no primary this round) |
| Tata Jamshedpur | 11.0 | stays PROJECT_PROPOSAL (subset of 20.6) |
| JSPL Raigarh | 3.6 | stays PROJECT_PROPOSAL |
| AM/NS Hazira | 9.0 (NG-DRI-EAF) | stays PROJECT_PROPOSAL |

### 3.3 Model treatment

- `existing_capacity_mt_aggregate: 200.333` — FROZEN context (MoS AR 2025-26 Table 3.2.2)
- `existing_capacity_per_route_mt` — **0.0 for all enabled routes** (documented gap;
  no fabrication). Loader flag `existing_capacity_data_available = False`
  (`src/steel_model/optimization/model.py:312`). `constraints.py:96-105` treats any
  existing capacity as a constant `SurvivingExisting[i,t]` (vintage limitation).
- Full register: `data/external/assets/india_steel_fleet_register.yaml` / `.csv`

---

## 4. Coal-DRI Charge-Ratio Check (DRI/IF and DRI/EAF)

| Field | Value |
|---|---|
| RULE ZERO verdict | **KEEP PENDING** (conflict) |
| Primary evidence | IBM IMYB 2022 (p.7-3/7-4): IF metallic charge ≈ 40% sponge iron + 10% cast/pig + ~50% scrap (847 IFs, 35.21 Mt crude FY21-22) |
| Secondary evidence | CEEW 2024 (30 plants, ~14% capacity): IF scrap utilisation ~12.5% average |
| Conflict | scrap share ~50% (IBM, national avg) vs ~12.5% (CEEW, clusters) → ratio unresolved |
| Do NOT promote | 0.61 (IF), 0.80 (EAF) |
| Invalidation | Prior freeze 1.2 (non-coking coal EAF), 0.92 (IF), 0.92 iron ore (IF), 1.2 iron ore (EAF) all INVALIDATED (CEEW 1.4-1.6 t/t DRI × assumed charge ratio; per-DRI basis) |
| Registry | Coal-DRI-EAF/IF non_coking_coal and iron_ore stay **null** |
| Source manifest | `IBM-IMYB-2022`, `CEEW-DRI-2024` (conflict note) |

---

## 5. Blocked / Not Acquired

| Item | Reason | Recorded in |
|---|---|---|
| JPC Annual Statistics 2024-25 (route-wise capacity) | portal registration gated | `DATA_CLOSURE_GAPS.md` |
| worldsteel fact-sheet exact page (p.18 vs p.13) | verify before citation | `DATA_CLOSURE_GAPS.md` |
| Exact title of MoS/Govt Sept-2024 fleet publication | verify before citation | `DATA_CLOSURE_GAPS.md` |
| EAF feedstock split (NG-DRI-EAF vs Scrap-EAF vs Coal-DRI-EAF) | not tabulated in acquired sources | `DATA_CLOSURE_GAPS.md` |

---

## 6. Where Everything Lives (index)

- Frozen parameter records: `data/external/external_parameter_freeze.yaml` + `.csv`
- Annotated registry: `configs/resources/steel_intensities.yaml` (values unchanged)
- Fleet register: `data/external/assets/india_steel_fleet_register.yaml` + `.csv`
- Source manifest: `data/external/source_manifest.yaml`
- Candidate config: `configs/optimization/baseline_data_closed.yaml`
- Candidate run config: `configs/runs/mode_a_data_closed.yaml`
- Candidate run artifact: `results/20260814_214637_mode_a_data_closed_7fe99c61`
- Official baseline artifact: `results/20260814_214648_mode_a_baseline_d1084149`
- Tests: `tests/test_data_closure.py`
