# India Transition Lab — Complete Project State
*Generated: 2026-09-01 | Author: es1251286@iitd.ac.in (IIT Delhi)*

---

## 1. Project Overview

**India Transition Lab** is a multi-sector, multi-scenario energy transition modelling platform for India, calibrated to NITI Aayog's India Energy and Climate Report Vol.4 (2023). It covers 5 sectors: **Steel, Cement, Aluminium, Textile, Fertiliser**.

Each sector has:
- A **Python FastAPI backend** running a real **scipy HiGHS MILP/LP** model
- A **Next.js 16 App Router frontend** at `D:\niti\unified-frontend` (port 3010) with shared UI across all sectors

---

## 2. Repository Layout

```
D:\niti\
├── unified-frontend/          # Next.js 16, port 3010 — single app for all 5 sectors
├── sector-backends/           # FastAPI backends for cement/aluminium/textile/fertiliser
├── steel-transition-model/    # Full Pyomo/HiGHS MILP for steel (most mature)
├── start_all.ps1              # Launcher: starts all 5 backends + frontend
├── cement-transition-model/   # Legacy (superseded by sector-backends)
├── aluminium-transition-model/
├── fertiliser-transition-model/
├── textile-transition-model/
├── steel_demand_forecasting_v2/
└── pdf soyrces/               # Source PDFs (Vol.4, IEA, WorldSteel)
```

---

## 3. Running Services

| Port | Sector      | Engine              | File                                 |
|------|-------------|---------------------|--------------------------------------|
| 3010 | ALL         | Next.js 16 App Router | `D:\niti\unified-frontend`          |
| 8000 | Steel       | Pyomo MILP (HiGHS)  | `D:\niti\steel-transition-model\webapp\app\main.py` |
| 8001 | Cement      | scipy MILP (HiGHS)  | `D:\niti\sector-backends\cement_backend_v3.py`      |
| 8002 | Aluminium   | scipy MILP (HiGHS)  | `D:\niti\sector-backends\aluminium_backend_v3.py`   |
| 8003 | Textile     | scipy MILP (HiGHS)  | `D:\niti\sector-backends\textile_backend_v3.py`     |
| 8004 | Fertiliser  | scipy MILP (HiGHS)  | `D:\niti\sector-backends\fertiliser_backend_v3.py`  |

**Start everything**: `powershell -ExecutionPolicy Bypass -File D:\niti\start_all.ps1`

---

## 4. Backend API (all sectors share the same contract)

```
GET  /health                 → {"status":"ok", "routes": [...], "scenarios": [...]}
GET  /api/scenarios          → list of available scenarios
GET  /api/routes             → list of routes with economics
GET  /api/demand-trajectories → 4 demand trajectory options
POST /api/run                → run a scenario; body: {scenario, carbon_price, ...}
POST /api/lab/run            → run with custom overrides (Lab page); see §7 below
```

All backends return:
```json
{
  "scenario": "CPS",
  "status": "OPTIMAL",
  "yearly_results": {
    "2024": {
      "total_production": 144.29,
      "co2_intensity": 2.54,
      "co2_total": 366.5,
      "production_by_route": {"BF-BOF": 120.0, "Scrap-EAF": 24.29, ...}
    },
    ...
  }
}
```

---

## 5. Steel Model (most mature, full MILP)

### Location
`D:\niti\steel-transition-model/`

### Routes (6 total)
| Route       | Status     | CAPEX $/t | Source               |
|-------------|------------|-----------|----------------------|
| BF-BOF      | ENABLED    | 318       | IEA 2020 FROZEN      |
| NG-DRI-EAF  | ENABLED    | 458       | IEA 2020 FROZEN      |
| Scrap-EAF   | ENABLED    | 108       | IEA 2020 FROZEN      |
| Coal-DRI-EAF| ENABLED    | 321       | Cross-ref synthesis  |
| Coal-DRI-IF | ENABLED    | 325       | Cross-ref synthesis  |
| H2-DRI-EAF  | ENABLED    | 642       | PROJECT_PROPOSAL     |

### Key Config Files
- `configs/optimization/baseline.yaml` — Mode A baseline (all 6 routes, discount_rate=0.08)
- `configs/optimization/mode_b_policy.yaml` — CPS + NZS policy scenarios (cutoffs, floors)
- `configs/resources/steel_intensities.yaml` — Resource intensities (GJ/t, tCO2/t)
- `configs/parameters/external_parameters.yaml` — Cross-referenced Coal-DRI economics

### Key Invariants
- **Baseline objective**: 1,726,583.3837816007 USD (frozen, Mode A, all 6 routes)
- **Existing capacity** (Vol.4 FY2024-25): BF-BOF=80, Coal-DRI-EAF=14, Coal-DRI-IF=78, NG-DRI-EAF=12, Scrap-EAF=16, H2-DRI-EAF=0 (all Mt)
- **BF-BOF NZS NCAP cutoff**: 2057 (capacity enters by 2060 with 3yr lead)
- **Mode A**: no policy gates, no learning, no dynamic scrap
- **Mode B**: adds policy cutoffs (BF-BOF 2057, NG-DRI-EAF 2040, Coal-DRI-IF 2030) + production floors

### Test Suite Status (as of 2026-09-01)
```
494 passed, 27 failed   (was 448 passed, 82 failed)
```
Remaining failures: `test_scrap_price_path` (3), `test_scrap_regression` (2), `test_uncertainty_pathway` (4), `test_backend_guardrails` (2), `test_benchmark_status` (2), `test_data_closure` (2), `test_deployment` (1), `test_explainability` (1), `test_internal_completeness` (3), `test_learning_loop` (2), `test_m1_guardrails` (1), `test_provenance_gating` (3), `test_result_schema` (1).

**Update (2026-12-09)**: re-ran the full suite while verifying this session's
`main.py` change (`python -m pytest tests/ -q`) — **521 passed, 0 failed**
(521 = 494+27, so every previously-failing test now passes). Whatever fixed
them was never recorded in this document; no PR/commit message in the
current git log between 2026-09-01 and now mentions it, so the fix most
likely happened in one of the uncommitted research-session changes that
`git commit 6fa184d` (this session) finally brought into version control.
Not investigated further — flagged here so it stops being listed as a known
gap.

---

## 6. Non-Steel Backends (sector-backends/)

### Common Pattern
Each backend (`cement_backend_v3.py`, etc.) is a FastAPI app + `solve()` function that:
1. Takes scenario parameters (carbon_price, capex_multiplier, resource price adjs, etc.)
2. Builds a cost vector `c[]` over routes × time periods
3. Applies HiGHS MILP via `scipy.optimize.milp`
4. Returns yearly_results dict

