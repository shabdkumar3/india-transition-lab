# Cement Sector Research: Reference Scenarios, Gaps, and Intervention Candidates
**India Transition Lab — Research Phase**
*Author: Niti Lab | Date: 2026-10-26 | Status: COMPLETE (ready for workbook population; model NOT run)*

**Directory placement note:** This file lives at `sector-backends/research/cement_sector_research.md`,
not under `cement-transition-model/research/`. `PROJECT_STATE.md` §2 explicitly marks
`cement-transition-model/` as "Legacy (superseded by sector-backends)", and this was confirmed during
repository inspection (§2 below): `cement-transition-model/configs/` is empty, and
`D:\niti\combined_backend.py` imports `cement_backend_v3` (not anything under `cement-transition-model/`).
The live cement model is `sector-backends/cement_backend_v3.py` + `sector-backends/configs/cement_config.yaml`,
so the research note follows that model, mirroring the steel precedent of keeping research next to the
active model.

---

## 1. Executive Summary

This document captures the full research phase for extending the India Transition Lab's cement sector
model, following the exact methodology used for steel (`steel-transition-model/research/steel_sector_research.md`):
external sources → reference scenarios → source assumptions AND reported results (kept separate) →
common data format → cross-source comparison → gap identification → intervention candidates → model
feasibility check. **No model runs were performed in this phase.**

**Key findings in brief:**

| Finding | Significance |
|---|---|
| Cement is one of the hardest-to-abate sectors: ~55-60% of emissions are process CO₂ from limestone calcination (fixed by stoichiometry), not fuel combustion — CCUS is structurally central to deep decarbonisation, not optional | Confirmed by both sources; model already represents CCUS as a route, but its ramp is not pinned to India's actual pilot-scale targets |
| NITI's CCTS treatment of cement is **intensity-based** (186 entities, 3.62% target reduction, baseline FY2023-24), not an absolute carbon price — the model's `carbon_price` (CPS $3→$42/tCO₂, NZS $12→$260/tCO₂ by 2070) structurally misrepresents the mechanism, exactly as found for steel | CCTS-faithful signal is a directly transferable intervention pattern from steel |
| NITI's alternative-fuel treatment is RDF-specific and MSW-supply-constrained (20% thermal substitution rate (TSR) by 2030, ramping to 100% by 2070, with a quantified MSW availability curve); the model's `AltFuel-Blended` route uses one fixed `alt_fuel_fraction=0.30` with no time trajectory and no link to MSW supply | Genuine, quantified, India-calibrated gap in the model's representation of the AF ramp |
| Neither source's trajectory maps onto a within-route energy-efficiency improvement path the way the model would need; the model has no `sec_improvement`-equivalent key for cement (steel has one) — SEC is a static per-route constant, so EE gains are only captured via route-switching, not via retrofits of existing kilns | Genuine model gap — EE/SEC is quantified by both sources (IEA 2DS: -10% global clinker SEC by 2050; NITI: 7 EE levers worth 5-10% of total reduction) but structurally absent from the cement backend |
| Three different "NITI" demand/production figures for cement circulate in the repository: Vol.4 Table E1 (1,592/1,985 Mt at 2050/2070), `cement_config.yaml`'s own "niti" trajectory (1,550/1,900 Mt), and this roadmap (1,920/2,100 Mt) — a pre-existing repository audit (GAP-REAL-001) had already flagged the first two as irreconcilable; this research adds a third, independently-sourced figure | Calibration-accuracy issue, not a decarbonisation-lever gap; documented for the record, not built into an intervention |
| India's clinker-to-cement ratio is reported at 65-69.5% currently (NITI 2026: 67.5%; CMA: 69.5%; CIDC: 65%) vs. the model's existing-capacity-weighted implied ratio of ~72.7% in 2024 | Calibration note, not a literature gap — flagged for a future config review, not escalated to an intervention |

**Recommended candidates (5):** (1) RDF/MSW-constrained alternative-fuel TSR ramp, (2) within-route SEC/EE improvement trajectory, (3) CCUS pilot-to-scale realistic ramp, (4) CCTS-faithful intensity signal replacing the absolute carbon price, (5) NITI 2026 roadmap production trajectory as a 5th demand-model option (sensitivity, not a lever).

---

## 2. Repository Inspection Summary

### 2.1 Which cement model is actually live?

- `PROJECT_STATE.md` (dated 2026-09-01) still describes `cement_backend_v2.py` as the port-8001 backend.
  This is **stale**. `D:\niti\combined_backend.py` line 48 imports `cement_backend_v3` — confirmed by
  direct grep. `cement_backend_v2.py` still exists on disk but is not what `combined_backend.py` (the
  service actually started by `start_all.ps1`) serves.
