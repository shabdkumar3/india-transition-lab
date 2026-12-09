# Fertiliser Sector Research: Reference Scenarios, Gaps, and Intervention Candidates
**India Transition Lab — Research Phase**
*Author: Niti Lab | Date: 2026-10-26 | Status: COMPLETE (ready for workbook population; model NOT run)*

**Directory placement and spelling note:** This file lives at `sector-backends/research/fertiliser_sector_research.md`,
mirroring the steel and cement precedents (research kept next to the live model, not inside a legacy
per-sector directory). The live model is confirmed to be **`sector-backends/fertiliser_backend_v3.py`** +
**`sector-backends/configs/fertiliser_config.yaml`**: `combined_backend.py` (lines 51/71/132-133) imports
`fertiliser_backend_v3` and mounts it at `/fertiliser`; `D:\niti\fertiliser-transition-model\` (`src/fertiliser_model/`,
`webapp/app/`) contains **no YAML/JSON config files at all** and is not imported anywhere in `combined_backend.py` —
the same stale-legacy pattern cement's research found for `cement-transition-model/`. `PROJECT_STATE.md` (dated
2026-09-01) still documents `fertiliser_backend_v2.py` as the port-8004 backend (§6, "Fertiliser Backend
(`fertiliser_backend_v2.py`, port 8004)") — this is **stale documentation**, confirmed stale by direct inspection
of `combined_backend.py`, which is the actual service `start_all.ps1` runs. `fertiliser_backend_v2.py` still
exists on disk (582 lines) but is not served. "Fertiliser" (not "fertilizer") is used throughout this document
for consistency with the rest of the project; the live model code, config, and directory names all use the
"fertiliser" spelling as well, so no inconsistency exists to flag.

---

## 1. Executive Summary

This document captures the full research phase for extending the India Transition Lab's fertiliser sector
model, following the exact methodology used for steel and cement: external sources → reference scenarios →
source assumptions AND reported results (kept separate) → common data format → cross-source comparison →
gap identification → intervention candidates → model feasibility check. **No model runs were performed in
this phase.**

**Key findings in brief:**

| Finding | Significance |
|---|---|
| Both external sources describe India's existing ammonia capacity as overwhelmingly natural-gas-based (IEA: "more than 90% natural gas-based, with the remaining share... oil-based"; CEEW: describes "all the ammonia produced and used in India currently" as grey/gas-based with no coal mention at all). The model's 2024 baseline splits existing capacity 66% NG-SMR (12.6 Mt NH₃) / 34% Coal-Gasif (6.5 Mt NH₃) | Genuine, two-source-corroborated calibration discrepancy on India's feedstock mix — not a decarbonisation-lever gap, but a baseline-accuracy question with real consequences for route-mix results |
| CEEW's entire analytical contribution is an **incremental blending-ratio** framework (5%/10%/25%/50%/100% green-ammonia blend into existing grey capacity, with CO₂-feedstock-procurement costs modelled explicitly below a 16-30% blending threshold). The model has no blending mechanism at all — `Green-H2` is a discrete, all-or-nothing route that competes with `NG-SMR`/`Coal-Gasif` for new capacity, never partially substituting into existing plants | Genuine, quantified, India-calibrated structural gap — the model cannot represent the specific policy lever (incremental blending mandates) that is the centrepiece of CEEW's report and of India's actual stated NGHM blending-mandate approach |
| CEEW quantifies, in detail, how India's urea-subsidy mechanism (cost-plus reimbursement to producers, price-controlled farmgate price) and non-urea NBS mechanism (per-nutrient-kg subsidy, market-priced) create *asymmetric* fiscal exposure to a green-ammonia transition (10% blend at $700/t raises the subsidy bill 3-14% for urea vs under 6% — sometimes negative — for non-urea). The model has no subsidy mechanism of any kind — no price control, no cost-pass-through asymmetry between urea and non-urea, only a generic `pli_usd_per_t_nh3` (Green-H2 only) and `green_premium_usd_per_t_nh3` (Green-H2/Biomass-Reform only) | Genuine, strongly evidenced, India-distinctive structural gap — this is exactly the "genuinely distinctive policy feature" flagged as a research priority, and it is entirely unmodelled |
| The model's own `v3` code explicitly **removed** the urea CO₂-sequestration credit used in Vol.4/NITI's and CEEW's accounting (code comment: "CO₂ is released back to the atmosphere within weeks to months... on decadal timescales this is a 100% return flow, not a sink"), while Vol.4's own fertiliser section nets a 0.73 tCO₂/t-urea credit into its *reported* 2025 intensity figure (0.56 tCO₂/t fertiliser, NET) and CEEW's entire "net-negative industry" framing depends on crediting captured CO₂ uptake. The model's `vol4_reference` comparison block (2.30→0.10 tCO₂/t NH₃) is therefore not on a consistent accounting basis with Vol.4's own printed NET intensity figure, extending the pre-existing repository finding `GAP-REAL-002` | Confirmed and quantitatively extended cross-check of a pre-existing repository gap; not a new intervention, but material for anyone using the `vol4_reference` block as a validation target |
| Green-H2 has no electrolyser/renewable-capacity-scale-up constraint analogous to steel's `h2_supply_cap` — only a generic `max_ramp_mt_yr: 1.5` capacity-build-rate limit untethered to any GW-of-electrolyser or NGHM-target trajectory | Genuine model gap, directly answering the task's question: fertiliser does **not** share steel's H₂-supply-cap mechanism |

**Recommended candidates (5):** (1) incremental green-ammonia blending ratio as a new model mechanism,
(2) existing feedstock-mix (NG-SMR vs Coal-Gasif) recalibration sensitivity, (3) electrolyser/green-H₂
supply-scale-up constraint analogous to steel's `h2_supply_cap`, (4) urea-vs-non-urea subsidy pass-through
asymmetry, (5) near-zero/no-CCTS-coverage carbon-price sensitivity for fertiliser (weaker evidence, flagged
honestly).

---

## 2. Repository Inspection Summary

### 2.1 Which fertiliser model is actually live?

- `PROJECT_STATE.md` (dated 2026-09-01), §6, still documents `fertiliser_backend_v2.py` as the port-8004
  backend, with a route list (`Coal-Ammonia (base), NG-SMR, NG-SMR-CCUS, Green-H2-Urea, Bio-Ammonia`) and a
  `solve()` parameter list (`gas_price_adj, coal_price_adj, biomass_price_adj, pli_active, ccus_active,
  bio_ammonia_active, ng_smr_active, bio_cap, capex_by_route, discount_rate_adj`). This is **stale**.
  `D:\niti\combined_backend.py` (grep-confirmed, lines 51, 71, 132-133) imports `fertiliser_backend_v3` and
  mounts it at `/fertiliser` — this is the service `start_all.ps1` actually serves. `fertiliser_backend_v2.py`
  (582 lines) still exists on disk but is dead code from the running system's perspective.
- `D:\niti\fertiliser-transition-model\` (`src/fertiliser_model/optimization/...`, `webapp/app/scenarios.py`,
  `adapter.py`, `data_store.py`, `frozen_store.py`, `run_manager.py`, `schemas.py`) is legacy. A directory
  search for `*.yaml`/`*.json` config files anywhere under `fertiliser-transition-model/` returns **nothing**
  — no config exists for this legacy model to even run against today. It is not imported by
  `combined_backend.py`. No information was found there that is absent from
  `sector-backends/fertiliser_backend_v3.py` + `fertiliser_config.yaml`.
- `D:\niti\fertiliser-frontend\` is a separate, standalone Next.js app (its own `node_modules`, pages for
  `health/lab/methodology/pathway/technologies`) distinct from `unified-frontend/`, which is the actively
  developed 5-sector frontend per `PROJECT_STATE.md` §7. `fertiliser-frontend/` was not inspected further —
  it is out of scope for a backend/research-content question, and its existence does not change which
  *backend* serves data.
- This research note therefore treats **`sector-backends/fertiliser_backend_v3.py` +
  `sector-backends/configs/fertiliser_config.yaml`** as the current model and ignores
  `fertiliser_backend_v2.py` and `fertiliser-transition-model/`.

### 2.2 What the live model represents

`fertiliser_backend_v3.py` is a config-driven **annual LP (scipy HiGHS `milp`, continuous relaxation)**,
2024-2070, structurally similar to cement's v3 backend (capacity/new-capacity/activity/CO₂/slack variable
blocks, least-cost dispatch, elastic demand with a $10,000/t shortfall penalty).

**Routes modelled (5):**

| Route | 2024 existing (Mt NH₃) | CAPEX (USD/t NH₃/yr) | Gross CO₂ (tCO₂/t NH₃, 2024) | Notes |
|---|---|---|---|---|
| NG-SMR | 12.6 | 650 | ~1.9 (1.65 process + 0.25 combustion) | `max_ramp_mt_yr: 1.5`, no cutoff |
| Coal-Gasif | 6.5 | 900 | 2.90 | `fossil_decline: true`, `max_ramp_mt_yr: 0` (no new coal), `cutoff_year_cps: 2030` / `cutoff_year_nzs: 2028` |
| NG-SMR-CCS | 0.0 | 780 | ~0.42 (90% capture of 1.65 process CO₂ only; 0.25 combustion uncaptured) | "Blue ammonia"; start 2028, `green_premium_eligible` |
| Green-H2 | 0.02 (pilot only) | 1,600 | ~0 (electricity-only, RE-powered) | start 2026, `max_ramp_mt_yr: 1.5`, `pli_eligible`, `green_premium_eligible` |
| Biomass-Reform | 0.0 | 1,100 | 0.15 (near-biogenic) | start 2026, `max_ramp_mt_yr: 1.0`, biomass-supply-capped |

**Overrides actually read by `build_lp`/`_solve` (no formal `ALLOWED_OVERRIDE_KEYS` allowlist exists in this
backend — any key in the `overrides` dict not explicitly parsed is simply ignored):** `carbon_price`,
`gas_price_adj`, `coal_price_adj`, `h2_price_adj` (parsed but not used downstream — dead parameter),
`re_price_adj` (parsed but not used downstream — dead parameter), `biomass_price_adj`, `demand_anchors`,
`demand_model`, `capex_by_route`, `green_premium`, `wacc`, `ccus_active`/`ccs_active`, `bio_ammonia_active`/
`bio_active`, `ng_smr_active`, `bio_cap`, `grid_ei_2070`, `urea_fraction`, `biomass_cap_mult`, `h2_cost`,
`pli_active`. **There is no `h2_supply_cap`-equivalent key** — this directly answers the task's question:
the fertiliser model does **not** share steel's H₂-supply-cap mechanism. Green-H2's only capacity constraint
is the generic `max_ramp_mt_yr: 1.5` (a flat build-rate ceiling applied identically to every route), with no
link to electrolyser GW, renewable-power availability, or the National Green Hydrogen Mission's (NGHM)
production targets.

**CPS/NZS are both internal scenario configurations, not external references**, introduced here only as the
model's own baseline:
- CPS carbon price: $5/tCO₂ (2024) → $110/tCO₂ (2070); NZS: $5 → $185/tCO₂.
- Demand: six named trajectories exist (`niti`, `model_fitted`, `india_policy`, `international`,
  `high_agriculture`, `efficiency_nue`), all sharing a common 2024 anchor of 17.3 Mt NH₃/yr (= 30.5 Mt urea ×
  0.567 NH₃/urea mass ratio). The `niti` trajectory (17.3 → 31.2 Mt NH₃ by 2050 → 39.7 Mt NH₃ by 2070) is the
  CPS/NZS default when no Lab override is supplied.
- `vol4_reference.co2_intensity_tco2_per_t_nh3`: 2024: 2.30, 2030: 1.80, 2040: 1.00, 2050: 0.40, 2070: 0.10
  tCO₂/t NH₃ — used as a reported comparison target, not wired into the LP's constraints. See §2.3 below for
  why this block is not on a consistent accounting basis with Vol.4's own printed fertiliser-section figures.
- Net CO₂ accounting: `route_net_co2()` explicitly **omits** the urea CO₂-sequestration credit that an
  earlier version of this model (and Vol.4's own reported figures, and CEEW's framing) applied. The code's
  own in-line comment explains the rationale: "While CO₂ is consumed in urea synthesis (Bosch-Meiser
  reaction), it is released back to the atmosphere within weeks to months when urea decomposes in soil
  (urease hydrolysis). On decadal timescales this is a 100% return flow, not a sink. Applying a sequestration
  credit caused all low-emission routes... to show net CO₂ = 0." This is a defensible decadal-atmospheric
  argument, but it diverges from both external sources' framing — see §6.5.

### 2.3 Calibration observations (not literature gaps — flagged for the record)

- **Existing feedstock mix (NG-SMR vs Coal-Gasif):** the model's 2024 baseline is 12.6 Mt NH₃ NG-SMR (66%)
  vs 6.5 Mt NH₃ Coal-Gasif (34%) of the 19.1 Mt NH₃ total existing capacity. Both external sources describe
  India's current ammonia fleet as overwhelmingly gas-based: IEA states directly, "Existing ammonia
  production capacity in India is more than 90% natural gas-based, with the remaining share provided by
  comparatively less efficient oil-based production facilities" (no coal mentioned at all for India); CEEW
  states "All the ammonia produced and used in India currently is grey ammonia, derived from reforming
  natural gas" (again, no coal mentioned). Two independent sources converge on describing India's existing
  fleet as NG-dominated with no material coal-gasification share, which is hard to reconcile with the
  model's 34% coal allocation. This is addressed as INT-02 below (a sensitivity/recalibration candidate,
  not a decarbonisation lever).
- **`vol4_reference` basis mismatch (confirms and extends pre-existing `GAP-REAL-002`):** the repository's
  own `gap_register.xlsx` already flags (`GAP-REAL-002`, pre-existing, phase1-agent session) that the
  frontend's fertiliser Vol.4-constant block (`sectors.ts` L1150-1157) "conflicts" with Vol.4's printed text.
  This research phase extracted the actual Vol.4 fertiliser-section figures (REF-004 §3.2.8, pp.94-97,
  already in `data_extraction.xlsx` as `QO-REAL-049` through `QO-REAL-055`): CPS emission intensity ~0.56
  tCO₂/t **fertiliser** in 2025 (explicitly stated as **NET** of the 0.73 tCO₂/t-urea CO₂ uptake credit),
  falling 32% by 2050 and 88% by 2070 (→ ≈0.38 and ≈0.07 tCO₂/t fertiliser respectively, back-calculated from
  the stated percentage reductions). The model's own `vol4_reference.co2_intensity_tco2_per_t_nh3` block
  states 2024: 2.30, 2050: 0.40, 2070: 0.10 tCO₂/t **NH₃** — a ~4× higher base-year figure on a different
  denominator (NH₃ vs finished fertiliser product) and, per §2.2 above, computed by the *current* backend
  code with **no** urea sequestration credit applied, whereas Vol.4's own 0.56 figure is explicitly NET of
  that credit. The 2050/2070 values (0.40/0.10 vs back-calculated ≈0.38/≈0.07) are coincidentally close in
  magnitude despite this basis mismatch, which if anything makes the discrepancy easy to miss. This is not a
  new finding independent of `GAP-REAL-002` — it is a quantitative confirmation and extension of it, flagged
  here for the record and not escalated to a new intervention (per the existing gap's "HUMAN REVIEW" status).

---

## 3. Sources Reviewed

### 3.1 Primary Sources (Downloaded + Fully Read, this session)

| Ref_ID (existing register) | Title | Year | Pages Read | Provenance |
|---|---|---|---|---|
| REF-013 | Ammonia Technology Roadmap: Towards more sustainable nitrogen fertiliser production | International Energy Agency (IEA) | 2021 | 1-168 full text (163 pp body + annexes) | EXTERNAL, Global with explicit India sections |
| REF-014 | Economic Feasibility of Green Ammonia Use in India's Fertiliser Sector | CEEW | 2024 | 1-38 full text (full report) | EXTERNAL, India-specific, National |

Both were already pre-registered in `reference_data_workflow/source_register.xlsx` by a prior
("phase1-agent", 2026-09-27) session with `Content_Review_Status = "Not reviewed"` (REF-013) /
"Not reviewed" (REF-014); this phase performs the actual full read and extraction. No other
fertiliser-sector source needed to be added. `scenario_register.xlsx` already carries two placeholder rows,
`SC-AMON-001` (IEA STEPS) and `SC-AMON-002` (IEA SDS), in "Not started" state; this research supplies the
content to complete them (see §11). Relevant Vol.4 fertiliser-section extractions already exist in
`data_extraction.xlsx` under `REF-004`/`SC-NITIV4-001` (`QO-REAL-046` through `QO-REAL-055`) from the same
prior session — this research cross-references but does not duplicate those rows.

### 3.2 Secondary sources cited *within* the two primary PDFs (not independently fetched, per task scope)

| Source cited | Appears in | What it's cited for |
|---|---|---|
| Patidar, Nitturu, Yadav, Mallya (2024), "Evaluating Net-zero Trajectories for the Indian Fertiliser Industry: MACC of Carbon Mitigation Technologies" (CEEW) | CEEW 2024, used for the 25 MTPA CO₂eq 2022-23 ammonia-production-emissions figure | India fertiliser-sector MACC — a companion CEEW report, not independently fetched in this phase |
| IRENA & AEA (2022), "Innovation Outlook: Renewable Ammonia"; Indo-German Energy Forum (2023), "Market Study & Location Assessment for Green Ammonia Production in India"; Pawar et al. (2021), "Potential of Green Ammonia Production in India" | CEEW 2024 §4 | Basis for CEEW's USD 700-950/t green-ammonia levelised-cost range |
| IEA (2021), "Is Carbon Capture Too Expensive?"; Smith et al. (2021), CO₂ transport/storage cost modelling | CEEW 2024 §4.3 | Basis for CEEW's CO₂-capture-cost assumptions (base USD 65/t CO₂, aggressive USD 20/t CO₂) |
| IFA (International Fertilizer Association) benchmarking datasets | IEA 2021, throughout Ch.1-2 | Basis for IEA's route-level BAT energy-intensity table (Table 1.2) |
| FAO (Food and Agriculture Organization) nitrogen/fertiliser-use datasets | IEA 2021, Ch.2 | Basis for IEA's nitrogen-demand projections |

---

## 4. Reference Scenarios Defined

### 4.1 Existing Model Scenarios (Internal — not a source)

| Scenario_ID | Name | Carbon signal | Demand (2024→2070, `niti` default) | Existing feedstock mix | Notes |
|---|---|---|---|---|---|
| SCEN_CPS | Current Policy Scenario | $5→$110/tCO₂ | 17.3→39.7 Mt NH₃ | NG-SMR 66% / Coal-Gasif 34% (2024) | Coal-Gasif cutoff 2030 |
| SCEN_NZS | Net Zero Scenario | $5→$185/tCO₂ | 17.3→39.7 Mt NH₃ (same as CPS) | Same route, stronger carbon price + lower gas/coal prices pull cleaner routes in earlier | Coal-Gasif cutoff 2028 |

### 4.2 External Reference Scenarios

| Scenario_ID | Source | Name | Scope | Carbon/policy instrument |
|---|---|---|---|---|
| SC-AMON-001 | REF-013 | Stated Policies Scenario (STEPS) | Global, with explicit India sub-sections | Current/announced policies continued; global ammonia production +37% by 2050, direct CO₂ -10% |
| SC-AMON-002 | REF-013 | Sustainable Development Scenario (SDS) | Global, with explicit India sub-sections | Paris-aligned; global ammonia production +23% by 2050, direct CO₂ -73% by 2050 |
| SC-AMON-003 (new, this phase) | REF-013 | Net Zero Emissions by 2050 Scenario (NZE) | Global (modelled regionally, presented globally) | Global energy-system net zero by 2050; ammonia direct CO₂ -96% by 2050 |
| SC-CEEW-001 (new, this phase) | REF-014 | Base-case green-ammonia blending economics | India, national, urea and non-urea separately | No carbon price imposed; MACC-style incremental blending-ratio analysis (5/10/25/50/100%), CO₂-capture-cost base case USD 65/t CO₂ |
| SC-CEEW-002 (new, this phase) | REF-014 | Aggressive-case green-ammonia blending economics | India, national | Same blending-ratio structure, lower CO₂-capture-cost case (USD 20-25/t CO₂) |

---

## 5. Common Parameter Framework

| Parameter | Model key | Unit | CPS 2030 | NZS 2030 | IEA STEPS 2030 (global) | IEA SDS 2030 (global) | CEEW base case |
|---|---|---|---|---|---|---|---|
| Ammonia production/demand | `demand_trajectories.niti` | Mt NH₃/yr | ~20.7 (`niti` interpolated) | same | not India-disaggregated for 2030 (global 185→~210 Mt by 2030 implied) | same global figure, different tech mix | n/a (CEEW is a cost study, not a production-trajectory study); baseline urea 28.3 Mt (=16.1 Mt NH₃), non-urea ~3.0 Mt NH₃ (FY22-23 actuals) |
| Existing feedstock mix (2024/25) | `routes.*.existing_mt_nh3` | % of existing capacity | NG-SMR 66% / Coal-Gasif 34% | same | ">90% natural gas-based... remainder oil-based" (India-specific statement, no coal) | same | "All... currently is grey ammonia, derived from reforming natural gas" (no coal mentioned) |
| Grey (NG-SMR) direct CO₂ intensity | route CO₂ fields | tCO₂/t NH₃ | 1.9 (1.65 process + 0.25 combustion) | same | BAT SMR: 1.8 (gross, incl. feedstock+fuel); global average today ~2.4 (implied from 450 Mt / 185 Mt) | — | not separately computed; implicit in grey-ammonia cost baseline |
| Blue (NG-SMR-CCS) capture rate | `ccus_capture_rate` | % of process CO₂ | 90% | same | BAT SMR+CCS captures both concentrated+dilute streams → 0.1 tCO₂/t NH₃ residual (far lower than model's ~0.42, since model only captures the process stream) | — | not covered |
| Green-H2 capex | `routes.Green-H2.capex_usd_per_t_nh3` | USD/t NH₃/yr | 1,600 (constant) | same | not given as a single global figure (region/site-specific, Fig 2.10/2.11) | — | not a capex figure — CEEW gives *levelised cost of ammonia* (LCOA) directly: USD 700-950/t |
| Green ammonia LCOA | (not a direct model output; model computes via LP cost minimisation, not a standalone levelised cost) | USD/t NH₃ | n/a | n/a | commercial vs near-zero cost range in Fig 1.6: roughly USD 400-950/t across all routes in 2020 | — | USD 700-950/t (IRENA/AEA 2022; IGEF 2023; Pawar et al. 2021) |
| Grey ammonia cost (urea) | derived from `feedstocks.natural_gas.price_usd_per_mmbtu` × `gas_gj_per_t_nh3` + opex | USD/t NH₃ | model-computed, not independently reported here | — | — | USD 197-510/t (FY19-20 to FY22-23 actuals) |
| Grey ammonia cost (non-urea) | n/a — model does not distinguish urea vs non-urea cost paths | USD/t NH₃ | n/a | n/a | — | USD 287-919/t (FY19-20 to FY22-23 actuals; 12-55% higher than urea due to import exposure) |
| Carbon price / carbon signal | `carbon_price_usd_per_tco2` | USD/tCO₂ | $5→$15 | $5→$30 | not a single figure (STEPS = policy continuation); CCS becomes cost-competitive at ≈$30/tCO₂ per IEA's own cost-curve analysis | not a single figure (least-cost optimisation) | not modelled — CEEW's §6.3 recommends *future* inclusion of fertiliser in the Indian Carbon Market, implying it is not currently covered |
| Electrolyser/renewable scale-up | no dedicated key; `max_ramp_mt_yr: 1.5` on Green-H2 (flat, all routes) | Mt NH₃/yr new capacity | 1.5 Mt/yr cap, not GW-linked | same | SDS: 110+ GW electrolyser capacity globally by 2050; India ≈25% of global electrolysis-based ammonia capacity by 2050 (≈30 GW implied) | same source | not covered (CEEW is a cost study, not a build-out study) |
| Urea subsidy pass-through | not modelled | — | n/a | n/a | not covered (global roadmap, not India fiscal-policy-focused) | explicit: 10% green blend at $700/t raises the urea-subsidy bill 3-14% (vs grey-ammonia-cost year); non-urea subsidy impact <6%, sometimes negative |

Where a cell says "not covered" or "not given as a single figure," no value has been estimated or
interpolated to fill it.

---

## 6. Cross-Reference Comparison Table

### 6.1 Existing Feedstock Mix (India)

| Source | India NG share of existing ammonia capacity | India coal share | Basis |
|---|---|---|---|
| Model (CPS/NZS 2024 baseline) | 66% (12.6 Mt NH₃ NG-SMR) | 34% (6.5 Mt NH₃ Coal-Gasif) | `fertiliser_config.yaml routes.*.existing_mt_nh3` |
| IEA 2021 | ">90%" | Remainder stated as **oil-based**, not coal | REF-013, "India" sub-section, Ch.2 |
| CEEW 2024 | Effectively 100% ("all the ammonia produced and used in India currently is grey ammonia, derived from reforming natural gas") | Not mentioned | REF-014, Introduction |

**Finding:** Two independent external sources, one global-roadmap and one India-specific cost study, both
describe India's existing ammonia fleet as essentially entirely gas-based, with IEA explicitly naming oil
(not coal) as the residual share. The model allocates fully a third of 2024 existing capacity to
coal-gasification. This is a genuine quantitative discrepancy worth testing as a sensitivity (does India in
fact have ~6.5 Mt NH₃/yr of coal-gasification-based ammonia capacity, e.g., legacy or revived
Talcher/Ramagundam-style plants, that these two particular sources simply did not disaggregate at this level
of detail? Or is the model's 34% coal allocation itself in need of correction?). This research does not
resolve which figure is correct — that is a human-review item — but documents the disagreement and proposes
testing its consequences (INT-02).

### 6.2 Green Ammonia Cost Trajectory and Crossover Point

| Year | Model Green-H2 implied cost driver | CEEW LCOA range | CEEW grey-ammonia cost range (urea) | IEA near-zero-route cost premium |
|---|---|---|---|---|
| 2024/25 | CAPEX $1,600/t NH₃/yr + elec @ CPS/NZS trajectory (no standalone LCOA reported by the model) | USD 700-950/t | USD 197-510/t (FY19-20 to FY22-23, volatile) | "typically 10-100% more expensive per tonne of ammonia produced than conventional routes" (2020 baseline) |
| 2030+ | elec price trajectory declines (CPS $0.067→NZS $0.055/kWh), re_price trajectory declines faster | not a single trajectory given — CEEW is a cross-sectional cost study, not a time-series projection | not projected forward by CEEW | IEA SDS: electrolyser CAPEX projected to fall from USD 1,477/kWe (2020) toward USD 405-559/kWe by 2030 in least-cost VRE-site analysis |

**Key gap:** CEEW's central analytical product — the incremental-blending-ratio cost table (Tables ES1/ES2,
§4.3-4.4) — has **no structural equivalent** in the model. CEEW computes, for a defined grid of
(green-ammonia LCOA, grey-ammonia cost, natural-gas price, blend %), the *incremental cost of blending X%
green ammonia into an existing grey-ammonia plant* — explicitly a partial-substitution mechanism, not a
full-route-replacement decision. CEEW further shows that below a 16-30% blend threshold, no external CO₂
procurement is needed for urea (existing reformer CO₂ output suffices), materially changing the cost curve
at low blend ratios. The model's `Green-H2` route is a wholly separate capacity class that competes
route-for-route against `NG-SMR`; it cannot represent "retrofit an existing NG-SMR plant to blend 10% green
ammonia" as a distinct, lower-cost intermediate option. This is the strongest-evidenced gap identified in
this phase (CEEW's entire 38-page report is built around this blending-ratio framework) — see INT-01.

### 6.3 Blue Ammonia / CCUS Treatment

| Source | Blue ammonia / CCUS in fertiliser | Capture rate | Cost | Timing |
|---|---|---|---|---|
| Model (NG-SMR-CCS route) | Present; process-CO₂-only capture | 90% of *process* CO₂ (1.65 t/t); combustion CO₂ (0.25 t/t) uncaptured → residual ≈0.42-0.47 tCO₂/t NH₃ | CAPEX $780/t NH₃/yr (vs $650 NG-SMR, a 20% premium) | Start 2028, `max_ramp_mt_yr: 1.2` |
| IEA 2021 | Present; BAT-level SMR+CCS captures both concentrated (process) and dilute (combustion flue-gas) streams | ~90% of combined process+combustion CO₂ (achievable at current amine-capture economics; up to ~99% with further investment) → 0.1 tCO₂/t NH₃ BAT residual | CAPEX premium for SMR+CCS retrofit roughly 10-25% over unabated SMR in typical energy-price contexts; CCS becomes cost-competitive with unabated NG-SMR at a CO₂ price ≈$30/tCO₂ | Commercially proven (process-stream capture already operating at several fertiliser plants for EOR); full-stream (dilute+concentrated) capture less common today |
| CEEW 2024 | Not analysed — CEEW's scope is specifically green ammonia; blue ammonia/CCUS economics are outside its stated analytical boundary | — | — | — |

**Finding:** This is **not a gap in existence** — the model already represents a blue-ammonia route with a
CAPEX premium roughly consistent with IEA's 10-25% range. The one structural difference worth noting (not
escalated to an intervention, given the model's existing capture-only-of-process-stream design is a
defensible simplification matching how most real-world fertiliser CCS retrofits actually operate today) is
that the model's residual emissions (≈0.42-0.47 tCO₂/t) sit well above IEA's BAT full-capture residual (0.1
tCO₂/t), because the model does not capture the combustion/fuel-firing CO₂ stream — exactly the same
concentrated-vs-dilute-stream distinction IEA documents at length for the steel/cement/fertiliser sectors
generally.

### 6.4 Carbon Pricing / CCTS Coverage

| Year | Model CPS | Model NZS | CEEW's stated CCTS status for fertiliser | IEA |
|---|---|---|---|---|
| 2024 | $5/tCO₂ | $5/tCO₂ | Not covered — CEEW §6.3 recommends the government "include the fertiliser sector in the Indian Carbon Market" as a forward-looking policy recommendation, implying current non-inclusion | Not India-specific; globally notes several countries (EU, Korea, China, Canada) have carbon pricing that *does* cover ammonia production, but gives no India fertiliser-CCTS figure |
| 2030 | $15/tCO₂ | $30/tCO₂ | Not projected | Not projected for India specifically |
| 2070 | $110/tCO₂ | $185/tCO₂ | Not projected | Not projected |

**Key gap (weaker evidence than steel/cement's equivalent finding):** Unlike steel (LSE Grantham-sourced
CCTS Phase-1 price) and cement (NITI 2026 Roadmap's explicit 3.62%-intensity-reduction CCTS target), neither
source reviewed in this phase gives an India-specific carbon-price or intensity-target figure for the
fertiliser sector under CCTS, because — per CEEW's own recommendation — fertiliser does not appear to be
CCTS-covered as of these sources' publication dates (CEEW Sept 2024; CCTS notification for steel dates to
2023/2025 per the steel research note, and CEEW's own recommendation implies fertiliser was not similarly
notified). This means the model's CPS/NZS carbon-price trajectories ($5-110/tCO₂, $5-185/tCO₂) are not
simply "optimistic relative to an enacted scheme" the way steel's was found to be — for fertiliser there may
currently be **no enacted scheme at all** to compare against. This is flagged as a genuinely weaker-evidenced
candidate (INT-05) than the equivalent steel/cement findings, consistent with the methodology's requirement
to be honest about evidence strength rather than invent a comparison that is not there.

### 6.5 CO₂ Accounting Treatment: Urea Sequestration Credit

| Source | Treatment of CO₂ consumed in urea synthesis | Net effect on reported intensity |
|---|---|---|
| Model (`fertiliser_backend_v3.py`, current) | Explicitly **no credit** — `route_net_co2()` returns the gross production-phase CO₂ with no urea offset, on the stated rationale that urea-embedded CO₂ returns to atmosphere within weeks-to-months via soil hydrolysis, making it a "100% return flow, not a sink" on decadal timescales | Model's reported "net" CO₂ intensity = gross production-phase intensity (no urea credit subtracted) |
| NITI Vol.4 (REF-004, as extracted this session) | Explicit credit applied: "Considering this sink of CO₂ during the urea production process, the average emission intensity of fertiliser production is estimated at around ~0.56 t CO₂/t of fertiliser production" — crediting 0.73 tCO₂/t urea | Vol.4's own *reported* 2025 figure (0.56 tCO₂/t fertiliser) is NET of the urea credit |
| CEEW 2024 | Entire §5 ("The emissions mitigation potential of green ammonia") is framed around the possibility that "fertiliser production in India has the potential to become a net-negative emissions industry with a switch to 100 per cent green ammonia," explicitly because green-ammonia-derived urea "absorb[s] external CO₂ captured from other industrial emissions" | CEEW's headline "net-negative industry" framing depends on counting captured/sequestered CO₂ as a credit |
| IEA 2021 | Tracks urea's CO₂ as "indirect CO₂ emissions... released downstream during the application of carbon-containing nitrogen fertilisers" (Scope-2/3-style indirect category), explicitly included in IEA's own core analytical scope precisely because "all of the CO₂ used to make urea... is sourced indirectly from the fuels used as feedstocks" — i.e., IEA agrees the CO₂ is released, but tracks it as a *separate, counted* indirect-emissions category rather than omitting it or crediting it against production-phase emissions | IEA's reported production-phase CO₂ intensities (e.g., BAT SMR 1.8 tCO₂/t) are GROSS, with the urea release tracked and added back as a distinct "indirect CO₂ (urea hydrolysis)" line item (Fig 2.1 methodology box), not subtracted and not ignored |

**Finding:** All three external treatments differ from the model's current treatment, and they also differ
from *each other*: Vol.4 nets the credit directly into production-phase intensity; CEEW treats *external,
genuinely captured* CO₂ as creditable (not all urea's embedded CO₂, only the incremental green-ammonia-blend
portion sourced from captured streams); IEA tracks the released CO₂ as a separately-reported indirect-emissions
line rather than crediting or ignoring it. The model's current "no credit, no separate indirect-CO₂ line"
choice is a third, different methodological stance, defensible on its own terms (full accounting over
decadal timescales) but not matching any of the three external framings, and specifically not matching the
basis of its own `vol4_reference` comparison block (§2.3). This is documented here as a cross-reference
finding, not escalated to a new intervention — the existing `GAP-REAL-002` disposition (human review) already
covers the underlying `vol4_reference`-vs-Vol.4-text mismatch this extends.

### 6.6 Electrolyser / Green-Hydrogen Supply-Side Scale-Up

| Year | Model Green-H2 capacity mechanism | IEA SDS global electrolyser build-out | IEA SDS India-specific electrolysis role |
|---|---|---|---|
| 2024-2030 | `max_ramp_mt_yr: 1.5` (flat, ungrounded in any GW/renewable-capacity trajectory) | Reaching 110+ GW of electrolyser capacity globally by 2050 (SDS); requires installing roughly ten 30 MW electrolysers per month on average across all sectors, not fertiliser-specific | India "accounts for 25% of global electrolysis-based [ammonia] capacity by 2050 ... same share as China" — explicit India ammonia-sector electrolyser build-out figure (~30 GW implied over the horizon), driven by India's strong solar/wind resource and relatively high (USD 7-8/MMBtu) import-LNG prices making NG-based routes comparatively less attractive than in the US |
| 2050 | Same flat `max_ramp_mt_yr: 1.5` limit (no scenario differentiation) | — | — |

**Key gap:** This directly answers the task's explicit question — the fertiliser model does **not** share
steel's `h2_supply_cap` mechanism (a dedicated, scenario-differentiated, year-indexed H₂-supply ceiling).
Green-H2's only constraint is a flat, scenario-identical `max_ramp_mt_yr: 1.5` build-rate limit applied
uniformly to every route in the config (it is not even a Green-H2-specific design choice; it is the generic
new-capacity-build-rate field every route carries). IEA gives a genuine, quantified, India-specific
electrolyser/renewable-capacity build-out trajectory for the fertiliser sector that the model does not
represent at all — see INT-03.

---

## 7. Gap Analysis

### 7.1 Gap Candidates — Validated Through Comparison Chain

| Gap_ID | Parameter | Gap type | Key difference | Model treatment | Disposition |
|---|---|---|---|---|---|
| GAP-FERT-001 | Incremental green-ammonia blending mechanism | Structural/mechanism gap | CEEW's entire framework is blend-ratio-based (5/10/25/50/100% partial substitution into existing grey capacity, with a 16-30% no-external-CO₂ threshold); model only offers discrete, all-or-nothing route switching between `NG-SMR` and `Green-H2` | No blending mechanism exists in the LP | **INT-01** |
| GAP-FERT-002 | Existing feedstock mix (NG-SMR vs Coal-Gasif) | Calibration discrepancy (two-source-corroborated) | IEA: ">90% natural gas-based" for India, remainder oil; CEEW: "all... currently is grey ammonia... natural gas" (no coal mentioned); model: 66% NG-SMR / 34% Coal-Gasif of 2024 existing capacity | `routes.NG-SMR.existing_mt_nh3` / `routes.Coal-Gasif.existing_mt_nh3` hardcoded in config, PROJECT_PROPOSAL-adjacent sourcing ("~60%"/"~38% of India urea capacity" estimates in config comments, not directly from either reviewed source) | **INT-02** (sensitivity, not a decarbonisation lever) |
| GAP-FERT-003 | Electrolyser/renewable-capacity scale-up constraint for Green-H2 | Scenario gap (parameter unexplored / mechanism absent) | IEA: explicit India-specific electrolysis-share trajectory (25% of global ammonia-electrolysis capacity by 2050 in SDS); model: flat, scenario-identical `max_ramp_mt_yr: 1.5`, no `h2_supply_cap`-equivalent key | No dedicated H₂-supply/electrolyser-GW constraint exists | **INT-03** |
| GAP-FERT-004 | Urea-vs-non-urea subsidy pass-through asymmetry | Policy-mechanism absence | CEEW quantifies (Table 7) that a 10% green blend at $700/t raises the urea-subsidy bill 3-14% but the non-urea NBS-subsidy bill <6% (sometimes negative); explicitly attributes this to urea's price-control/cost-plus mechanism vs non-urea's market-priced NBS mechanism | No subsidy, price-control, or cost-pass-through mechanism of any kind exists in the model; only a generic Green-H2/Biomass-Reform `pli_usd_per_t_nh3`/`green_premium_usd_per_t_nh3` exists | **INT-04** |
| GAP-FERT-005 | Carbon price / CCTS coverage for fertiliser | Methodological (mechanism may not exist yet) | CEEW recommends (§6.3) *future* inclusion of fertiliser in the Indian Carbon Market, implying current non-coverage; no India-specific carbon-price or intensity-target figure found in either source for fertiliser | Model applies an absolute CPS/NZS `carbon_price` ($5→$110 / $5→$185/tCO₂) with no fertiliser-specific external anchor | **INT-05** (weaker evidence than steel's/cement's equivalent finding — flagged honestly) |
| — | CO₂ accounting basis (urea sequestration credit) | Methodological/accounting divergence | Three different external treatments (Vol.4 nets credit into production intensity; CEEW credits only externally-captured CO₂; IEA tracks release as a separate indirect line); model applies no credit and no separate indirect line | Confirmed, not new — extends pre-existing `GAP-REAL-002` | Not escalated; documented in §6.5 for the record |

### 7.2 Non-Gaps (Model Already Covers)

| Parameter | Initial hypothesis | Verdict | Reason |
|---|---|---|---|
| Blue ammonia / CCUS existence | Thought CCUS might be entirely absent (as steel found pre-INT-03) | **NOT A GAP** | `NG-SMR-CCS` route already exists with a 90%-of-process-CO₂ capture rate and a CAPEX premium (20% over unabated SMR) broadly consistent with IEA's 10-25% CCS-premium range |
| Grey ammonia route existence (NG + coal) | n/a | **NOT A GAP** | Both NG-SMR and Coal-Gasif routes exist with India-calibrated CAPEX, fuel intensities, and CO₂ factors sourced to IEA 2022/China reference data |
| Biomass route existence | Thought biomass-to-ammonia might be entirely unmodelled | **NOT A GAP** | `Biomass-Reform` route exists with a supply cap (`biomass_supply` block, 10% of total biomass availability reserved for fertiliser) — notably more developed than either reviewed source, since IEA explicitly rates biomass-gasification-to-ammonia at TRL 5 ("not yet deployed at scale for ammonia production... projected costs appear to be very large") and deploys zero biomass-based ammonia capacity even in its own Sustainable Development Scenario |
| Green hydrogen stoichiometry / H₂-per-tonne-NH₃ constant | Thought this might be a simple unit-conversion detail not worth checking | **FLAGGED (not a literature gap, an internal consistency issue)** | The YAML config (`fertiliser_config.yaml` lines 32-36) documents, then "corrects," the H₂ stoichiometric constant to **353.0** kg H₂/t NH₃ — but the live Python backend (`fertiliser_backend_v3.py` line 58) hardcodes **176.5** kg H₂/t NH₃ with an explicit in-code comment explaining that 353 was the earlier, erroneous, doubled value (dividing by MW(NH₃)=17 instead of 2×MW(NH₃)=34). The YAML comment and the Python constant now disagree with each other. This is a code/config consistency issue, not a literature-sourced gap, and is noted here only for completeness — no action is proposed as part of this research-note task |

---

## 8. Intervention Shortlist

Five candidates, ranked by evidence strength and model feasibility.

---

### INT-01: Incremental Green-Ammonia Blending Ratio Mechanism

**Hypothesis:** CEEW's central analytical contribution is a blending-ratio framework — the incremental cost
of blending X% green ammonia into *existing* grey-ammonia (urea and non-urea) production, as opposed to
building wholly new green-ammonia capacity. The model has no mechanism to represent this: `Green-H2` is a
separate capacity class competing route-for-route against `NG-SMR`/`Coal-Gasif`, so the LP can never choose
"retrofit 10% of existing NG-SMR output to green ammonia" — only "build more Green-H2 capacity" or "don't."
This is the strongest-evidenced, most India-calibrated, most clearly absent-from-the-model gap in this phase.

**Evidence:**
- CEEW Tables ES1/ES2 (Table 3/5 in-body): full cost grid across green-ammonia blend % (5/10/25/50/100%),
  levelised green-ammonia cost (USD 500-1,100/t), grey-ammonia cost (USD 200-600/t for urea; USD 200-600/t
  for non-urea), and natural-gas price (USD 6-15/MMBtu for urea).
- CEEW's central reference case: 10% blend at USD 700/t green ammonia, USD 9/MMBtu gas → INR 6,286 crore
  (~USD 785 million) incremental cost, +17% ammonia cost, for urea.
- Non-urea equivalent: 10% blend at USD 700/t green vs USD 400/t grey → INR 684 crore (~USD 85 million),
  +8% cost — materially cheaper than urea's equivalent blend, because non-urea blending needs no external
  CO₂ procurement.
- Blending threshold without external CO₂ procurement: 16-30% (CEEW Annexure 2), below which existing
  reformer CO₂ output from the un-substituted grey-ammonia stream suffices for urea synthesis.
- CEEW explicitly recommends (§6.1) "a progressive blending mandate for green ammonia, such that it reaches
  100 per cent by 2030 *only for non-urea fertilisers*" — i.e., the policy recommendation itself is
  blend-ratio-structured, not a route-switch mandate.

**Quantitative scenario (illustrative blend-ratio ramps, by analogy to CEEW's central cases):**

| Variant | Urea blend % 2030 | Urea blend % 2050 | Non-urea blend % 2030 | Non-urea blend % 2050 | Rationale |
|---|---|---|---|---|---|
| Blend_Model_Baseline (=current, route-switch only) | n/a (binary route choice) | n/a | n/a | n/a | Existing behaviour |
| Blend_CEEW_NonUrea_Priority | 5% | 25% | 50% | 100% | Mirrors CEEW's §6.1 recommendation (non-urea blending prioritised, reaching 100% by 2030-ish) |
| Blend_CEEW_Conservative | 5% | 15% | 20% | 60% | Lower-ambition case reflecting the 16-30% no-external-CO₂ threshold as a near-term ceiling for urea |

**Model parameter mapping:** No existing override key supports this. **Model extension required**: the LP's
`_ACT`/`_CAP` variable structure would need a new blended-production variable (or a reformulation of
`NG-SMR`'s activity variable to allow a green-ammonia-sourced fraction with its own cost/CO₂ coefficients,
analogous to how cement's `alt_fuel_fraction` gap (INT-01 in the cement research note) was scoped as needing
a time-varying, scenario-keyed fraction applied within an existing route rather than a separate capacity
class). A CO₂-feedstock-procurement cost term (CEEW's USD 65/t base-case / USD 20-25/t aggressive-case
capture-and-transport cost) would also need to be added for the urea-blending case specifically, since
non-urea blending requires none.
**Novelty:** First representation of India's actual stated blending-mandate policy mechanism (as distinct
from a generic least-cost route-switching decision) in the fertiliser model.

---

### INT-02: Existing Feedstock-Mix (NG-SMR vs Coal-Gasif) Recalibration Sensitivity

**Hypothesis:** The model's 2024 baseline allocates 34% of existing ammonia capacity (6.5 of 19.1 Mt NH₃) to
coal gasification. Both external sources describe India's existing fleet as overwhelmingly, if not entirely,
natural-gas-based. Testing a recalibrated baseline — with the Coal-Gasif share reduced or eliminated and the
difference reallocated to NG-SMR — tests how sensitive the model's near-term route-mix and CO₂ trajectory
results are to this single baseline assumption, without asserting which figure (model's 34% vs sources'
~0-10%) is correct.

**Evidence:**
- IEA 2021, "India" sub-section (Ch.2, regional technology-trend discussion): "Existing ammonia production
  capacity in India is more than 90% natural gas-based, with the remaining share provided by comparatively
  less efficient oil-based production facilities" — oil, not coal, named as the residual.
- CEEW 2024, Introduction: "All the ammonia produced and used in India currently is grey ammonia, derived
  from reforming natural gas" — no coal mentioned anywhere in the 38-page report.
- The model's own config comments for the two routes' `existing_mt_nh3` fields cite rough estimates ("~60%
  of India urea capacity" for NG-SMR, "~38% of India urea capacity" for Coal-Gasif) without citing either of
  the two sources reviewed in this phase, or any other source — these appear to be internally-derived
  estimates, not externally sourced figures.

**Quantitative scenario:**

| Variant | NG-SMR existing (Mt NH₃) | Coal-Gasif existing (Mt NH₃) | Rationale |
|---|---|---|---|
| Feedstock_Model_Baseline (=current) | 12.6 | 6.5 | Existing config |
| Feedstock_IEA_CEEW_Aligned | 19.1 | 0.0 | Reallocates all existing capacity to NG-SMR, per both sources' "essentially all gas-based" framing |
| Feedstock_Partial_Coal | 17.2 | 1.9 (10%) | Conservative middle case allowing for some genuine coal-gasification capacity (e.g., legacy Talcher/Ramagundam-style plants) that neither source's level of detail would necessarily capture |

**Model parameter mapping:** `routes.NG-SMR.existing_mt_nh3`, `routes.Coal-Gasif.existing_mt_nh3` (existing
config fields, no code change needed — config-only edit, lowest-risk candidate of the five).
**Pre-implementation check:** Before changing the config, a human-review step should attempt to locate the
actual MoChemicals/FAI-published plant-level feedstock breakdown for India's ammonia fleet (neither source
reviewed in this phase gives a plant-by-plant breakdown; both state only an aggregate "overwhelmingly NG"
characterisation), since this determines whether INT-02 should be implemented as a baseline correction or
left as a documented sensitivity only.
**Novelty:** Not a decarbonisation lever — a calibration-accuracy sensitivity, analogous in disposition to
cement's INT-05 (demand-trajectory sensitivity) and steel's scrap-mechanism verification step.

---

### INT-03: Electrolyser/Green-Hydrogen Supply-Scale-Up Constraint for Green-H2

**Hypothesis:** The model's `Green-H2` route has no dedicated supply-side constraint analogous to steel's
`h2_supply_cap` — only the generic, scenario-identical `max_ramp_mt_yr: 1.5` new-capacity-build-rate ceiling
applied to every route in the config. IEA gives an explicit, India-specific electrolyser/renewable-capacity
build-out trajectory for ammonia production that the model does not represent. Adding a dedicated,
scenario-differentiated, GW-linked (or NGHM-target-linked) supply ceiling tests whether the model's current
unconstrained Green-H2 ramp materially overstates how quickly green ammonia could actually scale, given
real-world electrolyser-manufacturing and renewable-power build-out rates.

**Evidence:**
- IEA 2021: India "accounts for 25% of global electrolysis-based [ammonia] capacity by 2050" in the
  Sustainable Development Scenario — the same share as China, in a domestic ammonia market of comparable
  size by 2050 — implying roughly 25-30 GW of dedicated electrolyser capacity for India's ammonia sector by
  2050 (consistent with the IEA's global SDS figure of 110+ GW electrolyser capacity across the whole
  ammonia sector).
- IEA explicitly attributes India's relatively large electrolysis role to (a) strong, rapidly-declining-cost
  solar/wind resource and (b) comparatively high imported-LNG prices (USD 7-8/MMBtu in recent years) making
  continued NG-based capacity expansion less attractive than in low-gas-price regions like the US.
- The model's `Green-H2.max_ramp_mt_yr: 1.5` is a flat ceiling with no year-by-year ramp profile and no
  distinction between CPS and NZS (unlike, e.g., `NG-SMR-CCS` which at least has a distinct start year).
- CEEW separately underscores (§6.2) that electrolyser/capital cost reduction is "the most prominent factor"
  in bringing down green-ammonia's levelised cost, reinforcing that supply-side capacity (and its financing
  cost) — not just feedstock-price competitiveness — is the binding constraint CEEW itself identifies.

**Quantitative scenario:**

| Variant | Green-H2 cumulative capacity ceiling, 2050 | Rationale |
|---|---|---|
| H2Supply_Model_Baseline (=current) | Unconstrained beyond flat `max_ramp_mt_yr: 1.5`/yr (→ up to ~37 Mt NH₃ cumulative by 2050 if fully exercised, which exceeds the model's own total demand) | Existing behaviour |
| H2Supply_IEA_SDS_Aligned | Capacity ceiling tied to a ramp consistent with IEA's implied ~25-30 GW India electrolyser trajectory, translated to Mt NH₃/yr via the config's existing `elec_kwh_per_t_nh3: 10500` conversion factor | IEA India-specific SDS electrolysis-share figure |

**Model parameter mapping:** Would require a new, year-indexed, scenario-keyed supply-ceiling field (e.g.,
`h2_supply_cap_mt_nh3` or an electrolyser-GW-denominated equivalent converted via the existing
`elec_kwh_per_t_nh3` factor), read alongside the existing `max_ramp_mt_yr` logic in the capacity-accumulation
constraint block of `build_lp` — directly analogous to steel's `h2_supply_cap` key (confirmed present in
steel's `ALLOWED_OVERRIDE_KEYS` per the steel research note, §2) but currently absent from fertiliser.
**Novelty:** First representation, in the fertiliser model, of a renewable/electrolyser infrastructure
build-out constraint distinct from a flat capacity-build-rate ceiling — directly transferable intervention
pattern from steel, and the task's own explicit research question.

---

### INT-04: Urea-vs-Non-Urea Subsidy Pass-Through Asymmetry

**Hypothesis:** India's urea subsidy (cost-plus reimbursement against a government-controlled farmgate
price) and non-urea NBS subsidy (fixed per-nutrient-kg rate against a market-determined price) create
structurally different fiscal exposure to a green-ammonia cost premium. CEEW quantifies this asymmetry in
detail; the model represents neither mechanism, nor the asymmetry between them, at all.

**Evidence:**
- CEEW Table 7: at a 10% green-ammonia blend (USD 700/t), the incremental cost as a percentage of the urea
  subsidy ranges 2.8-14.1% across FY2019-20 to FY2022-23 (varying with that year's grey-ammonia cost), while
  the equivalent figure for non-urea NBS subsidy ranges from 6.1% down to **-1.01%** (i.e., a net subsidy
  saving) in FY2022-23, when grey-ammonia costs spiked due to geopolitical disruption.
- CEEW explicitly attributes this asymmetry to structural differences: "Urea is a price-controlled product
  for farmers... The subsidy on urea is paid to fertiliser companies based on the differences between the
  market price set by the government and the cost of production... Non-urea fertilisers, however, are not
  price-controlled. They garner subsidies based on the nutrient content."
- CEEW's own policy recommendation (§6.1) is explicitly shaped by this asymmetry: prioritise green-ammonia
  blending in non-urea fertilisers first, precisely because the fiscal/subsidy exposure is lower and the
  technical blending challenge (no external CO₂ needed) is simpler.
- The whole-fertiliser-sector subsidy context is large and India-distinctive: INR 2,51,340 crore (~USD 31
  billion) total fertiliser subsidy in FY2022-23 (urea INR 1,65,217 crore / ~USD 20 billion; non-urea NBS
  INR 86,122 crore / ~USD 10.5 billion) — the second-largest subsidy category in the Indian budget, per CEEW.

**Quantitative scenario (illustrative, not yet model-feasible without an extension):**

| Variant | Urea cost-pass-through to subsidy | Non-urea cost-pass-through to subsidy | Rationale |
|---|---|---|---|
| Subsidy_Model_Baseline (=current) | n/a — no subsidy mechanism; green-premium cost falls entirely on the LP's own objective function | n/a | Existing behaviour |
| Subsidy_CEEW_Asymmetric | 100% of blend-driven incremental cost absorbed by subsidy (farmgate price fixed) | 0% absorbed by subsidy (market-priced; cost passes to buyer) | Mirrors CEEW's structural description of the two mechanisms |

**Model parameter mapping:** No existing override key. **Model extension required**: would need a new
policy-accounting layer — likely a reporting-side computation (subsidy-bill impact, computed post-hoc from
the LP's blend/route-mix results against a government-set urea farmgate price and historical NBS rates)
rather than a constraint that changes the LP's own cost-minimisation logic, since the subsidy mechanism in
reality shields the *producer's* decision calculus (producers are reimbursed regardless of the route chosen
for urea) — meaning a fully faithful implementation might need to change which cost terms enter the LP's
objective for urea-destined production versus non-urea-destined production. This is a more involved
structural change than INT-01/INT-03 and is correspondingly placed later in the implementation order (§12).
**Novelty:** First representation of India's fertiliser-subsidy fiscal mechanism in any ITL sector model;
directly addresses the task's explicit framing of this as "a genuinely distinctive policy feature worth
capturing."

---

### INT-05: Near-Zero / No-CCTS-Coverage Carbon-Price Sensitivity (Weaker Evidence — Flagged Honestly)

**Hypothesis:** Unlike steel and cement, for which this research programme's prior phases found explicit,
sourced CCTS price/intensity-target figures, neither source reviewed in this phase gives an India-specific
carbon-price or intensity-target figure for fertiliser under CCTS. CEEW's own §6.3 policy recommendation
("Include the fertiliser sector in the Indian Carbon Market") reads as a forward-looking ask, implying
current non-coverage. Testing a near-zero carbon-price sensitivity for fertiliser (reflecting the apparent
absence of an enacted carbon-pricing mechanism specific to this sector, as of the sources reviewed) would
test how much of the model's CPS/NZS route-mix evolution is actually being driven by the carbon-price
trajectory assumption versus by fuel-price and CAPEX trends alone.

**Evidence:**
- CEEW §6.3: "The inclusion of this sector in the Indian Carbon Market being developed by the Bureau of
  Energy Efficiency (BEE) will allow fertiliser companies to generate revenue by selling carbon credits...
  To prepare the sector to leverage carbon markets in such a scenario, we recommend that the government
  define a monitoring, reporting, verification, and certification framework in addition to the institutional
  measures the Carbon Credit Trading Scheme (CCTS) will bring in" — phrased throughout as a recommendation
  for future action, not a description of an existing, enacted mechanism.
- No carbon-price or intensity-target figure for fertiliser was found anywhere in IEA 2021 (a global
  roadmap with no India fertiliser-CCTS content, since CCTS postdates this report by two years) or in CEEW
  2024 (which recommends inclusion rather than describing existing coverage).
- **Explicitly weaker than steel's and cement's equivalent findings**: steel had an LSE Grantham-sourced
  Phase-1 CCTS credit-price range (INR 400-900/tCO₂e); cement had NITI 2026 Roadmap's explicit 3.62%
  intensity-reduction target and 186-entity coverage figure. Neither equivalent figure exists for fertiliser
  in the sources available to this research phase.

**Quantitative scenario (price assumption deliberately left unspecified, per the honesty requirement above):**

| Variant | Carbon price 2026-2070 | Rationale |
|---|---|---|
| CarbonPrice_Model_Baseline (=current CPS/NZS) | $5→$110 (CPS) / $5→$185 (NZS) per tCO₂ | Existing behaviour |
| CarbonPrice_No_CCTS_Coverage | $0 throughout (or a nominal placeholder, explicitly flagged as unevidenced if used) | Reflects the apparent absence of an enacted fertiliser-specific carbon-pricing mechanism in the sources reviewed |

**Model parameter mapping:** `carbon_price` (existing key).
**Pre-implementation check:** Before implementing, a search for whether CCTS (or any successor scheme) has
in fact been extended to cover fertiliser plants since CEEW's September 2024 publication date should be
conducted — this research phase's scope was limited to the two assigned source PDFs and did not include new
web research into fertiliser-sector CCTS notifications, unlike the steel research phase's separate
secondary-source web-research step (§3.2 in the steel note). This gap in this phase's own evidence base is
noted explicitly rather than papered over.
**Novelty:** Weaker-evidenced parallel to steel's/cement's strongest finding; included for completeness and
cross-sector consistency, with its evidentiary limitation stated plainly rather than silently adopted.

---

## 9. Rejected Candidates

| Candidate | Reason for rejection |
|---|---|
| Ammonium sulphate / ammonium phosphate as urea alternatives (nitrogen-delivery pathway diversification) | CEEW mentions this only as a forward-looking research recommendation (§6.4: "investigate pathways to utilise green ammonia in nitrogen delivery to crops... through research before incorporating them into policy actions"), explicitly not yet a quantified, India-calibrated scenario — rejected as off-pathway for this phase, consistent with the steel precedent's treatment of coal gasification for H₂ and cement's treatment of kiln electrification |
| Pilot-project proof-of-concept blending in urea production (technical feasibility, e.g., turn-down ratio effects on reformer efficiency) | CEEW explicitly frames this as requiring "a pilot project to demonstrate proof of concept" before the technical parameters (CO₂/steam/ammonia availability, acceptable turn-down ranges) are even known — not a quantified lever ready for model representation |
| Nano-urea as a demand-reduction lever | Mentioned in Vol.4/NITI context (per the pre-existing repository extraction) and briefly by IEA-adjacent literature on nutrient-use efficiency, but neither of the two sources reviewed in this phase gives a quantified India-specific nano-urea substitution trajectory; IEA's own nitrogen-use-efficiency discussion is global, not India-specific at the granularity needed |
| Methane pyrolysis route for ammonia | IEA discusses this at length (TRL 7, first commercial unit expected 2023-24 in the US) as a *global* near-zero-emission pathway, but gives no India-specific project, cost, or deployment-share figure; CEEW does not mention it at all. Rejected as insufficiently India-calibrated for this phase, though it may merit inclusion in a future global-technology-landscape-focused research pass |
| Ammonia as an energy carrier / maritime fuel / power-sector co-firing | Explicitly outside IEA's own core analytical scope for this report (Box 1.1/2.2) and entirely absent from CEEW, which focuses solely on fertiliser-sector ammonia use. Consistent with the task's scope (fertiliser-sector decarbonisation, not ammonia-as-fuel), this is rejected as off-pathway |
| N₂O (nitrous oxide) abatement from downstream fertiliser application | IEA documents this in detail (Ch.1, "Non-CO₂ environmental impacts") as a materially larger (in CO₂-equivalent terms) emissions source than ammonia-production CO₂ itself, but it is a use-phase, not production-phase, lever and falls outside the model's stated scope (production-side LP, not an agricultural-application model). Noted for completeness but rejected as outside the fertiliser *production* model's boundary |

---

## 10. Files Created / Modified

| File | Type | Status | Notes |
|---|---|---|---|
| `sector-backends/research/fertiliser_sector_research.md` | New file | CREATED | This document |
| `reference_data_workflow/source_register.xlsx` (REF-013, REF-014 rows) | Existing workbook | **PENDING UPDATE** | `Content_Review_Status` should move from "Not reviewed" to "Reviewed," with page ranges noted in this document (§3.1); both rows already pre-registered by a prior session, no new source rows needed |
| `reference_data_workflow/scenario_register.xlsx` (SC-AMON-001, SC-AMON-002 rows) | Existing workbook | **PENDING UPDATE** | `Extraction_Status` should move from "Not started" to populated, using §4.2/§5-§6 of this document; 3 new rows needed for SC-AMON-003 (NZE), SC-CEEW-001/002 (CEEW base/aggressive blending cases) |
| `reference_data_workflow/data_extraction.xlsx` | Existing workbook | **PENDING POPULATION** | ~35-40 new `quant_observations` rows available from §5-§6 of this document, each tagged REF-013 or REF-014; existing fertiliser rows (`QO-REAL-046` through `QO-REAL-055`) are all REF-004-attributed, so no duplication |
| `reference_data_workflow/assumption_comparison.xlsx` | Existing workbook | **PENDING POPULATION** | One row per §6.1-§6.6 comparison-table entry |
| `reference_data_workflow/gap_register.xlsx` | Existing workbook | **PENDING POPULATION** | 5 new rows (GAP-FERT-001 through -005, §7.1); the CO₂-accounting finding in §6.5 should be added as a note cross-referencing the pre-existing `GAP-REAL-002`, not as a new gap row |
| `reference_data_workflow/research_matrix.xlsx` | Existing workbook | **PENDING POPULATION** | One row per intervention candidate (§8), referencing the Gap_IDs |
| No production model code modified | — | CONFIRMED | `sector-backends/fertiliser_backend_v3.py` and `fertiliser_config.yaml` were read but not edited, per task instructions |

---

## 11. Workbook Population Plan (for a future session — not performed now)

1. `source_register.xlsx` — update REF-013/REF-014 review status; no new source rows needed (both were
   already pre-registered).
2. `scenario_register.xlsx` — populate SC-AMON-001/002 (already-registered placeholders) and add
   SC-AMON-003 (NZE), SC-CEEW-001/002 (CEEW base-case/aggressive-case blending economics).
3. `data_extraction.xlsx` — add `quant_observations` for every numbered figure in §5-§6 above (feedstock
   mix shares, LCOA ranges, grey-ammonia cost ranges, blending-cost-grid anchor values, electrolyser-GW
   figures, subsidy-impact percentages), each tagged REF-013 or REF-014 (and Scenario_ID where applicable),
   keeping assumptions and reported results in separate rows per the existing sheet schema.
4. `assumption_comparison.xlsx` — one row per cross-reference table entry in §6.
5. `gap_register.xlsx` — GAP-FERT-001 through GAP-FERT-005; cross-reference the CO₂-accounting basis
   finding (§6.5) to the pre-existing `GAP-REAL-002` rather than duplicating it.
6. `research_matrix.xlsx` — one row per intervention candidate (§8), referencing the Gap_IDs.
7. Run the existing validator (`reference_data_workflow/scripts/validate_workbook.py`, if present, per the
   steel/cement precedent) — target 0 errors.

---

## 12. Next Steps

### Pre-implementation checks (before any model work):
1. **Resolve the existing-feedstock-mix discrepancy (GAP-FERT-002)** — ideally by locating a
   plant-level or MoChemicals/FAI-published aggregate source for India's ammonia fleet's actual
   NG-vs-coal-gasification split, since neither source reviewed in this phase gives that level of detail
   and a config change should not be made on the strength of two high-level characterisations alone. This
   is a human-review item, not resolved by this research phase.
2. **Verify fertiliser-sector CCTS coverage status** (INT-05's pre-implementation check) — confirm via a
   web/document search outside this phase's two-PDF scope whether CCTS or a successor scheme has been
   extended to fertiliser plants since CEEW's September 2024 publication, before deciding whether INT-05 is
   even a meaningful scenario to build.
3. **Confirm the YAML/Python H₂-stoichiometry constant inconsistency** noted in §7.2 — not a literature gap,
   but worth a short code-hygiene fix in a future session (update the YAML comment/constant to match the
   corrected 176.5 kg H₂/t NH₃ value the Python backend actually uses) to prevent future confusion; out of
   scope for this research-note task.

### Model implementation candidates (after workbook population + verification), ranked by risk:
4. **INT-02 (feedstock-mix sensitivity)** — lowest risk: config-only edit to two `existing_mt_nh3` values,
   no code change, pending the pre-implementation check above.
5. **INT-05 (near-zero carbon price sensitivity)** — low risk: uses the existing `carbon_price` override
   key, no code change, but pending the CCTS-coverage verification check above.
6. **INT-03 (electrolyser/H₂-supply constraint)** — moderate risk: needs a new, year-indexed, scenario-keyed
   config field and a small `build_lp` change to read it as an additional capacity ceiling, directly
   analogous to the already-implemented steel `h2_supply_cap` mechanism (lowest-risk model-extension
   candidate of the three requiring code changes, since a working precedent already exists in this
   codebase).
7. **INT-01 (blending-ratio mechanism)** — higher risk: needs a genuine LP-structure change (either a new
   blended-production variable or a reformulation of existing route activity variables to carry a
   green-fraction sub-component), plus a CO₂-feedstock-procurement cost term for the urea case specifically.
8. **INT-04 (subsidy pass-through asymmetry)** — highest risk / most involved: needs a new
   policy-accounting layer and potentially changes to which cost terms enter the LP's objective
   differently for urea-destined versus non-urea-destined production, since the real-world mechanism shields
   producer-level decisions from the subsidy's fiscal consequences rather than directly constraining the LP.

### PROJECT_STATE.md update (not performed in this phase):
9. `PROJECT_STATE.md` §6 should be corrected to say `fertiliser_backend_v3.py` (not `_v2.py`) is the live
   backend, and its route list/`solve()` parameter documentation should be refreshed to match the v3
   parameter set documented in §2.2 of this note — this was discovered as a stale-documentation issue during
   repository inspection (§2.1) and is out of scope for this research-note task, but is flagged here for a
   future session, consistent with how the cement research note flagged the equivalent `_v2`/`_v3` issue for
   cement.