### Cement Backend (`cement_backend_v3.py`, port 8001)
**Routes**: Coal-Blended (base), AltFuel-Blended, Coal-LC3, CCUS-Blended, Coal-OPC
**Key `solve()` params**:
```python
coal_price_adj: float = 0.0       # $/t adjustment to coal price
elec_price_adj: float = 0.0       # $/MWh adjustment to electricity
pli_active: bool = True           # Production-Linked Incentive
ccus_active: bool = False         # CCUS route enabled
lc3_active: bool = True           # LC3 cement route enabled
alt_fuel_active: bool = True      # Alt-fuel blending enabled
capex_by_route: Dict[str,float]   # per-route CAPEX multiplier
alt_fuel_cap: float = 0.80        # max fraction from AltFuel route
discount_rate_adj: float = 0.0    # ±ppt adjustment to WACC
```

### Aluminium Backend (`aluminium_backend_v3.py`, port 8002)
**Routes**: Coal-Smelting (base), Grid-Electrolysis, RE-Electrolysis, Inert-Anode, Secondary-Al
**Key `solve()` params**:
```python
coal_price_adj: float = 0.0       # $/MWh coal power adjustment
re_price_adj: float = 0.0         # $/MWh RE electricity adjustment
grid_price_adj: float = 0.0       # $/MWh grid electricity adjustment
pli_active: bool = True
inert_anode_active: bool = True   # Inert anode (no anode CO2)
secondary_cap_pct: float = 0.45   # max fraction from Secondary-Al
capex_by_route: Dict[str,float]
discount_rate_adj: float = 0.0
```

### Textile Backend (`textile_backend_v3.py`, port 8003)
**Routes**: Coal-Processing (base), Gas-Processing, Biomass-Processing, RE-Processing, Circular-Textiles
**Key `solve()` params**:
```python
coal_price_adj, gas_price_adj, biomass_price_adj, re_price_adj: float
pli_active: bool = True
circular_active: bool = True
gas_active: bool = True
biomass_active: bool = True
biomass_cap: float = 0.50         # max fraction from Biomass route
circular_cap: float = 0.40        # max fraction from Circular route
capex_by_route: Dict[str,float]
discount_rate_adj: float = 0.0
```

### Fertiliser Backend (`fertiliser_backend_v3.py`, port 8004)
**Routes**: Coal-Ammonia (base), NG-SMR, NG-SMR-CCUS, Green-H2-Urea, Bio-Ammonia
**Key `solve()` params**:
```python
gas_price_adj, coal_price_adj, biomass_price_adj: float
pli_active: bool = True
ccus_active: bool = False         # NG-SMR-CCUS route enabled
bio_ammonia_active: bool = True
ng_smr_active: bool = True
bio_cap: float = 0.35             # max fraction from Bio-Ammonia
capex_by_route: Dict[str,float]
discount_rate_adj: float = 0.0
```

---

## 7. Frontend (unified-frontend/, port 3010)

### Tech Stack
- **Next.js 16** App Router, TypeScript, Tailwind CSS v4
- **Recharts** for charts
- **lucide-react** for icons

### Route Structure
```
app/
├── page.tsx                   # Landing (sector selector)
├── [sector]/
│   ├── layout.tsx             # Shared sector nav (Overview/Pathway/Technologies/Demand/Lab/…)
│   ├── page.tsx               # Sector overview (hero KPIs, route cards)
│   ├── pathway/page.tsx       # CPS vs NZS dual scenario comparison
│   ├── technologies/page.tsx  # Per-route economics table
│   ├── demand/page.tsx        # 4 demand trajectory explorer
│   ├── lab/page.tsx           # 🔬 Scenario Lab (full parameter control)
│   ├── uncertainty/page.tsx   # Sensitivity bands
│   ├── evidence/page.tsx      # Source cross-references
│   └── trust/page.tsx         # Scientific validation status
```

### Key lib files
```
lib/
├── sectors.ts          # Sector registry (all config + Vol.4 reference data)
├── api.ts              # runScenario(), runLab(), fetchDemand() — talks to backends
├── format.ts           # fmt1(), fmt2() — number formatters
├── export.ts           # exportYearlyCSV()
├── url-state.ts        # Lab share-link serialisation
└── colors.ts           # Route color palette
```

### Lab Page — Full Parameter Surface (`app/[sector]/lab/page.tsx`)
The lab has parity with the original steel model. For each sector:

**All sectors**:
- Demand model selector (NITI Vol.4 / Historical trend / India Policy Consensus / International)
- Carbon price trajectory ($/tCO₂ at 2030/2050/2070)
- Economics & Finance: green premium, WACC, discount rate adj (±ppt), grid EI 2070

**Steel-specific**:
- Green H₂ cost ($/kg at 2030/2050)
- Resource prices ±adj: iron ore, scrap, nat gas, electricity, coking coal, non-coking coal
- Toggles: Dynamic Scrap, Learning Curves, CCUS, Deployment Dynamics
- Route CAPEX: H₂-DRI-EAF, NG-DRI-EAF, Scrap-EAF

**Cement-specific**:
- Resource prices: coal ±$/t, electricity ±$/MWh
- Toggles: PLI Scheme, LC3 Cement, Alt. Fuels, CCUS
- Route CAPEX: CCUS, LC3, AltFuel
- Supply: alt-fuel cap %

**Aluminium-specific**:
- Resource prices: coal power ±$/MWh, grid elec ±$/MWh, RE elec ±$/MWh
- Toggles: PLI Scheme, Inert Anode
- Route CAPEX: RE-Electrolysis, Inert-Anode, Secondary-Al
- Supply: secondary-Al cap %

**Textile-specific**:
- Resource prices: coal, gas, biomass, RE elec (all ±adj)
- Toggles: PLI/PM MITRA, Gas Route, Biomass Route, Circular
- Route CAPEX: RE-Processing, Circular, Biomass
- Supply: biomass cap %, circular cap %

**Fertiliser-specific**:
- Resource prices: nat gas, coal, biomass (all ±adj)
- Green H₂ cost ($/kg at 2030/2050)
- Toggles: NGHM PLI, CCUS (Blue NH₃), Bio-Ammonia, NG-SMR
- Route CAPEX: Green H₂-Urea, Bio-Ammonia, NG-SMR+CCUS
- Supply: bio-ammonia cap %