- `D:\niti\cement-transition-model\` (`src/cement_model/...`, `webapp/app/...`) is legacy. Its
  `configs/` directory is empty. It is not imported by `combined_backend.py`. Per `PROJECT_STATE.md` §2
  it is explicitly labelled "Legacy (superseded by sector-backends)". No information was found there
  that is absent from `sector-backends/cement_backend_v3.py` + `cement_config.yaml`.
- This research note therefore treats **`sector-backends/cement_backend_v3.py` + `sector-backends/configs/cement_config.yaml`** as the
  current model and ignores `cement_backend_v2.py` and `cement-transition-model/`.

### 2.2 What the live model represents

`cement_backend_v3.py` is a config-driven **annual LP (scipy HiGHS `milp`, continuous relaxation)**,
2024-2070, not a MILP with integer route-build decisions (unlike steel's Pyomo MILP). It is materially
simpler in scope than steel's model but covers more physical detail than a typical v2-style backend:
explicit process-CO₂/combustion-CO₂ separation, a clinker-to-cement ratio (CCR) per route, and an
SCM (fly ash + slag) supply cap.

**Routes modelled (5):**

| Route | 2024 existing (Mt) | Clinker factor | Thermal SEC (GJ/t clinker) | CCUS capture | Notes |
|---|---|---|---|---|---|
| Coal-OPC | 130.0 | 0.92 | 4.2 | — | `fossil_decline: true`, `max_ramp_mt_yr: 0` (no new OPC), cutoff 2030 (CPS) / 2027 (NZS) |
| Coal-Blended | 197.2 | 0.65 | 3.1 | — | Base/default route, `max_ramp_mt_yr: 30` |
| Coal-LC3 | 20.0 | 0.50 | 3.2 | — | Start 2025, `wacc_premium: 0.05` |
| AltFuel-Blended | 50.0 | 0.62 | 3.2 | — | `alt_fuel_fraction: 0.30` (**fixed**, not time-varying), SCM-consuming |
| CCUS-Blended | 0.0 | 0.65 | 3.3 | 0.90 | Start 2030, `lead_years: 4`, capex $220/t, `wacc_premium: 0.05` |

**ALLOWED overrides (Lab payload keys actually read by `build_milp`):** `carbon_price`, `coal_price_adj`,
`elec_price_adj`, `demand_anchors`, `demand_model`, `capex_by_route`, `green_premium`, `wacc`,
`grid_ei_2070`, `pli_active`, `ccus_active`, `lc3_active`, `alt_fuel_active`, `alt_fuel_cap`,
`scm_cap_mult`. **There is no `sec_improvement`-equivalent key** (steel has one); SEC is a hardcoded
per-route constant in `cement_config.yaml`, invariant across years and scenarios.

**CPS/NZS are both internal scenario configurations, not external references** — exactly as the steel
precedent requires, they are introduced here only as the model's own baseline, not as a source:
- CPS carbon price: $3/tCO₂ (2024) → $42/tCO₂ (2070); NZS: $12 → $260/tCO₂.
- CPS/NZS **demand is identical** (`demand: CPS: {...} NZS: {...}` uses the same anchors in both) —
  2024: 395 Mt → 2030: 550 → 2040: 950 → 2050: 1,550 → 2070: 1,900 Mt — sourced in the config as "NITI
  Aayog Sectoral Insights: Industry Vol.4 (Feb 2026), Fig 3.8 (p.70)". This is a *different* NITI
  document from the two source PDFs reviewed in this phase (see §6.1 below for the three-way conflict
  this creates).
- SCM supply cap already models fly ash + slag decline (CPS: 135→75 Mt fly ash 2024→2070; NZS: 135→8 Mt)
  as coal power and BF-BOF steel phase down — this is a genuinely sophisticated feature already present
  and not something either external source improves on quantitatively for India.
- `vol4_reference.co2_intensity_tco2_per_t`: CPS 2050: 0.52, 2070: 0.40; NZS 2050: 0.35, 2070: 0.08
  tCO₂/t — used as a target/benchmark, not wired into the LP's constraints.

### 2.3 Calibration observations (not literature gaps — flagged for the record)

- **Clinker-to-cement ratio:** the existing-capacity-weighted average implied by the 2024 route mix
  is (130×0.92 + 197.2×0.65 + 20×0.50 + 50×0.62) / 397.2 = **0.727 (72.7%)**. The NITI 2026 roadmap
  states India's current ratio is **67.5%** (with CMA citing 69.5% and CIDC citing 65% as other current
  estimates — see §6.3). The model's implied current ratio sits ~3-8 points above every cited external
  figure. This is a config calibration question, not a methodology gap, and is not escalated to an
  intervention candidate.
- **Demand/production trajectory:** a pre-existing repository audit (`reference_data_workflow/gap_register.xlsx`,
  row `GAP-REAL-001`, created 2026-09-27 by a prior "phase1-agent" session) already flagged that
  NITI Vol.4 Table E1 (1,592 Mt @2050 / 1,985 Mt @2070, identical under CPS and NZS) does not match
  `cement_config.yaml`'s own "niti" trajectory (1,550/1,900 Mt) or `PROJECT_STATE.md`'s informal note
  (~800/~700 Mt CPS/NZS @2070, unsourced). This research phase adds a **third**, independently sourced
  figure: the NITI 2026 Cement Roadmap (REF-009, read in full this session) states production of
  **427 Mt (2024) → 660 Mt (2030) → ~1,720-1,750 Mt (2047) → 1,920 Mt (2050) → 2,100 Mt (2070)**,
  sourced to the Cement Manufacturers' Association (CMA), with the roadmap's own text explicitly
  cautioning that "CMA's modelling approach differs from NITI Aayog's macro-economic scenarios; the
  two sets of numbers are therefore not directly comparable." None of the three NITI-attributed demand
  series match. This is noted here for completeness and feeds candidate INT-05 (§8.5) as a sensitivity
  case, not as a correction to the baseline (no value is adopted without human review, per the existing
  GAP-REAL-001 disposition).

---

## 3. Sources Reviewed

### 3.1 Primary Sources (Downloaded + Fully Read, this session)

| Ref_ID (existing register) | Title | Year | Pages Read | Provenance |
|---|---|---|---|---|
| REF-008 | Technology Roadmap: Low-Carbon Transition in the Cement Industry (IEA & WBCSD/CSI) | 2018 | 1-53 full text + annex skim (66 pp total) | EXTERNAL |
| REF-009 | Roadmap for Cement Sector Decarbonisation (NITI Aayog + WRI India) | Jan 2026 | 1-105 full text (116 pp total, excl. annexures 4-5/references skim) | EXTERNAL, India-specific, National |

Both were already pre-registered in `reference_data_workflow/source_register.xlsx` with
`Content_Review_Status = "Not reviewed"` / `"Needs review"` by a prior session (2026-09-27 audit);
this phase performs the actual full read and extraction. No other cement-sector source needed to be
added — `scenario_register.xlsx` already carries placeholder rows `SC-CEMC-001` (IEA RTS), `SC-CEMC-002`
(IEA B2DS) and `SC-CEMR-001` (NITI BAU) in "Not started"/"Needs review" state; this research supplies the
content to complete them (see §11).

### 3.2 Secondary sources cited *within* the two primary PDFs (not independently fetched, per task scope)

| Source cited | Appears in | What it's cited for |
|---|---|---|
| GCCA 2021 "Concrete Future" (2050 roadmap) | NITI 2026, §5.3.1 | Global CCUS share of net-zero abatement (36% by 2050) |
| McKinsey Sustainability, "Decarbonising India" (Oct 2022) | NITI 2026, §5.3.1-5.3.2 | India CCUS demand split (95% CCS / 5% CCU); usage-type projections |
| CEEW (2023), "Evaluating Net-Zero for the Indian Cement Industry" (MACC) | NITI 2026, §3.2 | Marginal abatement cost curve basis |
| ECRA and CSI (2017) | IEA/WBCSD 2018, throughout §4 | Technical SEC/energy-penalty figures used by IEA's own modelling |
| Mission Possible / Energy Transitions Commission (2018) | NITI 2026, §2.4.3 | Global cement fuel mix (coal 66% globally, >86% China, <25% EU) |
| JMK Research (2024), "Green Power Procurement — Cement Sector in India" | NITI 2026, §2.3 | India-specific SEC (731 kcal/kg clinker thermal; 73 kWh/t cement electrical) |

---

## 4. Reference Scenarios Defined

### 4.1 Existing Model Scenarios (Internal — not a source)

| Scenario_ID | Name | Carbon signal | Demand (2024→2070) | CCUS | Notes |
|---|---|---|---|---|---|
| SCEN_CPS | Current Policy Scenario | $3→$42/tCO₂ | 395→1,900 Mt | `ccus_active` on by default, but route economics make it marginal pre-2040 at this carbon price | Coal-OPC cutoff 2030 |
| SCEN_NZS | Net Zero Scenario | $12→$260/tCO₂ | 395→1,900 Mt (same as CPS) | Same route, stronger carbon price pulls it in earlier | Coal-OPC cutoff 2027 |

### 4.2 External Reference Scenarios

| Scenario_ID | Source | Name | Scope | Carbon/policy instrument |
|---|---|---|---|---|
| SC-CEMC-001 | REF-008 | Reference Technology Scenario (RTS) | Global, with regional India disaggregation | Implicit NDC-level policy continuation; cement production 4,171→4,682 Mt/yr globally 2014-2050 |
| SC-CEMC-002 | REF-008 | 2DS (roadmap vision) | Global, India-disaggregated | Cost-optimal, consistent with ≥50% chance of 2°C by 2100; no single explicit carbon-price figure given for cement (least-cost technology deployment, not a carbon-tax pass-through) |
| SC-CEMC-003 | REF-008 (Box 4) | Beyond 2°C Scenario (B2DS) | Global | More ambitious than 2DS; cement sector needs 3.2 GtCO₂ further cumulative reduction vs 2DS by 2050; "not definitive of a well-below-2°C pathway" |
| SC-CEMR-001 | REF-009 | Business-As-Usual (BAU) | India, national | No carbon price modelled; demand-growth-driven emissions only (246→1,323 MtCO₂e, 2023→2070) |
| SC-CEMR-002 | REF-009 | "2070 decarbonisation scenario" (unnamed in source — referred to as the roadmap's own "net emissions" pathway) | India, national | No explicit carbon price; driven by 4 levers (AF, electricity decarbonisation, clinker substitution, CCUS) with no carbon-price assumption stated — levers are techno-economically and MACC-screened, not carbon-price-induced |
| SC-CEMR-003 | REF-009, §2.5 | CCTS compliance mechanism (cement) | India, 186 obligated entities | Intensity-reduction target (3.62% / 264 MtCO₂e potential), **not** an absolute carbon price; baseline FY2023-24; compliance periods FY2025-26 + FY2026-27 (40:60 split, ~3%/yr avg) |

---

## 5. Common Parameter Framework

| Parameter | Model key | Unit | CPS 2070 | NZS 2070 | IEA RTS 2050 (global) | IEA 2DS 2050 (global) | NITI BAU 2070 | NITI decarbonised 2070 |
|---|---|---|---|---|---|---|---|---|
| Production/demand | `demand` / `demand_anchors` | Mt/yr | 1,900 | 1,900 | 4,682 | 4,682 (same production, different tech mix) | 2,100 | 2,100 (same production) |
| Clinker-to-cement ratio | per-route `clinker_factor` (no scenario-level aggregate) | fraction | n/a (route-level only) | n/a | 0.66 | 0.60 | n/a (route-agnostic) | 0.62 (2050) |
| Thermal SEC of clinker | per-route `thermal_sec_gj_per_t_clinker` (static) | GJ/t clinker | 3.1-4.2 (route-dependent, time-invariant) | same | 3.2 | 3.1 | 3.06 (2024, =731 kcal/kg) | not given as a single number beyond "5-10% of reduction via 7 EE levers" |
| Alternative-fuel thermal substitution rate | `alt_fuel_fraction` (fixed, AltFuel-Blended route only) | % of thermal energy | 30% (fixed, 2024-2070) | 30% (fixed) | 17.5% (2030) | 30.0% (2050) | ~3-4% (2024/25) | 20% (2030) → 100% (2070, Table 3.1) |
| Direct CO₂ intensity | `co2_intensity_tco2_per_t` (model output) | tCO₂/t cement | model output | model output | 0.33 (2050) | 0.24 (2050) | 0.63 (2020/2023 baseline) | 0.09-0.13 (2070) |
| CCUS capture rate | `ccus_capture_rate` (CCUS-Blended route) | % of process+combustion CO₂ | 90% | 90% | n/a (deploys gradually) | 25-29% of total generated CO₂ captured by 2050 globally | not modelled (BAU = 0) | up to 90% of **process** emissions captured (2070 target) |
| Carbon price / carbon signal | `carbon_price_usd_per_tco2` | USD/tCO₂ | $3→$42 | $12→$260 | not a single figure (RTS = policy continuation) | not a single figure (least-cost optimisation) | not modelled (BAU) | not modelled as $/tCO₂ — CCTS is an intensity target (3.62% / 264 MtCO₂e), see SC-CEMR-003 |

Where a cell says "not specified in this source" elsewhere in this document, no value has been
estimated or interpolated to fill it.

---

## 6. Cross-Reference Comparison Table

### 6.1 Demand/Production Trajectory

| Year | Model CPS/NZS | IEA 2DS (global, low-variability) | NITI Vol.4 Table E1 (pre-existing GAP-REAL-001) | NITI 2026 Cement Roadmap (this session) |
|---|---|---|---|---|
| 2014/2020 | — | 4,171 Mt (2014) | — | 334 Mt (2020, India) |
| 2023/2024 | 395 Mt | — | — | 427 Mt (2024, "FY2024") |
| 2030 | 550 Mt | 4,250 Mt | — | 660 Mt |
| 2047/2050 | 950 (2040) / 1,550 (2050) | 4,429 (2040) / 4,682 (2050) | 1,592 Mt (2050) | 1,720-1,750 Mt (2047, text gives both figures) / 1,920 Mt (2050) |
| 2070 | 1,900 Mt | n/a (roadmap horizon ends 2050) | 1,985 Mt | 2,100 Mt |

**Finding:** Global IEA figures are not India-specific enough to cross-check the model's India demand
anchors directly (IEA gives global totals plus qualitative regional commentary — "India triples its
current production level by 2050" — consistent in direction with all three NITI-attributed series, but
not usable to arbitrate between them). The three India-specific "NITI" figures disagree with each other
by 10-30 Mt in the near term growing to ~200 Mt by 2070 (1,900 vs 1,985 vs 2,100). Per the existing
GAP-REAL-001 disposition, no single value is adopted here; this is carried forward as an open item
(§8.5 proposes testing the NITI 2026 Roadmap trajectory as an explicit demand-model sensitivity rather
than silently replacing the current default).

### 6.2 Specific Energy Consumption (SEC) and Energy Efficiency

| Year | Model (per-route, static) | IEA RTS global 2050 | IEA 2DS global 2050 | NITI 2026 (India) |
|---|---|---|---|---|
| 2024/2025 | Coal-OPC 4.2 / Coal-Blended 3.1 / Coal-LC3 3.2 / AltFuel-Blended 3.2 / CCUS-Blended 3.3 GJ/t clinker (fixed for the whole horizon) | 3.5 GJ/t clinker (2014 baseline) | 3.5 GJ/t clinker (2014 baseline) | 731 kcal/kg clinker = 3.06 GJ/t clinker (2024); global average cited as 827 kcal/kg = 3.46 GJ/t clinker, i.e. India already ~13% better than the cited global average |
| 2030 | unchanged (no time-trajectory) | 3.4 | 3.3 | 2.89 GJ/t **cement** (CMA projection — note: per-tonne-of-cement, not per-tonne-of-clinker, so not directly comparable to the GJ/t-clinker figures above) |
| 2050 | unchanged | 3.2 | 3.1 | not given as a single figure; EE levers (7 initiatives) contribute "5-10%" of the total emissions-reduction effort |

**Gap:** Both external sources quantify a *continuous, within-technology* SEC-improvement trajectory
(IEA: -10% global average 2014→2050 in the 2DS, reaching close to BAT levels of 2.9-3.0 GJ/t clinker;
NITI: emission-intensity decline from 0.63→0.33-0.37 tCO₂/t by 2050 with 5-10 percentage points of that
attributable specifically to 7 named EE levers — refractory upgrades, kiln/pre-heater efficiency,
automation, burner retrofits, clinker-cooler efficiency, CPP heat-rate reduction — each with its own
marginal cost in INR'000/tCO₂, see §6.6). The model's SEC values are **static per route** for the full
2024-2070 horizon; the only way SEC improves in the model is by production shifting to a
lower-SEC route (e.g. Coal-Blended at 3.1 vs Coal-OPC at 4.2), which conflates the energy-efficiency
lever with the clinker-substitution lever. This is a genuine, India-calibrated, quantified gap — see
INT-02 (§8.2).

### 6.3 Clinker-to-Cement Ratio

| Year | Model (route-level CCR, no scenario aggregate) | IEA 2DS global | NITI 2026 (India) | Other India figures cited in NITI 2026 |
|---|---|---|---|---|
| 2014/2024 | 2024 existing-capacity-weighted implied ≈ 0.727 (computed, §2.3) | 0.65 (2014 global) | 0.675 (67.5%, "approximately") | CMA: 0.695 (2021); CIDC: 0.65 (2023) |
| 2030 | route-level only (Coal-LC3 at 0.50 grows via `max_ramp_mt_yr: 40`) | 0.64 | 0.66 | — |
| 2050 | route-level only | 0.60 | 0.64 | — |
| 2070 | route-level only | n/a (horizon ends 2050) | 0.62 | — |

**Gap/calibration note:** IEA's 2DS reduces the global ratio by 7-8% (0.65→0.60) by 2050. NITI's roadmap
is more conservative for India specifically — only 67.5%→62% by 2070 (a ~5.5-point absolute reduction
over 46 years, i.e. slower than IEA's global 2DS pace), explicitly because India's ratio is *already*
below the cited global average of 77% (a figure that itself differs from IEA 2018's stated global 2014
average of 65% — IEA's 65% appears to be a production-weighted true global average including China's low
ratio, whereas NITI's cited "77% global average" appears sourced from GCCA 2022 and may use a different
boundary/weighting; this is flagged as a source-to-source inconsistency, not resolved here). As noted in
§2.3, the model's own implied current ratio (72.7%) does not match any of these cited figures and sits
above all of them — a calibration question for a future config review, not an intervention candidate.

### 6.4 Alternative Fuels / RDF Thermal Substitution

| Year | Model `alt_fuel_fraction` (fixed) | IEA 2DS global thermal-energy share | NITI 2026 (India) TSR target |
|---|---|---|---|
| 2024/2025 | 0.30 (same value applies for the full horizon) | 5.6% (2014 baseline, global) | 3-4% (2025, "far below developed-country double-digit rates") |
| 2030 | 0.30 (unchanged) | 17.5% | 20% (specifically via RDF; MoHUA rule amendment target) |
| 2050 | 0.30 (unchanged) | 30.0% | 50% (Table 3.1, "green and alternate fuels") |
| 2070 | 0.30 (unchanged) | n/a (horizon ends 2050) | 100% (Table 3.1: "100% of thermal energy demand met by alternate fuels... 30% green fuels and 70% alternate sources") |

**Gap:** This is the strongest, most concretely quantified gap found in this phase. NITI 2026 gives a
fully specified, India-calibrated ramp for RDF specifically (not alternative fuels in general): current
TSR ~3-4% → 20% by 2030 (MoHUA rule amendment, cement plants within 400 km of an RDF plant) → 50% by
2050 → 100% by 2070, each year-point backed by its own cost/availability analysis (MSW availability
curve, Figure 5.2: 38 Mt available in 2024 rising to 54 Mt by 2030 against 7-31 Mt required; investment
estimate INR 15,000 crore; ~65,000 jobs; a worked per-tonne cost/emissions calculation for a 20% TSR
case at OPC: cost +0.74%, emissions -5% per tonne). **The model represents none of this ramp**:
`alt_fuel_fraction` is a single scalar baked into route-level emission-factor and SEC calculations, not
a scenario/time-varying parameter, and is not linked to any MSW-supply constraint (the model's only
supply-side constraint of this kind is the SCM fly-ash/slag cap, which is a *different* lever — clinker
substitution, not fuel substitution). See INT-01 (§8.1).

### 6.5 CCUS

| Source | CCUS in cement | Capture rate / scale | Timing | Cost |
|---|---|---|---|---|
| Model (CPS/NZS) | `CCUS-Blended` route, `ccus_active` toggle (default on) | 90% of process+combustion CO₂ per unit of route-level production; `max_ramp_mt_yr: 30` (unconstrained beyond that once started) | `start_year: 2030`, `lead_years: 4` | capex $220/t cement capacity; fom $12/t/yr; vom $14/t |
| IEA 2DS (global) | Commercial-scale by 2030; captured CO₂ reaches 25-29% of total generated CO₂ by 2050 | 552-707 MtCO₂/yr globally by 2050 (2DS); avoided-cost range $55-70/tCO₂ (oxy-fuel) to $90-150/tCO₂ (post-combustion), excluding transport/storage | Commercial-scale demonstration target: 2030 | $204-254 bn cumulative global additional investment by 2050 (largest single lever in the roadmap vision) |
| NITI 2026 (India) | 35-54% of cement-sector emissions reducible via CCUS by 2070 (463-715 MtCO₂e cumulative); ~90% of *process* emissions targeted; 95% of India's total CCUS demand (17 GtCO₂/yr by 2070, all sectors) expected via CCS, 5% via CCU | India cement-sector CCUS Mission **pilot** target: 2,000 TPD capture (~0.67 MTPA) + 2,000 TPD utilisation, INR 1,100 crore estimated investment | Mission Document in drafting (Inter-Ministerial Committee under Ministry of Power); pre-requisites (storage-site mapping, land, transport infra) stated to need 5-10 years before CCS is viable at scale; CCU positioned as the "best near-term option" precisely because CCS needs that long lead time | Not given as a single $/tCO₂ figure for India cement specifically in this source |

**Gap:** Both sources agree CCUS is the largest single lever for cement (IEA: 48% of cumulative 2DS
savings; NITI: 35-54% of 2070 reduction) and both agree it needs a long lead time before scaling. The
model already has a CCUS route starting 2030 with a 90% capture rate — broadly consistent with both
sources' *end-state* assumptions — but its production ramp (`max_ramp_mt_yr: 30`, i.e. up to 30 Mt/yr of
new CCUS-equipped capacity once the 4-year lead time has elapsed) is **not anchored to India's own
stated pilot-scale reality**: NITI's National CCUS Mission cement-sector target is only 0.67 MTPA
(0.00067 Gt) of capture, explicitly framed as a pilot requiring further validation before any scale-up,
with 5-10 years of prerequisite infrastructure work. The model's 2030 start date is consistent with
NITI's Mission timeline, but nothing in the model prevents CCUS from ramping to tens of Mt/yr immediately
after 2034 (2030 + 4-year lead), which is far faster than the India-specific pilot-to-scale pathway NITI
describes. See INT-03 (§8.3).

### 6.6 Carbon Price vs CCTS (Cement)

| Year | Model CPS | Model NZS | NITI 2026 CCTS (cement) |
|---|---|---|---|
| FY2023-24 | $3/tCO₂ (2024) | $12/tCO₂ (2024) | Baseline year (no price given; intensity baseline set here) |
| FY2025-26 / FY2026-27 | ~$4-8/tCO₂ (interpolated) | ~$15-25/tCO₂ (interpolated) | Compliance periods: 186 obligated entities, 40:60-weighted reduction target totalling **3.62%** average GHG-emission-intensity reduction, worth an estimated **264 MtCO₂e** reduction potential. **No carbon-credit price is stated for cement** in this source (unlike steel, where LSE Grantham gave an explicit INR 400-900/tCO₂e Phase-1 price range — no equivalent figure was found for cement in REF-009) |
| 2030+ | $8→$15 (CPS) | $45→$110 (NZS) | Not projected beyond the two stated compliance periods |

**Gap:** Structurally identical to steel's INT-01 finding. CCTS for cement — like for steel — is an
**intensity-reduction compliance scheme** (percentage target against a baseline year, not a declared
absolute carbon price), and the model's `carbon_price` key applies an absolute $/tCO₂ charge to total
CO₂ output. Unlike steel, no explicit implied credit price (e.g. INR/tCO₂e) was found for cement
anywhere in REF-009 — the roadmap discusses the *target* (3.62%, 264 MtCO₂e) and the *MACC* (marginal
abatement cost per lever, §6.7 below) but not a market-clearing credit price, so even the magnitude of a
"CCTS-faithful" carbon-price proxy for cement is less well evidenced than it was for steel. This is
flagged honestly as a gap with **weaker price evidence than steel's equivalent intervention** (the
reduction-target percentage and MtCO₂e figures are solid; a $/tCO₂ translation would require either an
assumption or cross-referencing steel's Phase-1 price as a sector-agnostic proxy, which this document
does not do without saying so explicitly). See INT-04 (§8.4).

### 6.7 Marginal Abatement Cost Curve (MACC) — NITI 2026 only (no equivalent IEA MACC in REF-008)

NITI 2026 gives a lever-by-lever MACC (Figure 3.3, §3.2) with these explicit per-lever figures:

| Lever | Emission-reduction potential (share of 2070 reduction) | Marginal cost sign | Specific cost figures given |
|---|---|---|---|
| Clinker substitutes | 11-15% (145-200 MtCO₂e) | **Negative** (net savings) | Savings of ~USD 20/tCO₂ (~INR 1,600/tCO₂) |
| Alternative fuels | 6-13% (80-172 MtCO₂e) | Positive, but RDF-specific worked example shows only +0.74% cost increase at 20% TSR | RDF ranges INR 1,500-2,000/t vs coal/pet coke INR 1,200-1,500/t; transport-dominated |
| Decarbonisation of electricity | 6-10% (80-133 MtCO₂e) | Positive (RE RTC landed cost cited at INR 5.1/kWh vs base tariff INR 3.6/kWh) | — |
| Energy efficiency (7 levers) | 5-10% of total; individual levers 0.1-2-5% each | Mostly negative (savings) | Refractory: 2.8-3.6 (INR'000/tCO₂) savings; efficient kiln/pre-heater: 2.0-2.8; automation: 3.2-4.0; burner retrofit: 0.4-1.2; CPP heat-rate: 1.6-2.4 (all savings, i.e. negative abatement cost) |
| CCUS | **35-54%** (463-715 MtCO₂e) — largest lever | **Highest positive cost of all levers** (MACC states this explicitly; no single $/tCO₂ figure given for India cement) | Not quantified as a single $/tCO₂ figure in this source |

This MACC has no direct counterpart in the model (the LP optimises on the model's own route economics,
not on a pre-computed MACC), but it is useful as an **external validation benchmark**: if a future model
run under CPS/NZS activates clinker substitutes and EE levers before CCUS, and CCUS only enters once the
carbon price is high enough to clear its (unstated but "highest") marginal cost, that ordering would be
qualitatively consistent with NITI's MACC. This is noted for a future verification step, not performed
in this phase (no model runs were made).

---

## 7. Gap Analysis

### 7.1 Gap Candidates — Validated Through Comparison Chain

| Gap_ID | Parameter | Gap type | Key difference | Model treatment | Disposition |
|---|---|---|---|---|---|
| GAP-CEM-001 | Alternative-fuel/RDF thermal substitution ramp | Scenario gap (parameter unexplored / static) | NITI: 3-4% (2025) → 20% (2030) → 50% (2050) → 100% (2070), MSW-supply-constrained; Model: fixed `alt_fuel_fraction=0.30` for the whole horizon | `alt_fuel_fraction` hardcoded per route, not scenario/time-varying, no MSW supply link | **INT-01** |
| GAP-CEM-002 | Within-route SEC / energy-efficiency improvement trajectory | Technology-representation gap | IEA: -10% global clinker SEC by 2050 (2DS); NITI: 7 EE levers = 5-10% of total reduction, each with its own quantified MAC; Model: SEC is a static per-route constant | No `sec_improvement`-equivalent override key exists for cement (steel has one) | **INT-02** |
| GAP-CEM-003 | CCUS pilot-to-scale ramp realism | Scenario gap (ramp-rate mismatch) | NITI: explicit pilot target of 0.67 MTPA under the National CCUS Mission, 5-10 yr prerequisite infrastructure build-out before scale-up; Model: `max_ramp_mt_yr: 30` with no pilot-stage constraint once the 2030 start year + 4-yr lead time has passed | CCUS route economics alone determine ramp; no explicit pilot-scale cap | **INT-03** |
| GAP-CEM-004 | Carbon market mechanism (CCTS vs absolute carbon price) | Methodological (mechanism, not just level) | CCTS is a 3.62%-intensity-reduction compliance target (264 MtCO₂e, 186 entities, FY2023-24 baseline), not a $/tCO₂ price; Model applies an absolute `carbon_price` to total CO₂ | No intensity-target-based policy lever exists; only absolute $/tCO₂ | **INT-04** (weaker price evidence than steel's equivalent — see §6.6) |
| GAP-CEM-005 | India cement demand/production trajectory to 2070 | Interpretation gap (calibration, pre-existing in repo) | Three non-reconcilable "NITI" demand series exist in the repository (Vol.4 Table E1: 1,985 Mt 2070; `cement_config.yaml`: 1,900 Mt; NITI 2026 Roadmap, this session: 2,100 Mt) | Model uses the 1,900 Mt series as its sole "niti" `demand_trajectories` option | **INT-05** (sensitivity, not a decarbonisation lever) |

### 7.2 Non-Gaps (Model Already Covers)

| Parameter | Initial hypothesis | Verdict | Reason |
|---|---|---|---|
| CCUS existence | Thought CCUS might be entirely absent (as it was for steel pre-INT-03) | **NOT A GAP** | Cement model already has a dedicated `CCUS-Blended` route with 90% capture, correct process/combustion CO₂ split, and a plausible 2030 start year. Only the *ramp realism* (GAP-CEM-003) is a gap, not CCUS's existence. |
| Clinker substitution / SCM constraint | Thought SCM availability might be unconstrained in the model | **NOT A GAP** | The model already has a genuinely sophisticated `scm_supply` cap (fly ash + slag, CPS/NZS-differentiated, declining post-2045/2035 as coal power and BF-BOF steel phase down) that is, if anything, more granular than either external source's treatment of SCM constraints. |
| LC3 / calcined-clay route | Thought LC3 might be absent | **NOT A GAP** | `Coal-LC3` route exists with the correct clinker factor (0.50) and a 2025 start year, matching NITI's description of LC3 as "actively under development... BIS standard IS 18189:2023 released in 2023." |
| Process vs combustion CO₂ separation | Thought the model might lump all CO₂ together, making CCUS's 90%-of-process-only capture unrepresentable | **NOT A GAP** | The backend explicitly separates `process_co2` (= clinker_factor × 0.525 tCO₂/kg, FROZEN_EXTERNAL, IPCC 2006 stoichiometry) from `combustion_co2` and `elec_co2`, and only applies `ccus_capture_rate` to the sum of process+combustion — directionally correct per both external sources. |
| PLI / green premium | Thought cement might lack any fiscal-incentive representation | **NOT A GAP** | `policy.pli_usd_per_t` (route-specific, CPS/NZS-differentiated) and `policy.green_premium_usd_per_t` (CBAM-linked, NZS only) both exist and are read by the Lab payload (`pli_active`, `green_premium` override). |

---

## 8. Intervention Shortlist

Five candidates, ranked by evidence strength and model feasibility.

---

### INT-01: RDF/MSW-Constrained Alternative-Fuel Thermal Substitution Ramp

**Hypothesis:** The model's `alt_fuel_fraction = 0.30` is a fixed constant for the entire 2024-2070
horizon on the `AltFuel-Blended` route. NITI 2026 gives a fully specified, India-calibrated,
MSW-supply-constrained ramp (3-4% → 20% by 2030 → 50% by 2050 → 100% by 2070) that the model does not
represent at all. Testing a scenario where the thermal-substitution rate follows NITI's trajectory
(instead of a flat 30%) tests whether the model's current baseline materially under- or over-states the
AF lever's contribution.

**Evidence:**
- NITI 2026 Table 3.1: "100% of thermal energy demand met by alternate fuels... 30% from green fuels and
  70% from alternate sources" by 2070.
- MoHUA 2018 guideline amendment target: 20% TSR by 2030 for cement plants within 400 km of an RDF plant.
- MSW availability curve (Figure 5.2): 38 Mt available (2024) rising to 54 Mt (2030); MSW *required* by
  the cement sector rising from 7 Mt (2024) to 31 Mt (2030) — i.e. supply exceeds requirement throughout
  this window in NITI's own projection, so the binding constraint in the near term is logistics/
  infrastructure, not raw MSW volume.
- Worked example (§5.1.8 of the source): 20% RDF TSR in OPC production raises cost by only +0.74%
  (5,600 → 5,641.6 INR/t) while cutting emissions ~5% (52.53 kgCO₂/t) — i.e. a near-break-even lever at
  the margin NITI examined.
- Investment estimate: ~INR 15,000 crore to scale RDF infrastructure; ~65,000 jobs.

**Quantitative scenario (3 variants):**

| Variant | 2025 | 2030 | 2050 | 2070 | Rationale |
|---|---|---|---|---|---|
| AF_Model_Baseline (=current) | 30% | 30% | 30% | 30% | Existing fixed `alt_fuel_fraction` |
| AF_NITI_Target | 4% | 20% | 50% | 100% | NITI 2026 Table 3.1 central case |
| AF_NITI_Constrained | 4% | 15% | 35% | 70% | Downside case reflecting the source's own-stated logistics/infrastructure barriers (400 km radius, short-term contracts, 10-12 day on-site storage limits) rather than the raw MSW-availability ceiling |

**Model parameter mapping:** `alt_fuel_fraction` is currently a config constant inside `routes.AltFuel-Blended`,
not an override key. **Model extension required**: would need either (a) a new scenario-keyed,
year-interpolated trajectory in `cement_config.yaml` analogous to `carbon_price_usd_per_tco2`, or (b) a
new Lab override key (e.g. `alt_fuel_tsr_2070`) read by `build_milp`, mirroring how `grid_ei_2070` is
handled. The existing `alt_fuel_cap` override (caps *production volume* through the AltFuel-Blended route
as a fraction of demand) is a different mechanism and does not substitute for this.
**Novelty:** First representation of India's RDF-specific policy target (as opposed to a generic,
static "alternative fuels" share) in the cement model.

---

### INT-02: Within-Route SEC / Energy-Efficiency Improvement Trajectory

**Hypothesis:** The model's `thermal_sec_gj_per_t_clinker` values are static per route for the whole
horizon. Both external sources quantify a continuous within-technology efficiency gain (IEA 2DS: -10%
global average 2014→2050; NITI: 7 named EE levers worth 5-10 percentage points of the total 2020→2050
emission-intensity decline, each individually costed). The model currently can only improve average SEC
by shifting production between routes (e.g. Coal-OPC 4.2 → Coal-Blended 3.1), which conflates the EE
lever with the clinker-substitution lever and cannot represent "the same kiln getting more efficient."

**Evidence:**
- IEA 2DS: global average clinker SEC falls from 3.5 GJ/t (2014) to 3.1 GJ/t (2050), i.e. -11.4%,
  attributed explicitly to "improving energy efficiency" as a lever *separate from* fuel switching and
  clinker-ratio reduction (IEA's own levers framework treats these as four distinct, only-partially-additive
  categories).
- NITI 2026 Figure 4.3 and surrounding text: refractory improvements (2-5% reduction, savings of
  2.8-3.6 INR'000/tCO₂); efficient kiln/pre-heater (1% reduction, savings 2.0-2.8 INR'000/tCO₂);
  automation (0.4% reduction, savings 3.2-4.0 INR'000/tCO₂); burner retrofit (0.1% reduction, savings
  0.4-1.2 INR'000/tCO₂); CPP heat-rate reduction (0.3% reduction, savings 1.6-2.4 INR'000/tCO₂) — all
  **Group A, "economically viable, industry can implement independently"**, i.e. not contingent on any
  policy signal, and all net cost-saving (negative abatement cost).
- NITI: "Research suggests the cement industry could cut three-quarters of its CO2 emissions by 2050 and
  7% of overall emissions can be reduced by implementation of existing EE technologies (CII 2023)" — an
  independent third-party citation inside the source, not the working group's own number, flagged here
  as such.

**Quantitative scenario (illustrative, not yet model-feasible without an extension):**

| Variant | SEC improvement by 2050 (within-route, vs 2024 route value) | Rationale |
|---|---|---|
| SEC_Model_Baseline (=current) | 0% (static) | Existing behaviour |
| SEC_NITI_EE_Levers | -5 to -10% | Sum of the 7 named EE levers' emission-reduction shares (conservative: treat as a direct SEC proxy, acknowledging the NITI figures are *emission-intensity* shares, not pure SEC — see caveat below) |
| SEC_IEA_2DS_Pace | -10% (clinker SEC) by 2050 | IEA global 2DS pace applied uniformly across routes |

**Caveat (stated explicitly, not resolved):** NITI's 5-10% figure is a share of *emission-intensity*
reduction (which bundles SEC improvement with whatever fuel-mix changes those 7 measures also induce,
e.g. CPP heat-rate reduction affects electricity-related emissions, not clinker SEC). Treating it as a
pure SEC multiplier is an approximation this document flags rather than silently adopts.

**Model parameter mapping:** No existing override key. **Model extension required**: analogous to
steel's `sec_improvement` key — would need `thermal_sec_gj_per_t_clinker` (and/or `elec_kwh_per_t_cement`)
to accept a year-indexed multiplier per route, read in `build_milp`'s per-route loop (currently these are
read once from `_route_cfg(rid)` with no year dependence).
**Novelty:** Separates the EE lever from the clinker-substitution lever for the first time in this model,
matching both sources' explicit four-lever decomposition (EE / AF / clinker ratio / CCUS).

---

### INT-03: CCUS Pilot-to-Scale Realistic Ramp Constraint

**Hypothesis:** The model's CCUS-Blended route starts in 2030 (matching NITI's Mission timeline
directionally) but, once its 4-year lead time elapses, is only constrained by `max_ramp_mt_yr: 30` —
i.e. nothing in the model prevents CCUS-equipped capacity from scaling to tens of Mt/yr by the mid-2030s.
NITI's own National CCUS Mission cement-sector target is a **pilot** of 0.67 MTPA (0.00067 Gt/yr),
explicitly described as requiring 5-10 years of prerequisite infrastructure (storage-site mapping, land
acquisition, transport pipeline build-out) before any scale-up is credible. Testing a pilot-constrained
ramp (hold CCUS-equipped capacity near the Mission's 0.67 MTPA pilot scale through the mid-2030s, then
allow the existing `max_ramp_mt_yr` logic to take over) tests how much of the model's current CCUS
contribution is an artefact of an unconstrained ramp rather than a genuinely achievable pathway.

**Evidence:**
- NITI 2026 §5.3.4: "the intended target for the cement sector is 2,000 TPD of capture (~0.67 MTPA) and
  2,000 TPD of utilisation... for pilot projects." INR 1,100 crore estimated investment for this pilot
  tranche specifically.
- NITI 2026 §5.3.1: "This 95% CCS potential... has extensive pre-requisites related to investments and
  infrastructure development, which will need 5-10 years of preparation to begin being viable."
- NITI 2026 Table 4: "The key pre-requisites for CCS project are mapping of storage sites, land
  acquisition, development of transport infra, etc. which will require at least 5-10 years. Therefore,
  Carbon Capture and Utilisation (CCU) emerges the best option for Cement Sector" as a near-term
  interim measure.
- IEA 2DS (global, not India-specific): commercial-scale deployment target also 2030, consistent in
  direction but with no India-specific pilot-scale figure given — IEA's number is a *global* 552-707
  MtCO₂/yr by 2050, several orders of magnitude above NITI's stated India cement pilot target, which is
  expected (global vs single-sector-single-country), not a contradiction.

**Quantitative scenario:**

| Variant | CCUS-equipped capacity cap, 2030-2035 | Ramp after 2035 | Rationale |
|---|---|---|---|
| CCUS_Model_Baseline (=current) | Unconstrained (only `max_ramp_mt_yr: 30` applies from 2030) | Unconstrained | Existing behaviour |
| CCUS_NITI_Pilot_Constrained | Capped at ≈0.67 Mt/yr production through 2035 (NITI Mission pilot scale) | `max_ramp_mt_yr: 30` applies from 2035 onward | NITI's explicit 5-10 year prerequisite-infrastructure framing |

**Model parameter mapping:** Would require a new, time-windowed ramp cap specific to the CCUS-Blended
route — e.g. a scenario-keyed `ccus_pilot_cap_mt` read alongside the existing `max_ramp_mt_yr` /
`cutoff_year_*` logic in constraint 5 of `build_milp` (currently that block only reads a single
route-level `max_ramp_mt_yr`, with no year-windowing).
**Novelty:** Tests whether CCUS's large modelled contribution (consistent with both sources' "largest
lever" framing) survives a realistic near-term ramp constraint, or whether it is an artefact of the LP
being free to scale CCUS as fast as its own economics allow once unlocked.

---

### INT-04: CCTS-Faithful Intensity Signal for Cement (Replacing/Supplementing the Absolute Carbon Price)

**Hypothesis:** As for steel, CCTS for cement is an intensity-reduction compliance scheme
(186 obligated entities, 3.62% average reduction target worth 264 MtCO₂e, FY2023-24 baseline,
two compliance periods FY2025-26/FY2026-27 at a 40:60 split), not an absolute $/tCO₂ price. The model's
`carbon_price` key (CPS $3→$42, NZS $12→$260 by 2070) applies an absolute charge. Testing a scenario
with a weak, near-term CCTS-consistent signal (rather than the modelled CPS/NZS trajectories) would test
whether the currently-notified policy mechanism is sufficient to activate any of the model's decarbonisation
routes, mirroring steel's INT-01 finding that CCTS alone drives only incremental efficiency, not route
switching.

**Evidence:**
- NITI 2026 §2.5 / Table 2.1: CCTS compliance mechanism details — mandatory, facility-level, 186
  obligated entities (cement), FY2023-24 baseline year, FY2025-26 + FY2026-27 compliance periods,
  40:60-weighted average ~3%/yr reduction target, totalling 3.62%, worth an estimated 264 MtCO₂e
  reduction potential (MoEFCC Draft GHG Emission Intensity Target Rules, April 2025).
- NITI 2026 §5.1.8: separately notes "the CCTS targets for OPC cement are about 7% by 2027" in the
  context of the RDF worked example — a different, higher figure than the 3.62% average cited in §2.5.
  **This is a within-source inconsistency, flagged rather than silently resolved**: §2.5's 3.62% appears
  to be the sector-wide average target, while §5.1.8's 7% may refer specifically to OPC-producing
  entities (which, being higher-clinker, higher-emission-intensity, could plausibly face a steeper
  reduction target) — but the source does not state this explicitly, so the two figures are reported
  side-by-side rather than reconciled.
- **No explicit carbon-credit price (INR/tCO₂e or USD/tCO₂) for cement CCTS was found** in REF-009,
  unlike steel's LSE Grantham-sourced INR 400-900/tCO₂e Phase-1 figure. This materially weakens the
  "quantitative scenario" below relative to steel's equivalent intervention — flagged explicitly rather
  than inventing a price by analogy to steel.

**Quantitative scenario (price assumption is explicitly borrowed from steel's CCTS evidence base, not
from a cement-specific source — flagged as such):**

| Variant | 2026 | 2030 | 2050 | 2070 | Rationale |
|---|---|---|---|---|---|
| CCTS_Weak (cement, by analogy to steel's Phase-1 price) | $8-11 | $8-11 | $8-11 | ~$15-20 | Borrows steel's INR 400-900/tCO₂e (~$5-11) Phase-1 price as a sector-agnostic CCTS proxy, since no cement-specific price was found — **this substitution should be reviewed before any model run**, not treated as established |
| CCTS_Intensity_Target_Only | n/a — this variant instead caps model-wide emission intensity at a 3.62% reduction from the FY2023-24 (≈2024) baseline by FY2026-27, with no price signal at all | Tests NITI's literal mechanism (a quantity/intensity constraint) rather than translating it into a price, avoiding the unevidenced price-borrowing above | |

**Model parameter mapping:** `carbon_price` (existing key, for the price-proxy variant); the
intensity-target variant would require a **new constraint type** (cap on `CO2[t] / total_production[t]`
relative to a baseline year), which the current LP does not have (its only output-tracking is
`co2_intensity_tco2_per_t` as a *reported* ratio, not a constrained one — see `yearly[y]["co2_intensity"]`
in the results builder, which is computed post-hoc, not enforced in `add_row`).
**Novelty:** Mirrors steel's strongest-evidenced finding (CCTS mechanism mismatch) but is honestly weaker
for cement on the price-level question; the intensity-target variant, if implemented, would be a more
faithful test of CCTS's actual mechanism than any price-proxy.

---

### INT-05: NITI 2026 Cement Roadmap Production Trajectory as a Demand-Model Sensitivity (not a lever)

**Hypothesis:** `cement_config.yaml`'s `demand_trajectories.niti` entry (395→1,900 Mt by 2070, cited to
"NITI Aayog Sectoral Insights: Industry Vol.4 (Feb 2026), Figure 3.8") is one of three irreconcilable
NITI-attributed production series already present or newly found in this repository (§2.3, §6.1). Adding
the NITI 2026 Cement Roadmap's own CMA-sourced trajectory (427→2,100 Mt by 2070) as a fifth entry in
`demand_trajectories` lets the Lab/Demand Explorer test how sensitive the sector's cost and CO₂ outputs
are to the choice of demand anchor — without resolving which figure is "correct" (that remains an open
human-review item per the existing GAP-REAL-001 disposition).

**Evidence:**
- NITI 2026 Roadmap, Figure 3.1 and surrounding text: 334 Mt (2020) → 427 Mt (2024) → 660 Mt (2030) →
  ~1,720-1,750 Mt (2047) → 1,920 Mt (2050) → 2,100 Mt (2070), sourced to CMA.
- The roadmap itself states: "While CMA factors in GDP growth, infrastructure investment, and other
  real-world demand drivers, its modelling approach differs from NITI Aayog's macro-economic scenarios;
  the two sets of numbers are therefore not directly comparable" — i.e. the source itself warns against
  treating this as interchangeable with the Vol.4/`cement_config.yaml` "niti" series, which is exactly
  why this is proposed as an explicit, separately-labelled sensitivity option rather than a baseline
  replacement.

**Quantitative scenario:** Add a fifth `demand_trajectories` entry, e.g. `niti_cement_roadmap_2026`,
with anchors `{2024: 427, 2030: 660, 2047: 1735, 2050: 1920, 2070: 2100}`, labelled distinctly from the
existing `niti` (Vol.4-sourced) entry, and sourced explicitly to REF-009 rather than REF-004.

**Model parameter mapping:** `demand_trajectories` dict in `cement_config.yaml`, read by
`_get_demand()`/`get_demand_trajectories()` — no code change needed, only a config addition, making this
the lowest-risk candidate of the five.
**Disposition:** Sensitivity/diagnostic, not a decarbonisation-lever intervention — it changes the scale
of the problem, not the technology mix choices available to solve it.

---

## 9. Rejected Candidates

| Candidate | Reason for rejection |
|---|---|
| Belite/CSA/alkali-activated alternative binders (IEA §4, "Spotlight") | IEA itself states these are premature for a least-cost techno-economic evaluation: "there is currently no independent, publicly available and robust life-cycle assessment for any of the discussed alternative binders or associated comparative quantification of production costs." Not a quantified, India-calibrated scenario in either source. |
| Recarbonation as a modelled sink | NITI explicitly frames this as requiring a dedicated future assessment study (MoEFCC-led, Tier 1/2/3 methodology choice still open) — "an assessment study for India's recarbonation potential requires an evaluation" — not yet a quantified input, by the source's own admission. |
| Kiln electrification / green hydrogen for cement | NITI 2026 mentions these only as a forward-looking footnote ("the emergence of new technologies such as green hydrogen and kiln electrification presents transformative opportunities... in addition to adopting new technologies and scaling up various decarbonisation measures, the remaining emissions can be addressed through...") with no quantified India-specific pathway given. Rejected as off-pathway for this phase, consistent with the steel precedent's treatment of coal gasification for H₂. |
| CSA (calcium sulfoaluminate) cement scale-up | NITI gives global market context (2-3% global penetration, 1.5-3× OPC cost in Europe/China) but no India-specific production or cost trajectory — a standards-definition recommendation (Group B1), not a quantified decarbonisation lever ready for model representation. |
| Polluter Pays Principle / 100% fly-ash allocation | Both explicitly placed by NITI itself in "Group D: Deprioritised solutions" due to limited impact and/or low implementation feasibility — the source has already screened these out. |
| Recycled-aggregate / C&D-waste clinker substitution | Mentioned only qualitatively ("BIS now permits the use of concrete made from recycled material and processed C&D waste... concrete users must integrate this into circular value chains") with no quantified substitution rate or cost given. |

---

## 10. Files Created / Modified

| File | Type | Status | Notes |
|---|---|---|---|
| `sector-backends/research/cement_sector_research.md` | New file | CREATED | This document |
| `sector-backends/research/` | New directory | CREATED | — |
| `reference_data_workflow/source_register.xlsx` (REF-008, REF-009 rows) | Existing workbook | **PENDING UPDATE** | `Content_Review_Status` should move from "Not reviewed"/"Needs review" to "Reviewed" with page ranges noted in this document (§3.1) |
| `reference_data_workflow/scenario_register.xlsx` (SC-CEMC-001, SC-CEMC-002, SC-CEMR-001 rows) | Existing workbook | **PENDING UPDATE** | `Extraction_Status` should move from "Not started"/"To be extracted" to populated, using §4.2 of this document; 3 new rows needed for SC-CEMC-003 (B2DS), SC-CEMR-002, SC-CEMR-003 (CCTS) |
| `reference_data_workflow/data_extraction.xlsx` | Existing workbook | **PENDING POPULATION** | ~35-40 new `quant_observations` rows available from §5-§6 of this document (REF-008/REF-009 attributed; existing cement rows are all REF-004/REF-001-attributed, so no duplication) |
| `reference_data_workflow/assumption_comparison.xlsx` | Existing workbook | **PENDING POPULATION** | Rows per §6.1-§6.7 comparison tables |
| `reference_data_workflow/gap_register.xlsx` | Existing workbook | **PENDING POPULATION** | 5 new rows (GAP-CEM-001 through -005, §7.1); existing GAP-REAL-001 (cement demand discrepancy) should be cross-referenced from GAP-CEM-005, not duplicated |
| `reference_data_workflow/research_matrix.xlsx` | Existing workbook | **PENDING POPULATION** | Matrix rows per §8 |
| No production model code modified | — | CONFIRMED | `sector-backends/cement_backend_v3.py` and `cement_config.yaml` were read but not edited, per task instructions |

---

## 11. Workbook Population Plan (for a future session — not performed now)

1. `source_register.xlsx` — update REF-008/REF-009 review status; no new source rows needed (both were
   already pre-registered).
2. `scenario_register.xlsx` — populate SC-CEMC-001/002/SC-CEMR-001 (already-registered placeholders) and
   add SC-CEMC-003 (B2DS), SC-CEMR-002, SC-CEMR-003 (CCTS).
3. `data_extraction.xlsx` — add quant_observations for every numbered figure in §5-§6 above, each tagged
   REF-008 or REF-009 (and Scenario_ID where applicable), keeping assumptions and reported results in
   separate rows per the existing sheet schema (`assumptions` vs `quant_observations`/`qual_observations`).
4. `assumption_comparison.xlsx` — one row per cross-reference table entry in §6.
5. `gap_register.xlsx` — GAP-CEM-001 through GAP-CEM-005, cross-referencing the pre-existing GAP-REAL-001
   (same underlying demand-trajectory conflict, now with a third data point).
6. `research_matrix.xlsx` — one row per intervention candidate (§8), referencing the Gap_IDs.
7. Run the existing validator (`reference_data_workflow/scripts/validate_workbook.py`, if present —
   referenced by the steel precedent) — target 0 errors.

---

## 12. Next Steps

### Pre-implementation checks (before any model work):
1. **Resolve the three-way demand-trajectory conflict (GAP-CEM-005/GAP-REAL-001)** — ideally by locating
   the exact Vol.4 Figure 3.8 chart-image data and determining why `cement_config.yaml`'s "niti" anchors
   (1,900 Mt @2070) differ from both Vol.4's own Table E1 (1,985 Mt) and this roadmap's CMA-sourced figure
   (2,100 Mt). This is a human-review item per the existing GAP-REAL-001 disposition — not resolved by
   this research phase.
2. **Verify the within-source CCTS percentage inconsistency** (§8.4: 3.62% sector-average vs 7% for OPC
   specifically) before choosing which figure to use in any intensity-target constraint.
3. **Decide whether to borrow steel's CCTS price evidence for INT-04**, or to implement the
   intensity-target variant instead (recommended, since it does not require an unevidenced
   cross-sector price assumption).

### Model implementation candidates (after workbook population + verification), ranked by risk:
4. **INT-05 (demand sensitivity)** — lowest risk: config-only addition to `demand_trajectories`, no code
   change.
5. **INT-01 (RDF/AF ramp)** — needs a new scenario-keyed, year-interpolated config entry plus a small
   `build_milp` change to read it in place of the current static `alt_fuel_fraction`.
6. **INT-04 (CCTS, intensity-target variant)** — needs a new constraint type (intensity cap relative to
   a baseline year), a genuine LP-structure change, not just a parameter.
7. **INT-02 (SEC/EE trajectory)** — needs per-route, year-indexed SEC, touching both the CO₂-accounting
   constraint and the COAL-consumption constraint; moderate risk of double-counting with the
   clinker-substitution lever if not carefully separated.
8. **INT-03 (CCUS pilot ramp)** — needs a new time-windowed capacity constraint specific to one route;
   lowest conceptual risk but requires careful interaction with the existing `lead_years`/`cutoff_year_*`
   logic to avoid infeasibility.

### PROJECT_STATE.md update (not performed in this phase):
9. `PROJECT_STATE.md` §3 and §6 should be corrected to say `cement_backend_v3.py` (not `_v2.py`) is the
   live backend — this was discovered as a stale-documentation issue during repository inspection (§2.1)
   and is out of scope for this research-note task, but is flagged here for a future session.