### Lab Payload (POST /api/lab/run)
```json
{
  "scenario": "LAB",
  "carbon_price": {"2030": 10, "2050": 100, "2070": 200},
  "capex_multiplier": 1.0,
  "green_premium": 0,
  "wacc": 0.12,
  "grid_ei_2070": 0.05,
  "demand_anchors": {"2024": 144, "2050": 500, "2070": 821},
  "discount_rate_adj": 0,
  "capex_by_route": {"H2-DRI-EAF": 1.0, "NG-DRI-EAF": 1.0},
  "coal_price_adj": 0,
  "elec_price_adj": 0,
  "pli_active": true,
  "ccus_active": false,
  ...sector-specific toggles...
}
```

---

## 8. Vol.4 Reference Values (key calibration anchors)

### Steel
- Production 2024: 144.29 Mt | 2050: 624 Mt | 2070: 821 Mt
- CO₂ intensity CPS 2024: 2.54 | 2050: 2.20 | 2070: 2.05 tCO₂/t
- CO₂ intensity NZS 2024: 2.54 | 2050: 1.40 | 2070: 0.25 tCO₂/t

### Cement
- Production 2024: 390 Mt | 2070 CPS: ~800 Mt | 2070 NZS: ~700 Mt
- CO₂ intensity CPS 2070: 0.52 tCO₂/t | NZS 2070: 0.12 tCO₂/t

### Aluminium
- Production 2024: 4.1 Mt | 2070: ~15 Mt
- CO₂ intensity CPS 2070: 8.5 tCO₂/t | NZS 2070: 1.2 tCO₂/t

### Textile
- Production 2024: 7.5 Mt fibre | 2070: ~18 Mt
- CO₂ intensity CPS 2070: 2.1 tCO₂/t | NZS 2070: 0.3 tCO₂/t

### Fertiliser
- Production 2024: 14 Mt N | 2070: ~25 Mt N
- CO₂ intensity CPS 2070: 1.8 tCO₂/tN | NZS 2070: 0.15 tCO₂/tN

---

## 9. Critical Design Decisions & Known Issues

### Steel model
1. **6-route model** (not 3): BF-BOF, Coal-DRI-EAF, Coal-DRI-IF, NG-DRI-EAF, H2-DRI-EAF, Scrap-EAF all enabled.
2. **Existing capacity** at t=2024: sourced from MoS Annual Report 2025-26 Table 3.2.2. BF-BOF=80 Mt (largest fleet).
3. **H2-DRI-EAF economics** are PROJECT_PROPOSAL (IEA 2020 / IRENA 2023 cross-section). They are included in the model but flagged as proposal-level.
4. **Coal-DRI economics** from cross-reference synthesis (`external_parameters.yaml`), marked as EXTERNAL_CROSSREF.
5. **Mode B policy**: BF-BOF NCAP cutoff 2057 (NZS), not 2060. The distinction is important: cutoff means "no new capacity ordered after 2057 so last Mt enters service by 2060 with 3-yr lead time."
6. **Frozen baseline objective**: 1,726,583.3837816007 USD (Mode A, all 6 routes, discount_rate=0.08, 2024-2070).

### Scrap price chain
- The `test_scrap_price_path.py` failures indicate the scrap pricing path has changed. Scrap cost is now COMPUTED (not UNAVAILABLE).

### BF-BOF cycling (resolved)
- Previously: BF-BOF investment cycled on/off because the optimizer could build BF-BOF cheaply near-term. Fixed via: (a) NCAP cutoff 2024 for Mode A (no new BF-BOF post-2024 in baseline), (b) monotonic production constraint in Mode B NZS.

### Lab page
- The Lab page (`app/[sector]/lab/page.tsx`) was recently rewritten with steel-model parity for all 5 sectors.
- TypeScript: 0 errors. Build: 11 routes, all clean.

---

## 10. How to Restart Everything

```powershell
# Kill old processes
Get-NetTCPConnection -LocalPort 3010,8000,8001,8002,8003,8004 -ErrorAction SilentlyContinue | 
  Select-Object -ExpandProperty OwningProcess | Sort-Object -Unique | 
  ForEach-Object { Stop-Process -Id $_ -Force -ErrorAction SilentlyContinue }

# Start fresh
powershell -ExecutionPolicy Bypass -File D:\niti\start_all.ps1

# Health check
Invoke-RestMethod http://localhost:8000/health
Invoke-RestMethod http://localhost:8001/health
Invoke-RestMethod http://localhost:8002/health
Invoke-RestMethod http://localhost:8003/health
Invoke-RestMethod http://localhost:8004/health
```

---

## 11. Key Source Files (read these first)

| File | Purpose |
|------|---------|
| `D:\niti\unified-frontend\lib\sectors.ts` | All sector config, Vol.4 anchors, route colors |
| `D:\niti\unified-frontend\lib\api.ts` | API call wrappers |
| `D:\niti\unified-frontend\app\[sector]\lab\page.tsx` | Lab page — full parameter UI |
| `D:\niti\sector-backends\cement_backend_v3.py` | Cement MILP backend |
| `D:\niti\sector-backends\aluminium_backend_v3.py` | Aluminium MILP backend |
| `D:\niti\sector-backends\textile_backend_v3.py` | Textile MILP backend |
| `D:\niti\sector-backends\fertiliser_backend_v3.py` | Fertiliser MILP backend |
| `D:\niti\steel-transition-model\src\steel_model\optimization\model.py` | Full steel MILP (3000+ lines) |
| `D:\niti\steel-transition-model\configs\optimization\baseline.yaml` | Steel baseline config |
| `D:\niti\steel-transition-model\configs\optimization\mode_b_policy.yaml` | CPS/NZS policy config |
| `D:\niti\steel-transition-model\webapp\app\main.py` | Steel FastAPI entry point |

---

## 12. Ongoing Work (as of 2026-09-01)

- **Steel test suite**: 494 passing, 27 failing. Actively fixing stale tests from 3→6 route model evolution.
- **Lab UI**: All 5 sector labs now have full parameter surface (resource prices, route CAPEX, supply constraints, discount rate, technology toggles). Verified in browser.
- **Sector backends**: All 4 non-steel backends updated with new `solve()` parameters matching the Lab UI.

---

## 13. Steel Research Extension (started 2026-10-06)

**Status: FEASIBILITY STUDY COMPLETE — 4 runs verified, interventions classified**

Goal: Extend the steel model with novel interventions for research demonstration, following the Sources → Reference Scenarios → Common Parameters → Gaps → Interventions methodology.

### Research document
`D:\niti\steel-transition-model\research\steel_sector_research.md` — §§1–14 complete

### Baseline Verification (2026-10-06)
- **Live CPS objective: 2,037,445.66 MUSD** (18% higher than frozen 1,726,583.38 — expected; due to Step 25/26 model updates reducing carbon price from $130→$35 and adding BF-BOF floor constraints)
- **2030 intensity: 2.439 tCO₂/t** vs MoS target 2.2 — gap of 0.239 tCO₂/t under CPS alone

### Intervention Classification

| INT_ID | Name | Override Key | Classification | Key Finding |
|--------|------|-------------|---------------|-------------|
| INT-01 | CCTS-faithful carbon signal | `carbon_price.trajectories.CPS` | **CONFIRMED INTERVENTION** | NG-DRI surge to 39% by 2050; 2030 EI approaches MoS target (2.249 vs 2.2) |
| INT-02 | Delayed H₂ cost | `resource_price_trajectories.hydrogen...` | **SENSITIVITY SCENARIO** | H₂ supply cap is binding; price makes zero difference to deployment volume |
| INT-03 | CCUS on BF-BOF | `ccus.enabled` | **CONFIRMED INTERVENTION** | Most powerful lever: −69.6% CO₂ 2050; 690 Mt captured; beats MoS target by 59% |
| INT-04 | SEC acceleration | `sec_improvement.by_scenario.CPS` | **SENSITIVITY SCENARIO** | Efficiency paradox: better SEC → more cheap coal → +10.3% CO₂ by 2070 |
| INT-05 | Scrap supply acceleration | `dynamic_scrap.collection_rate` | **REQUIRES MODEL EXTENSION** | 2-line fix: add collection_rate/processing_yield to ALLOWED_OVERRIDE_KEYS in scenarios.py |

### Run Results Summary (all status: OPTIMAL)

| Run | Intervention | CO₂ 2050 | Δ CO₂ 2050 | CO₂ 2070 | Δ CO₂ 2070 | EI 2030 |
|-----|-------------|----------|------------|---------|------------|---------|
| RUN-0 | CPS Baseline | 1,014.7 Mt | — | 645.8 Mt | — | 2.439 |
| RUN-1 | CCTS Carbon | 784.2 Mt | −22.7% | 395.0 Mt | −38.8% | 2.249 |
| RUN-2 | Delayed H₂ | 1,014.7 Mt | 0% | 645.8 Mt | 0% | 2.439 |
| RUN-3 | CCUS | **308.8 Mt** | **−69.6%** | **166.2 Mt** | **−74.3%** | **0.901** |
| RUN-4 | SEC Accel | 980.3 Mt | −3.4% | 712.5 Mt | **+10.3%** | 2.391 |

Raw results: `D:\niti\steel-transition-model\research\intervention_results\intervention_results.json`

### Validation Findings (2026-10-07)
1. **NG-DRI gas cap — MODEL LIMITATION**: No gas supply cap exists; only H₂ supply cap. INT-01 CCTS result (NG-DRI → 39.4% by 2050) is valid as "technology-neutral carbon pricing" but overstates NG-DRI buildout vs India gas reality.
2. **CCUS 690 Mt — INTERNALLY CONSISTENT, FRAMING CORRECTED**: `ccus.enabled=True` applies CCUS to ALL 4 eligible routes (BF-BOF 56%, NG-DRI 85%, Coal-DRI-IF/EAF 85%). Manual check: BF-BOF 243 + Coal-DRI-EAF 226 + Coal-DRI-IF 129 + NG-DRI 91 = 689 Mt ✓. Intervention should be labeled "Comprehensive CCUS" not "BF-BOF only."
3. **INT-05 extension complete**: `"dynamic_scrap"` added to ALLOWED_OVERRIDE_KEYS in `webapp/app/scenarios.py`. Override path: `dynamic_scrap.collection.collection_rate` → `{"value": 0.90, "provenance": "..."}`.

### RUN-5 Scrap Acceleration (collection_rate 0.80→0.90)
- Scrap 2050: +24.3% (118→147 Mt); scrap share: 18.9%→**23.5%** (IEA SDS target: ~25%)
- Scrap 2070: +14.1% (289→330 Mt); scrap share: 35.2%→**40.2%** (matches NZS target)
- CO₂ 2050: −3.6%; CO₂ 2070: **−10.7%**; cost: **−5,507 MUSD** (cost-saving)
- Classification: **CONFIRMED INTERVENTION (negative MAC)**

### Final Intervention Set

| ID | Classification | CO₂ 2070 Δ | Cost Δ |
|----|---------------|------------|--------|
| INT-01 CCTS Carbon | CONFIRMED INTERVENTION | −38.8% | +9.5% |
| INT-02 H₂ cost | SENSITIVITY (cap-binding, price irrelevant) | 0% | +0.3% |
| INT-03 Comprehensive CCUS | CONFIRMED INTERVENTION | −74.3% | +9.1% |
| INT-04 SEC | SENSITIVITY (efficiency paradox: +10.3% 2070 CO₂) | +10.3% | −1.0% |
| INT-05 Scrap acceleration | CONFIRMED INTERVENTION (cost-saving) | −10.7% | −0.3% |

### Immediate Next Steps
1. **Workbook population**: `reference_data_workflow/` — source_register, scenario_register, data_extraction, gap_register
2. **Run validator**: `python reference_data_workflow/scripts/validate_workbook.py`
3. **Future model extensions** (not done): NG gas supply cap; route-specific CCUS toggle

### Code Change Made (minimal, 1 line)
`steel-transition-model/webapp/app/scenarios.py` — `"dynamic_scrap"` added to ALLOWED_OVERRIDE_KEYS (line 59)

**No Pyomo model code, constraints, or objective was modified.**

### Sources reviewed
- IEA 2020 Iron and Steel Technology Roadmap (190 pages, full)
- MoS-CEEW 2024 Greening the Steel Sector (436 pages, key sections)
- CEEW 2026 SME Clusters Green Steel (106 pages, full)
- LSE Grantham Aug 2025: CCTS and steel sector
- Web research: CCTS targets/prices, IOC H₂ auction, NGHM cost trajectory

---

---

## 14. Steel Research Report (2026-10-07)

**Status: COMPLETE — terminology frozen after final cleanup pass**

- Final document: `D:\niti\Steel_Transition_Research_Report.docx`
- File size: ~603 KB
- Figures: 11 (Figures 1–11, all generated from verified model run data)
- Main tables: 19 (including master results, gap classification, intervention definitions, 2030 target comparison)
- Evidence base: 8 sources (IEA ISTR, MoS-CEEW, CEEW 2026, CCTS, NGHM, IOC, WorldSteel, NITI Vol.4)
- Sections: Title Page, Executive Summary, §1–14, Appendices A–E, References

### Case Classification (neutral terminology — no "confirmed" claims)

| ID | Classification | CO₂ 2070 Δ | Key caveat |
|----|---------------|------------|------------|
| INT-01 CCTS Carbon | Intervention case tested | −38.8% | NG-DRI surge = model artefact (ML-01: no gas cap) |
| INT-02 Delayed H₂ | Sensitivity case | 0% | H₂ supply cap binding; price irrelevant |
| INT-03 Comprehensive CCUS | Intervention case tested | −74.3% | Simultaneous; realistic rollout phased |
| INT-04 SEC Acceleration | Diagnostic/caution case | +10.3% | Efficiency paradox — coal routes benefit from uniform SEC |
| INT-05 Scrap (CR=0.90) | Stress-test case | −10.7% | 90% = researcher-defined international benchmark; NOT India target |

**Framing rules locked in document:**
- NITI Vol.4 = external demand/intensity calibration anchor; CPS = internal intervention-testing baseline
- CCUS claim: "among the cases tested, produces the largest modelled emissions reduction" (not "most powerful lever")
- 90% scrap CR: "researcher-defined international-benchmark stress scenario, not an India-specific target"
- All results framed as model outputs under stated assumptions, not forecasts
- Methodology chain: "selected meaningful gap" → "intervention/sensitivity/diagnostic case" (not "confirmed gap" → "confirmed intervention")

### Workbook Validator Status
PASS — 1152 checks, 0 errors (last run: 2026-10-07)

### Outstanding model extensions (not done)
- ML-01: Add ng_supply_cap (analogous to h2_supply_cap) — 3-line model extension
- ML-02: Route-specific CCUS toggle
- Route-specific SEC improvement override
- Time-varying scrap collection rate trajectory

---

*This document describes the project as of 2026-10-07. Generated by Claude Sonnet 4.6.*

---

## Methodology Audit (October 2026)

**Completed: 2026-10-09 | Output: D:\niti\India_Steel_Research_Brief_v3.docx**

### What Was Corrected

**Correction 1 — CPS-centric framing removed:**
v2 of the master reference document (India_Steel_Research_Brief_v2.docx) treated the model's CPS
scenario as the beginning of the research methodology. CPS is an internal model configuration —
a set of parameter values for a cost-minimisation LP — not a published external pathway. The v3
document restructures the methodology to start from external published sources (IEA, CEEW 2021/2026,
MoS-CEEW 2024, NITI Vol.4) in Sections 2-5, and introduces CPS only in Section 7 as an internal
comparison baseline for computing intervention deltas.

**Correction 2 — Demand source selection justified:**
v2 used NITI Aayog Vol.4 as the sole demand reference without demonstrating that alternatives were
assessed. v3 Section 3 presents a structured multi-source demand assessment covering five sources:
- NITI Aayog Vol.4 (2026): 255/624/821 Mt at 2030/2050/2070 — used as model anchor
- IEA India Steel (2020/2022): STEPS 230/520 Mt; SDS 200/450 Mt — not used (global model scope)
- CEEW 2021: 220/500/600-650 Mt — not used (treats demand as input, not projected from first principles)
- MoS NSP 2024: 300 Mt 2030 target — not used (aspirational policy target, not techno-economic projection)
- Model-fitted logistic S-curve: 251/555/669 Mt — available as toggle; not primary basis
Explicit justification for NITI Vol.4 selection and reasons for non-adoption of alternatives are
documented in Section 3.3 of v3.

### New Document Location
- `D:\niti\India_Steel_Research_Brief_v3.docx` (1,238,083 bytes / ~1.2 MB)
- 187 paragraphs, 45 tables, 14 charts embedded
- 11 sections following corrected methodology sequence

### Intervention Candidates: Post-Screening Status

All five intervention candidates survive screening after checking against published literature:

| ID | Candidate | Published coverage | Screening decision |
|----|-----------|-------------------|-------------------|
| INT-01 | CCTS carbon price | PARTIAL (IEA global only; CCTS schedule not applied) | ADDITIONAL INTERVENTION |
| INT-02 | Delayed H2 cost decline | PARTIAL (range noted; trajectory shape impact not tested) | ADDITIONAL INTERVENTION |
| INT-03 | CCUS on BF-BOF | PARTIAL (IEA SDS global; no India-calibrated scenario) | ADDITIONAL INTERVENTION |
| INT-04 | Coal-DRI SEC improvement | ABSENT from all sources as quantified scenario | ADDITIONAL INTERVENTION |
| INT-05 | Scrap CR acceleration (0.90) | PARTIAL (identified; no calibrated CR policy lever model) | ADDITIONAL INTERVENTION |

Key new findings from interventions:
- INT-02: H2 cost delay produces ZERO CO2 change (supply cap is the binding constraint, not cost)
- INT-04: Coal-DRI efficiency improvement raises CO2 by +10.3% (efficiency paradox, first documented for India)
- INT-03: CCUS is the highest single-lever reduction (-74.3%); 690 Mt cumulative by 2050

### What Remains Unresolved

1. **ML-06: IEA/CEEW demand trajectories not run** — All five interventions use NITI demand (821 Mt 2070).
   The 500-550 Mt IEA trajectory would produce lower absolute CO2 but similar intensity trajectories.
   Testable via demand_anchors_mt override key.

2. **ML-07: Combined intervention runs not done** — CCUS + carbon price + scrap combination likely
   produces larger reductions than sum of parts. Interaction effects undocumented.

3. **H2 supply cap sensitivity** — SIGHT Round 2 data not yet available. INT-02's finding (supply cap
   dominates H2 cost) needs retesting when Round 2 awards are made.

4. **Calibration gap: H2-DRI share** — Model produces 7.3% H2-DRI in 2050 vs IEA SDS 15-20%.
   Documented as a calibration difference (SIGHT supply cap binding). Testable via h2_supply_cap override.

---

## Reconciliation Pass (2026-10-10)

**Completed: 2026-10-10 | Output: `D:\niti\India_Steel_Research_Brief_v4.docx` — supersedes v3**

This pass audited whether v3's and research.md's prose claims about run configurations and
carbon-price values are actually traceable to code, config files, and the scripts that produced
the numbers in `research/intervention_results/`. v1–v3 are retained as historical drafts; v4
corrects the following without re-running the model.

### What Was Reconciled

1. **Run-config traceability (checked against `results/*/config_snapshot.yaml`, all 2,980
   directories).** Only RUN-0 (CPS baseline, objective 2037445.6639) has a matching snapshot
   — `results/20260821_172355_mode_b_policy_cps_c568f402/` (exact match to 10 decimals).
   RUN-1 through RUN-5 have **no match anywhere in `results/`** — the directory's most recent
   entries are dated 20 Sep 2026, before the 2026-10-06/07 intervention runs. RUN-1–RUN-5 are
   traceable only via two uncommitted scratchpad scripts (`run_interventions.py`,
   `run_scrap_validation.py`), which bypass the standard run pipeline entirely (no
   `run_manifest.json` / `config_snapshot.yaml` / `results.json` written). **Action item:**
   copy both scripts into the repository (e.g. `steel-transition-model/research/scripts/`) so
   these 5 results are no longer dependent on a session-scoped temp directory.

2. **CPS carbon price has two different values in the live codebase.** `webapp/app/scenarios.py`
   (Lab-facing) uses $2→$130/tCO2 by 2070; `configs/optimization/mode_b_policy.yaml` (the config
   actually loaded for every one of RUN-0–RUN-5) uses $2→$8(2030)→$35(2070) — reduced from $130
   at an earlier "Step 25" per the file's own comment. research.md §1/§4.1/§6.3 and v3 Table 29/
   ML-03 all quote the stale $130 figure when framing GAP-STL-001 ("CPS overstates CCTS"). Using
   the value actually in effect for the runs, CPS 2030 = $8/tCO2 is *below* the CCTS Phase 1
   range ($5–11, Climate Decode) — the opposite of the overstatement claim. The mechanism gap
   (absolute price vs. CCTS's intensity-based compliance) is unaffected and stands; the magnitude
   framing does not survive as stated. Not resolved: which of the two numbers should be the
   single source of truth going forward — left as a decision for the research lead.

3. **Carbon-price mechanism verified from source** (`src/steel_model/optimization/objective.py`
   L164–178): a plain USD/tCO2 adder on total CO2 in the objective (`c[...] += df[t]*cp`). Never
   intensity-based. "Faithful CCTS simulation" is not an appropriate description of any
   carbon-price run in this model, regardless of the dollar trajectory chosen.

4. **CCUS eligible_routes verified directly** from `configs/optimization/mode_b_policy.yaml`:
   BF-BOF, NG-DRI-EAF, Coal-DRI-IF, Coal-DRI-EAF (4 of 6 routes), confirming research.md §15.2's
   own reconstruction (243.3+225.5+129.2+91.2 ≈ 690 Mt at 2050). INT-03 is "Comprehensive CCUS
   (4-route)" everywhere in v4, not "CCUS on BF-BOF."

5. **INT-01's executed trajectory does not match any of research.md's three proposed variants**
   (CCTS_Weak/Moderate/Strong) nor v3's stated "$3/t(2027)→$24/t(2070)" (untraceable, dropped as
   a v3 error). The actual override from `run_interventions.py` L127–139 is a fourth trajectory:
   $2(2024)→$10(2026)→$13(2028)→$15(2030)→$25(2035)→$45(2040)→$80(2050)→$110(2060)→$130(2070).

6. **INT-04 (SEC Acceleration) ran SEC improvement alone**, with no added carbon-price override
   (`run_interventions.py` L182–189: only `sec_improvement.by_scenario.CPS`). research.md's own
   INT-04 design (§8, CCTS_EE_Only: 12% SEC + $10–15 carbon price combined) was never executed.
   The "+10.3% adverse 2070 CO2 / efficiency paradox" finding stands as a model-structure result
   for SEC-in-isolation, not as a test of combined CCTS compliance.

7. **2030 demand anchor (255 Mt) verified.** Not a coded `demand_anchors_mt` waypoint (the model
   only codes 2024/2050/2070: 144.29/624.00/821.00 Mt) — it is Vol.4's own FY2030-31 narrative
   production target (`vol4_industry.txt` line 1280), which happens to match the model's linear
   interpolation between its real anchors to within 0.1 Mt. Correct and well-sourced, but should
   be described as consistent-with, not coded-as, a model anchor.

8. **Classification corrected** from PROJECT_STATE's and v3's "all five candidates survive
   screening" to research.md's own §13.4/17.1 verdicts: **3 CONFIRMED INTERVENTIONS**
   (INT-01 carbon price, INT-03 comprehensive CCUS, INT-05 scrap acceleration — genuine policy
   levers) vs. **2 SENSITIVITY SCENARIOS** (INT-02 H2 delay — cap-binding, price irrelevant;
   INT-04 SEC — adverse efficiency paradox). Both tiers are legitimate research findings; they
   are not interchangeable as "interventions."

### Validator Status
PASS — 1152 checks, 0 errors (re-run 2026-10-10; no workbook schema changes made — the one
traceability gap found, item 1 above, has no corresponding field in the current workbook schema
and was left as a flagged future extension rather than a wholesale restructure).

### What Remains Unresolved (in addition to ML-01/02 already logged above)
- RUN-1–RUN-5 reproducibility depends on two uncommitted scratchpad scripts (item 1).
- The $130-vs-$35 CPS carbon-price discrepancy between `webapp/app/scenarios.py` and
  `configs/optimization/mode_b_policy.yaml` is documented, not resolved.
- research.md's own combined INT-04 design (SEC + CCTS-level price) has still never been run.
- Combined/interaction runs across interventions remain untested (ML-07, unchanged).

### File Locations
- `D:\niti\India_Steel_Research_Brief_v4.docx` — new master reference, supersedes v3 (v1–v3 retained)
- `D:\niti\steel-transition-model\research\steel_sector_research.md` — unchanged, still the primary
  evidentiary source (§13–17 already contained most of the reconciliation; this pass verified it
  independently against code/config/scripts and corrected the 5 items above that predate §13–17
  or were introduced later in v3)
- Scratchpad (uncommitted): `run_interventions.py`, `run_scrap_validation.py` — see Action Item 1
   Documented as a calibration difference (SIGHT supply cap binding). Testable via h2_supply_cap override.

---

## Four-Sector Research Phase (2026-10-26)

Following the steel precedent, the same literature-first methodology (external sources → demand
assessment → cross-source comparison → gap screening → model feasibility → no model runs yet) was
applied to the four non-steel sectors, selected and ordered by emission intensity and industrial GDP
contribution: **Cement → Aluminium → Fertiliser → Textile**. Each sector got a full research pass and
a delivered docx brief. **No model code was modified and no model runs were performed in this phase
for any of the four sectors** — every brief's Section 8 presents proposed research cases with
expected direction, not results.

### Deliverables
| Sector | Research note | Brief (delivered) | Sources read in full | Proposed cases |
|---|---|---|---|---|
| Cement | `sector-backends/research/cement_sector_research.md` | `Cement_Sector_Research_Brief.docx` | 2 (IEA/WBCSD 2018, NITI 2026) | 5 |
| Aluminium | `sector-backends/research/aluminium_sector_research.md` | `Aluminium_Sector_Research_Brief.docx` | 3 (CEEW 2024, IAI 2021 bundle, NITI 2026) | 4 + 1 screened out |
| Fertiliser | `sector-backends/research/fertiliser_sector_research.md` | `Fertiliser_Sector_Research_Brief.docx` | 2 (IEA 2021, CEEW 2024) | 5 |
| Textile | `sector-backends/research/textile_sector_research.md` | `Textile_Sector_Research_Brief.docx` | 1 genuinely India-specific (GEI/Aii 2025) + 1 found to be Pakistan-specific, used as background only | 5 |

### Cross-cutting findings
- **Stale `PROJECT_STATE.md` backend versions, confirmed four more times**: this document (§3/§5/§6,
  elsewhere) still names `cement_backend_v2.py`, `aluminium_backend_v2.py`, `fertiliser_backend_v2.py`,
  and `textile_backend_v2.py` as live. All four are stale — `combined_backend.py` actually imports the
  `_v3` version of each. The `_v2` files still exist on disk but are not served. **Not corrected in
  this phase** (flagged for a future documentation-only session) — same pattern first found during the
  cement research pass.
  **Corrected 2026-12-09**: all "current state" references above (§3, §5, §6, §11) now say `_v3`; this
  historical note is left as-is since it documents the finding itself, not current state.
- All four `*-transition-model/` legacy directories (cement, aluminium, fertiliser, textile) were
  independently confirmed unused: no live config files, not imported by `combined_backend.py`.
  `sector-backends/*_backend_v3.py` + `sector-backends/configs/*_config.yaml` is the live model for
  every sector, steel included.
- **Demand-trajectory conflicts vary sharply by sector**: cement has three non-reconcilable
  NITI-attributed figures circulating (a pre-existing repo finding, extended); aluminium's two main
  demand sources are within 3% of each other (no conflict); fertiliser and textile both show close
  agreement with existing model trajectories. Not a uniform problem — reported per sector, not assumed.
  Aluminium's research also surfaced a critical distinction worth repeating: "total demand" and
  "primary-only production" are different quantities once secondary/recycled share is significant, and
  conflating them would misstate the primary/secondary split.
- **CCTS/carbon-price evidence strength varies sharply and is reported honestly per sector**: steel has
  an explicit price range; cement has an explicit intensity-reduction target (no price); aluminium's
  roadmap mentions CCTS twice with zero numbers — its equivalent candidate was explicitly **screened
  out** rather than forced; fertiliser's and textile's sources give no domestic carbon-price evidence
  at all — fertiliser's candidate and textile's candidate are both flagged as the weakest-evidenced in
  their respective briefs, with textile's additionally reframed as an export/CBAM exposure case, not a
  domestic-policy case.
- **Textile's source set had a real problem, not just a gap**: one of its two assigned PDFs is a
  Pakistan-specific World Bank note, independently reconfirmed during this phase (a prior repo audit
  had already flagged it). It is used only as generic technology background throughout the brief,
  never as an India-calibrated number — leaving textile the thinnest evidence base of the four sectors.
- **Each sector surfaced at least one feature already well-represented in its model** before any gap
  was proposed (cement: CCUS, SCM supply, LC3 route; aluminium: primary/secondary split, three-part
  CO2 accounting, captive-vs-grid distinction; fertiliser: blue ammonia/CCS route, biomass route;
  textile: gas de-prioritisation, absence of a hydrogen route is itself consistent with the literature)
  — the methodology's "check before assuming a gap" discipline held across all four sectors.
- **Largest single lever found with no model representation at all**: aluminium's captive nuclear
  power case (India's own roadmap ranks it second priority) — and the source itself gives no cost
  figure, so the case is documented but cannot be run responsibly without sourcing a cost externally,
  which was out of scope for this phase.

### What remains open (same shape across all four sectors)
1. **Workbook population not performed** — each research note has a detailed population plan (source
   register, scenario register, data extraction, assumption comparison, gap register, research matrix)
   left for a future session, per task scope.
2. **No model runs for any of the ~19 proposed cases across the four sectors** — every brief's Section
   8 is explicitly a proposal, not a result.
3. **`PROJECT_STATE.md` backend-version staleness** (see above) not corrected in this phase.
4. **Aluminium's nuclear-power case blocked on missing cost evidence** — needs an external source
   (e.g. a Department of Atomic Energy or NPCIL cost disclosure) before it can be quantified.
5. A handful of minor config/code consistency issues were noted per sector (e.g. textile's
   `default_trajectory` config field that isn't actually read anywhere in code; fertiliser's YAML/
   Python stoichiometric-constant mismatch) — flagged in each research note, not fixed, since they are
   code-consistency issues rather than literature-comparison findings.

### File Locations
- `D:\niti\Cement_Sector_Research_Brief.docx`, `Aluminium_Sector_Research_Brief.docx`,
  `Fertiliser_Sector_Research_Brief.docx`, `Textile_Sector_Research_Brief.docx` — delivered this phase
- `D:\niti\sector-backends\research\{cement,aluminium,fertiliser,textile}_sector_research.md` — the
  underlying research notes, same structure as `steel_sector_research.md`

---

## Document Consolidation Pass (2026-10-10)

**What changed:** `India_Steel_Research_Brief_v3.docx` (literature-led narrative structure, built from
scratch against the supervisor-approved methodology) and `India_Steel_Research_Brief_v4.docx` (a
code-level reconciliation pass that verified several v3 claims against the actual model config and run
scripts) were merged into `India_Steel_Research_Brief_v5.docx`. v5 is now the primary deliverable for
this study. v3 and v4 are retained unmodified as supporting internal records — v3 as the narrative
baseline, v4 as the fact-check trail. Generator script: `gen_report_v5.py` (scratchpad), derived from
`gen_report5.py` (the v3 generator) with targeted corrections, not a rebuild.

**Corrections carried from v4 into v5, applied in plain language (no code paths/YAML keys in the main
narrative):**
1. CPS carbon-price trajectory corrected from the stale USD 2→130/tCO2 figure (a different, Lab-facing
   display value) to the trajectory actually used in the audited runs: USD 2 (2024) → USD 8 (2030) →
   USD 35 (2070).
2. INT-01's executed carbon-price trajectory restated accurately: USD 2 (2024), 10 (2026), 13 (2028),
   15 (2030), 25 (2035), 45 (2040), 80 (2050), 110 (2060), 130 (2070) — explicitly labelled a
   CCTS-*informed* sensitivity, never a faithful CCTS simulation (CCTS is intensity-based; the model's
   carbon price is a flat absolute $/tCO2 adder).
3. INT-04 restated as Coal-DRI SEC improvement *alone* (6% by 2030, 18% by 2050, 28% by 2070), with no
   carbon price applied — reclassified from "additional intervention" to "sensitivity case," since the
   literature's own proposed design combines efficiency with a CCTS-level price, which was never run.
4. INT-03 relabelled from "CCUS on BF-BOF" to "Comprehensive CCUS Deployment" — the actual run enabled
   capture across four routes simultaneously (BF-BOF 56%, NG-DRI-EAF/Coal-DRI-EAF/Coal-DRI-IF 85% each),
   not BF-BOF alone. Added an explicit simultaneous-deployment caveat (real rollout would be staged).
5. Candidate classification corrected: INT-01, INT-03, INT-05 = additional-intervention candidates;
   INT-02, INT-04 = sensitivity cases — replacing v3's blanket "all five survive screening."
6. 2030 demand figure (255 Mt) clarified as Vol.4's own narrative target consistent with interpolation
   between the model's two coded waypoints (624 Mt/2050, 821 Mt/2070), not a third coded anchor.
7. New limitation ML-08 added: RUN-0 matches an archived config and is reproducible from the committed
   repo; RUN-1 through RUN-5 do not have matching archived configs and depend on two uncommitted
   scratchpad scripts. Stated plainly as an open reproducibility gap, not glossed over.
8. Removed banned/overclaiming language throughout ("CONFIRMED INTERVENTION," "most powerful lever,"
   "documented for India for the first time," "CCUS on BF-BOF alone") — verified zero hits in the
   rendered v5 docx before delivery.

**What was deliberately NOT done in this pass** (per explicit scope limits): no new literature search,
no new interventions proposed, no production model code touched, no new model runs executed, no
numerical results changed. Only descriptions, labels, and classifications of existing results were
corrected.

**Remaining open items for the research lead:**
- Archive the actual run configurations for INT-01 through INT-05 into the standard `results/` pipeline
  (currently only reproducible via the two uncommitted scratchpad scripts named above).
- Decide whether/when to run the literature's own proposed INT-04 package (SEC improvement + CCTS-level
  price together) — the untested case that would most directly test whether INT-04's adverse result is
  an artifact of testing efficiency alone.
- Decide whether/when to run combined-intervention cases (CCUS + carbon price; scrap + carbon price) —
  flagged as the highest-priority next step for research novelty (ML-05/ML-07).

---

## Solver Toolchain Installed, Real Runs Executed (2026-10-26, continued)

**Pyomo and the HiGHS solver bindings (`highspy`) were installed this session** (`pip install pyomo
highspy`) and verified end-to-end against a trivial Pyomo model. This resolves the blocker noted
throughout the earlier steel reconciliation work ("solver packages aren't installed in this
environment") — the toolchain is now functional for both the steel Pyomo/HiGHS model and the four
scipy-based `_v3` sector backends (which were already runnable; scipy with `milp` support was already
present).

**Using this, the four non-steel sector briefs were upgraded from "proposed cases" to partial real
results.** For each sector, the CPS/NZS baseline and whichever proposed case(s) used only an existing
override key (no code change) were actually executed via direct import of each `_v3` backend module
and a call to `_solve(scenario, overrides)`. Full output: `sector-backends/research/four_sector_run_results.json`.

| Sector | Case run | Result |
|---|---|---|
| Cement | Baseline (CPS/NZS) | CPS 2070: 614.7 Mt CO2, 0.324 t/t. NZS 2070: 557.7 Mt, 0.294 t/t |
| Cement | INT-05 (NITI 2026 roadmap demand, 2,100 Mt by 2070) | **INFEASIBLE** — unmet by 47 Mt. The model's route capacity-growth limits cannot keep pace with the roadmap's own demand figure. Genuine finding, not a bug. |
| Cement | INT-04 price-proxy (weak CCTS-level price) | 615.3 Mt (vs 614.7 baseline) — essentially no effect; confirms CEEW's own finding that a weak price doesn't shift cement's route mix |
| Aluminium | Baseline (CPS/NZS) | CPS 2070: 59.1 Mt, 1.56 t/t. NZS 2070: 43.8 Mt, 1.15 t/t |
| Aluminium | INT-04 (scrap cap scaled ×1.95 toward NITI's secondary-production trajectory) | 2070 intensity 1.06 t/t — a real 32% reduction vs baseline. Largest payoff of any override-only case run. Caveat: flat multiplier, not NITI's actual year-by-year ramp shape. |
| Fertiliser | Baseline (CPS/NZS) | CPS 2070 intensity: 0.114 t/t NH3. NZS 2070: 0.075 t/t |
| Fertiliser | INT-05 (zero carbon price, testing "no CCTS coverage") | 2070 intensity 0.504 t/t — **4.4x worse**. The model's own unevidenced carbon price is doing most of the work keeping the baseline clean; worth flagging precisely because that price has no cited source (ML-03 in the fertiliser brief). |
| Textile | Baseline (CPS/NZS) | CPS 2070: 7.5 Mt, 0.122 t/t. NZS 2070: 1.1 Mt, 0.018 t/t |
| Textile | INT-03 (CBAM-linked carbon price, GEI's figure through 2040) | **No measurable effect at any year checked** — identical to baseline. Weakest-evidenced case in the project, and the run confirms it has no detectable effect, not just thin evidence. |

**All four sector briefs were regenerated as v2** (`{Sector}_Sector_Research_Brief_v2.docx`), with a
new Section 8 ("Results and Proposed Research Cases") giving the real numbers above, and the
remaining cases — the ones that still need a genuine model extension (new route, new override key, or
new constraint type) — moved to a renumbered Section 9 ("Still-Proposed Research Cases"). v1 of each
brief is retained, not deleted. No production model code was modified in any of the four `_v3`
backends; all cases were run via existing override keys only.

**What's still genuinely blocked, unchanged by this pass:**
- Steel's INT-01–INT-05 reproducibility gap (ML-07 in the steel reconciliation) is unaffected — those
  runs still depend on the two uncommitted scratchpad scripts, now that the solver toolchain exists
  those scripts could in principle be re-run to verify reproducibility, but that was not done in this
  pass (out of scope for the four-sector work).
- The remaining proposed cases across all four sectors (cement INT-01/02/03, aluminium INT-01/02/03,
  fertiliser INT-01/02/03/04, textile INT-01/02/04/05) still need an actual code change — a new route,
  a new override key, or a new constraint type — before they can be run. None of that code was written
  in this pass.
- Workbook population (source register, scenario register, etc.) for all four sectors remains pending,
  unchanged from the earlier note.
- v5 is the file to share with the supervisor; v3/v4 are internal records only, not for external circulation.
