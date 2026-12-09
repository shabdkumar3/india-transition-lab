# Textile Sector Research: Reference Scenarios, Gaps, and Intervention Candidates
**India Transition Lab — Research Phase**
*Author: Niti Lab | Date: 2026-10-26 | Status: COMPLETE (ready for workbook population; model NOT run)*

**Directory placement note:** This file lives at `sector-backends/research/textile_sector_research.md`,
mirroring the cement and (pending) aluminium precedent, not under `textile-transition-model/research/`.
Confirmed during repository inspection (§2 below): `textile-transition-model/` has no `configs/` directory,
its results snapshots date from Aug–Sep 2026 and are not referenced by `combined_backend.py`, and
`PROJECT_STATE.md` (dated 2026-09-01, itself stale on this point) lists it in the same repository-layout
block as `cement-transition-model/`, which is explicitly marked "Legacy (superseded by sector-backends)".
`D:\niti\combined_backend.py` line 50 imports `textile_backend_v3` (confirmed by direct grep), not anything
under `textile-transition-model/`. The live textile model is therefore
**`sector-backends/textile_backend_v3.py` + `sector-backends/configs/textile_config.yaml`**, exactly
mirroring the stale-documentation pattern the cement research found between `cement_backend_v2.py` (what
`PROJECT_STATE.md` still claims is live) and `cement_backend_v3.py` (what is actually imported).
`PROJECT_STATE.md` §3 and §6 still cite `textile_backend_v2.py` for port 8003 — this is stale and is flagged
here for a future documentation-correction session, as the cement research flagged the equivalent `_v2`/`_v3`
mismatch for cement.

---

## 1. Executive Summary

This document captures the full research phase for extending the India Transition Lab's textile sector
model, following the exact methodology used for steel and cement: external sources → reference scenarios →
source assumptions AND reported results (kept separate) → common data format → cross-source comparison →
gap identification → intervention candidates → model feasibility check. **No model runs were performed in
this phase.**

**Key findings in brief:**

| Finding | Significance |
|---|---|
| One of the two assigned source PDFs — `WorldBank_2025_Textile_Sector_Decarbonization_Note.pdf` — is a **Pakistan** Sustainable Energy Series knowledge note, not an India-specific document. Its subtitle ("Pakistan Sustainable Energy Series") and content (Pakistan export share, Pakistan grid, PRs-denominated costs) make this explicit. This had already been independently flagged by a prior session in `source_register.xlsx` (REF-016: "BACKGROUND ONLY for India... do not use as India data source without verification") and is independently confirmed by this session's full read | Its technology/cost menu (waste-heat recovery, cold-pad-batch dyeing, bio-scouring, ozone bleaching, sc-CO₂ dyeing) is usable only as a generic technology-options reference, never as an India-calibrated number |
| The second source (GEI/Aii 2025, "Low-Carbon Thermal Energy Roadmap for the Textile Industry") IS explicitly India-specific — one of five countries (China, India, Vietnam, Bangladesh, Indonesia) with its own dedicated section (§3.3, pp.44–53) and its own price/RE-procurement assumption tables | This is the primary usable India-calibrated quantitative source for this sector |
| The model's `RE-Electrified` route (`elec_kwh_per_t: 6500`, "Electric boilers: 1 GJ heat from ~1.05 GJ electric") represents **electric resistance heating only**, not industrial heat pumps. GEI's central, most strongly evidenced finding is that steam-generating heat pumps (COP 2.1–7.3 by process stage) deliver far greater efficiency, lower near-term energy costs, and are recommended as the *first* technology to deploy (2025–2030), ahead of plain electric boilers (2035+) | Structural technology-representation gap: the model has no low-electricity-intensity heat-pump route distinct from resistance heating |
| The model hardcodes a flat **80% RE / 20% grid blend for all years 2024–2070** for the `RE-Electrified` route (`re_frac = 0.80`, not time-varying, not scenario-differentiated). GEI's single most consequential assumption for India is a time-phased, scenario-differentiated corporate RE-procurement ramp (Baseline: 50%→75%→100% in 2030/35/40; Ambitious: 100% from 2030) — explicitly framed as *the* determining factor for whether electrification cuts or raises India textile emissions, given India's high grid emissions factor | Quantified, India-calibrated, year-by-year gap directly transferable to a model override |
| No `sec_improvement`-equivalent override key exists for textile (steel has one; cement's research flagged the same absence). SEC is a static per-route constant for the full 2024–2070 horizon in `textile_config.yaml` | Mirrors cement's INT-02 finding exactly; corroborated by NITI Vol.4's own textile scenario assumptions (already in `data_extraction.xlsx`, AS-REAL-008) specifying SEC +20% (CPS) / +27% (NZS) improvement by 2070 vs 2025 — a figure the model's static-SEC routes cannot represent except via route-switching |
| The model's `biomass_supply.textile_share_gj_yr` cap **declines** under CPS (800→500 GJ-equivalent-basis, 2024→2070) but **rises** under NZS (800→1000) — the opposite direction from GEI's explicit recommendation to treat biomass as a *near-term-only* transition fuel and phase it out from 2030–2035 onward specifically as electrification becomes viable (i.e., precisely in the model's own more-ambitious NZS pathway) | Direction-of-trajectory gap: NZS's rising biomass cap is not supported by, and is specifically contradicted by, GEI's own ambitious-pathway recommendation |
| GEI's report — the dedicated thermal-energy roadmap for this exact sector and geography — evaluates only four technologies (electric boilers, heat pumps, biomass boilers, natural gas boilers) and **does not evaluate green hydrogen combustion** as an option for textile process heat at all | This is a non-gap/confirmation finding for the model's existing `Green-H2-Steam` route: its very high relative CAPEX ($450/t, the most expensive route in the config) is consistent with sector-expert consensus that H₂ is not the primary lever for textile's lower-temperature steam needs |

**Recommended candidates (5):** (1) industrial-heat-pump route distinct from resistance electrification,
(2) time-phased corporate RE-procurement trajectory replacing the fixed 80% RE-Electrified blend,
(3) CBAM-linked carbon-price-trajectory for textile exports (flagged as weaker-evidenced than steel/cement's
CCTS finding), (4) within-route thermal-SEC/efficiency-improvement trajectory, (5) NZS biomass-supply-cap
phase-out correction.

---

## 2. Repository Inspection Summary

### 2.1 Which textile model is actually live?

- `D:\niti\combined_backend.py` line 50: `textile_app, textile_err = _import_app("textile_backend_v3")` —
  confirmed by direct grep. The service mounts it at `/textile` (lines 70, 104, 130–131).
- `PROJECT_STATE.md` (dated 2026-09-01) §3 still lists `D:\niti\sector-backends\textile_backend_v2.py` as
  the port-8003 backend, and §4/§5 describe v2's route set ("Coal-Processing (base), Gas-Processing,
  Biomass-Processing, RE-Processing, Circular-Textiles") — **stale**, both the filename and the route
  labels (v3's actual routes are `Coal-Conventional`, `Gas-Transition`, `Biomass-Cogen`, `RE-Electrified`,
  `Green-H2-Steam`, `Circular-Fibre` — six routes, not five; v2 is a different, older route set).
  `sector-backends/textile_backend_v2.py` still exists on disk but is not served by `combined_backend.py`.
- `D:\niti\textile-transition-model\` (`src/textile_model/...`, `webapp/app/...`) has no `configs/`
  directory (confirmed: `Test-Path` returns `False`), making it structurally identical to how the cement
  research found `cement-transition-model/configs/` empty. It has result snapshots from 2026-08-18 and
  2026-09-01 and a working `webapp/app/scenarios.py`, but `start_all.ps1` does not reference it, and
  `combined_backend.py` does not import from it. `PROJECT_STATE.md`'s repository-layout block (§2) lists
  `textile-transition-model/` in the same bullet list as `cement-transition-model/` (which is explicitly
  marked "Legacy") without its own "Legacy" label — an omission, not a contradiction, since no other
  evidence supports it being live.
- This research note therefore treats **`sector-backends/textile_backend_v3.py` +
  `sector-backends/configs/textile_config.yaml`** as the current model and ignores `textile_backend_v2.py`
  and `textile-transition-model/`.

### 2.2 What the live model represents

`textile_backend_v3.py` is a config-driven **annual LP (scipy HiGHS `milp`, continuous relaxation)**,
2024–2070, structurally similar to `cement_backend_v3.py`: explicit multi-fuel CO₂ accounting (coal/gas
combustion + biogenic-zero biomass + electricity scope-2), a biomass supply cap, and a recycled-fibre
supply cap. Unlike steel (6 production *routes* by metallurgical pathway) or cement (5 routes by
clinker-factor technology), textile's 6 routes are organised by **boiler/thermal-energy fuel source** —
consistent with the task brief's expectation that textile would be organised around boiler fuel type.

**Routes modelled (6):**

| Route | 2024 existing (Mt) | Fuel/energy basis | Capex (USD/t) | Notes |
|---|---|---|---|---|
| Coal-Conventional | 8.0 | 16.0 GJ coal/t + 2800 kWh/t elec | 120 | Baseline; `fossil_decline: true`; `max_ramp_mt_yr: 0` (no new coal); cutoff 2030 (CPS) / 2027 (NZS) |
| Gas-Transition | 0.8 | 14.5 GJ gas/t + 2700 kWh/t elec | 140 | `fossil_decline: true`; `max_ramp_mt_yr: 0.5`; no cutoff year set |
| Biomass-Cogen | 0.3 | 18.0 GJ biomass/t (zero CO₂, biogenic) + 2700 kWh/t elec | 200 | `biomass_supply_constrained: true`; `max_ramp_mt_yr: 0.7` |
| RE-Electrified | 0.1 | 6500 kWh/t elec, `elec_is_re: true`, hardcoded 80% RE / 20% grid blend (all years) | 350 | Labelled "RE + Electric Heat" but energy intensity (≈1.05 GJ elec per GJ heat) is resistance-boiler-like, not heat-pump-like; `max_ramp_mt_yr: 2.5` |
| Green-H2-Steam | 0.0 | 280 kg H₂/t + 2800 kWh/t elec | 450 (highest in config) | Starts 2030; `max_ramp_mt_yr: 1.0` |
| Circular-Fibre | 0.2 | 3200 kWh/t elec, no fossil fuel | 280 | `recycled_supply_constrained: true`; `max_ramp_mt_yr: 0.4` |

**Overrides actually read by `build_lp`/`_solve` (no `ALLOWED_OVERRIDE_KEYS` allowlist constant exists in
`textile_backend_v3.py`, unlike steel's Pyomo webapp — overrides are read ad hoc via `.get()` calls, the
same pattern cement's research found in `cement_backend_v3.py`):** `carbon_price`, `coal_price_adj`,
`gas_price_adj`, `biomass_price_adj`, `re_price_adj`, `demand_anchors`, `demand_model`, `capex_by_route`,
`green_premium`, `wacc`, `grid_ei_2070`, `pli_active`, `gas_active`, `biomass_active`, `circular_active`,
`biomass_cap`, `circular_cap`, `biomass_cap_mult`, `recycled_cap_mult`, `recycled_cap_pct`. **There is no
`sec_improvement`-equivalent key** and **no corporate-RE-procurement-share key** distinct from
`grid_ei_2070`.

**CPS/NZS are both internal scenario configurations, not external references** — introduced here only as
the model's own baseline, per the steel/cement precedent:
- CPS carbon price: $5/tCO₂ (2024) → $15 (2030) → $35 (2040) → $60 (2050) → $80 (2060) → $100 (2070);
  NZS: $5 → $30 → $70 → $110 → $140 → $170. Both `provenance: PROJECT_PROPOSAL`, `source: "MoEFCC PAT/carbon
  market"` — not an externally verified figure.
- Grid EI: CPS 710 → 70 kgCO₂/MWh (2024→2070); NZS 710 → 10 kgCO₂/MWh. `provenance: EXTERNAL`,
  `source: "CEA 2022"`.
- Demand: 7 named trajectories exist in `demand_trajectories` (`niti`, `model_fitted`, `india_policy`,
  `international`, `export_driven`, `circular_economy`). The `niti` trajectory (2024: 8.4, 2050: 53.0,
  2070: 61.0 Mt) matches NITI Vol.4's own printed text almost exactly (Vol.4: "8 Mt in 2020... 53 Mt by
  2050 and 61 Mt by 2070" — already extracted in `data_extraction.xlsx` as QO-REAL-036/037/038, confirmed
  "Comparable"/matches in `research_matrix.xlsx` MX-REAL-007). **Calibration note (not escalated as a
  literature gap):** the top-level `demand: default_trajectory: model_fitted` field in `textile_config.yaml`
  is not actually read anywhere in `build_lp`/`_get_demand` — the no-override fallback is hardcoded to
  `_dt.get("niti", ...)`, not to whatever `default_trajectory` names. This is an internal code/config
  consistency note, not a source-comparison gap, and is flagged here for a future config-cleanup session
  rather than built into an intervention.
- Biomass supply cap (`biomass_supply.textile_share_gj_yr`): CPS 800→700→500 (2024/2040/2070); NZS
  800→900→1000 — see Finding table above and §6.5/§8.5 below.
- Recycled-fibre supply (`recycled_supply.available_mt`): CPS 0.3→4.0 Mt (2024→2070); NZS 0.3→8.0 Mt;
  `recycling_yield: 0.65`. Neither source reviewed in this phase gives an India-specific recycled-textile
  quantity, so this cannot be cross-checked (see §7.2 non-gaps).
- `vol4_reference.co2_intensity_tco2_per_t_fibre`: 2024: 4.5, 2030: 3.5, 2040: 2.0, 2050: 1.0, 2070: 0.3
  tCO₂/t — used as a reported benchmark only, not wired into the LP's constraints (same pattern as
  cement's `vol4_reference` block).
- **Minor config-consistency observation (not escalated):** `Circular-Fibre` is tagged `pli_eligible: true`
  in `routes.Circular-Fibre`, but `policy.pli_usd_per_t` only defines sub-dicts for `RE-Electrified` and
  `Green-H2-Steam` — so `Circular-Fibre`'s PLI eligibility flag currently has no effect (`.get(rid, {})`
  returns `{}`). Internal consistency issue, not a literature-comparison finding; flagged for a future
  config review, not built into an intervention.

---

## 3. Sources Reviewed

### 3.1 Primary Sources (Downloaded + Fully Read, this session)

| Ref_ID (existing register) | Title | Year | Pages Read | Geography | Provenance |
|---|---|---|---|---|---|
| REF-015 | Low-Carbon Thermal Energy Roadmap for the Textile Industry (Hasanbeigi, Springer, Wei; Global Efficiency Intelligence for Apparel Impact Institute) | Mar 2025 | 1–53 (full Executive Summary, methodology §3.1, and India §3.3), plus financing §5.2 (India), roadmap §6, conclusion/country-summary §7 (108 pp total; remaining pages are the China/Vietnam/Bangladesh/Indonesia-specific subsections, read selectively for cross-check, not line-by-line) | China, India, Vietnam, Bangladesh, Indonesia — **India-specific section present (§3.3, pp.44–53)** | EXTERNAL, multi-country with dedicated India content |
| REF-016 | Textile Sector — Energy Efficiency and Decarbonization (EE&D) Opportunities (World Bank, Pakistan Sustainable Energy Series) | 2025 | 1–14 (full text, 14 pp total) | **Pakistan** — not India | EXTERNAL, non-India; background/methods reference only |

Both were already pre-registered in `reference_data_workflow/source_register.xlsx` by a prior session
(2026-09-27 audit) with `Content_Review_Status = "Needs review"`; REF-016's `Relevance_Notes` already
states "BACKGROUND ONLY for India: Pakistan-focused but same wet-processing technology options; do not use
as India data source without verification" — this phase's full read independently confirms that flag is
correct and performs the actual content extraction for both.

### 3.2 Pre-existing India-specific calibration data already in the repository (not re-extracted, used as
cross-check only, per the Vol.4-is-not-a-source discipline established in the steel/cement precedent)

`data_extraction.xlsx` already contains NITI Vol.4 (REF-004) textile assumptions extracted by a prior
session (§3.2.4, pp.79–82): production (8/53/61 Mt), final energy multiples (CPS ×5.4, NZS ×4.5 of 2025
by 2070), CO₂-intensity reduction (CPS −41%/−66% by 2050/2070 vs 2025; NZS −64%/~−100%), and — most
relevant to this phase — assumption row AS-REAL-008: "MMF share 27% (2023) → 70% by 2070... SEC +20% (CPS)
/ +27% (NZS) improvement vs 2025; thermal electrification via heat pumps/electric boilers (NZS); captive
35%→30% (CPS) / 20% (NZS) by 2070; captive coal 80%→40% (CPS 2070) / 0% (NZS 2070)." `gap_register.xlsx`
already flags (GAP-REAL-002) that the frontend's own `sectors.ts` textile constants only *partially* match
this printed Vol.4 text (2050/2070 production matches; 2024 production and 2025-base CO₂ intensity do not
reconcile) — this is a pre-existing, unresolved interpretation gap, cross-referenced here rather than
re-investigated, consistent with how the cement research cross-referenced GAP-REAL-001.

### 3.3 Secondary sources cited *within* REF-015 (not independently fetched, per task scope)

| Source cited | Appears in | What it's cited for |
|---|---|---|
| IEA (2022) | REF-015 §3.1 | Base-year grid emissions factors for all 5 countries |
| Hasanbeigi & Zuberi (2022) | REF-015 §3.1, §3.2.1 | Facility-survey data underlying the techno-economic model; China's purchased-heat share |
| Bridge to India (2024) | REF-015 §3.3.1 | India corporate-contracted RE capacity (~34 GW), PPA Index ranking |
| Zuberi et al. (2021) | REF-015 §3.1 | Heat-pump waste-heat-source temperature assumption (60°C) |
| EIA (2024) | REF-015 §3.3.1 | India natural-gas import dependency (47%) |
| Ember Climate (2024) | REF-015 §3.3.1 | India's global solar-generation ranking (3rd largest, 2023) |

---

## 4. Reference Scenarios Defined

### 4.1 Existing Model Scenarios (Internal — not a source)

| Scenario_ID | Name | Carbon signal | Demand (`niti`, 2024→2070) | RE-Electrified blend | Notes |
|---|---|---|---|---|---|
| SCEN_CPS | Current Policy Scenario | $5→$100/tCO₂ | 8.4→61 Mt | Hardcoded 80% RE / 20% grid, all years | Coal-Conventional cutoff 2030 |
| SCEN_NZS | Net Zero Scenario | $5→$170/tCO₂ | 8.4→61 Mt (same anchors as CPS) | Hardcoded 80% RE / 20% grid, all years | Coal-Conventional cutoff 2027 |

### 4.2 External Reference Scenarios

| Scenario_ID | Source | Name | Scope | Carbon/policy instrument |
|---|---|---|---|---|
| SC-TEXG-001 | REF-015 | Baseline Grid Plus RE Procurement Pathway (India) | India, single typical wet-processing facility | Implicit NDC-level grid decarbonisation + 50%→75%→100% (2030/35/40) corporate RE share; $10→$20→$30/tCO₂ carbon price assumed (2030/35/40), framed as CBAM-driven, not a declared domestic scheme |
| SC-TEXG-002 | REF-015 | Ambitious Grid Plus RE Procurement Pathway (India) | India, same facility | Same carbon price; 100% corporate RE share from 2030 |
| SC-TEXP-001 | REF-016 | Pakistan EE&D technology menu (not a scenario; an intervention catalogue) | Pakistan, 15 surveyed textile units | No carbon price; technology-level CAPEX/payback/emission-impact figures only |

No formal "scenario" placeholder rows exist yet in `scenario_register.xlsx` for REF-015/REF-016 (the
textile-matching rows found there — SC-NITIV1-001, SC-NITIV4-001/002 — are the generic NITI CPS/NZS labels
shared across all sectors, not textile-specific external scenarios); §11 below proposes adding
SC-TEXG-001/002 and noting SC-TEXP-001 as non-scenario background.

---

## 5. Common Parameter Framework

| Parameter | Model key | Unit | CPS 2030 | NZS 2030 | GEI India Baseline 2030 | GEI India Ambitious 2030 | GEI (Pakistan, REF-016) |
|---|---|---|---|---|---|---|---|
| Production/demand | `demand_anchors` / `demand_trajectories.niti` | Mt fibre/yr | 14.0 (2030) | 14.0 | n/a (single-facility techno-economic study, not a national production projection) | n/a | n/a |
| Carbon price | `carbon_price_usd_per_tco2` | USD/tCO₂ | 15 | 30 | 10 (same assumption across all 5 countries, CBAM-linked) | 10 | not modelled |
| Corporate RE-procurement share for electrified routes | *(no equivalent key; `RE-Electrified` hardcodes 80% for all years)* | % of electricity | 80% (flat, all years) | 80% (flat, all years) | 50% | 100% | n/a |
| Grid emissions factor (2030) | `electricity.grid_ei_tco2_per_kwh` | kg CO₂/MWh | 550 | 450 | ~600–700 (IEA 2022 base, projected toward India's net-zero target; exact 2030 figure not printed as a single number, shown only in Figure 3.1.1 chart) | same chart | n/a |
| Coal price | `coal_price_usd_per_gj` | USD/GJ | 2.7 | 2.8 | 0.027 $/kWh ÷ 0.277778 kWh/MJ × 1000 ≈ 2.65 $/GJ (Table A1, "2030", GEI data from local textile manufacturers) | same | 54.1 GJ/t average SEC, not a price |
| Natural gas price | `natural_gas_price_usd_per_gj` | USD/GJ | 8.5 | 7.5 | 0.058 $/kWh → ≈ 5.6 $/GJ (Table A1, 2030) | same | not given |
| Biomass price | `coal_price` sibling (`feedstocks.biomass`) | USD/GJ | n/a (see `biomass_price_adj`) | n/a | 0.014 $/kWh → ≈ 1.35 $/GJ (Table A1, 2030) ± 30% error bar (explicitly flagged by GEI as highly location-specific) | same | n/a |
| Heat-pump/electrification efficiency gain | *(not represented — `RE-Electrified` has no COP)* | GWh/yr saved per typical facility | n/a | n/a | 48 GWh/yr (heat pumps) vs 18 GWh/yr (plain electric boilers), same across all 5 countries | same | n/a |

Where a cell says "not given/not modelled," no value has been estimated or interpolated to fill it.
GEI's analysis is a single-typical-facility techno-economic study (energy costs in $/kg fabric, annual
emissions in ktCO₂/yr for one plant), not a national production/demand projection — it is therefore not
directly comparable to the model's national Mt/yr demand anchors, and no demand comparison is attempted in
§6 below (only technology/price/RE-share parameters are compared).

---

## 6. Cross-Reference Comparison Table

### 6.1 Technology Scope and Model Structural Fit

| Technology | GEI (REF-015) evaluates? | WB Pakistan (REF-016) evaluates? | Model route |
|---|---|---|---|
| Coal boiler (baseline) | Yes (reference case, all countries) | Yes (baseline) | `Coal-Conventional` |
| Natural gas boiler | Yes — explicitly **not recommended for India** (47% import dependency, infra limits, higher cost than coal in all years modelled) | Not separately costed | `Gas-Transition` |
| Biomass boiler | Yes — recommended near-term only, explicit phase-out plan from 2030–2035 | Not separately costed (bio-scouring ≠ biomass fuel; different concept) | `Biomass-Cogen` |
| Electric resistance boiler | Yes — cost-competitive from ~2035 in India (Baseline pathway) | Not evaluated | `RE-Electrified` (conflated with heat pump below) |
| Industrial/steam-generating heat pump | Yes — **the report's central recommended technology**, viable from 2025 even under Baseline RE | Not evaluated | **Not represented as a distinct route** |
| Green hydrogen combustion for process steam | **Not evaluated** (only 4 technologies assessed; H₂ absent from REF-015's scope entirely) | Not evaluated | `Green-H2-Steam` exists in the model with no external quantitative support from either source |
| Process-level EE (WHR, cold-pad-batch dyeing, bio-scouring, ozone bleaching, sc-CO₂ dyeing) | Not evaluated (REF-015 explicitly limits scope to "Electrification and LCFFES pillars," excluding Energy Efficiency as a third pillar from its quantitative modelling, though it notes EE "is a core enabler") | Yes — full costed menu (5–60% energy savings, up to 13% CO₂ cut for existing tech; 30–95% CO₂ cut for emerging tech), **Pakistan-specific costs, not India-calibrated** | **Not represented** (no SEC-improvement lever for any route) |
| Mechanical/chemical fibre recycling | Not evaluated | Mentioned qualitatively only (TRL 8-9, no India/Pakistan cost figure) | `Circular-Fibre` exists with India-unverified supply-cap numbers |

### 6.2 Corporate RE-Procurement Share and Its Effect on Electrification Emissions (India)

| Year | Model `RE-Electrified` blend (both CPS & NZS) | GEI Baseline Grid Plus RE Procurement (India) | GEI Ambitious Grid Plus RE Procurement (India) |
|---|---|---|---|
| 2030 | 80% (flat, hardcoded) | 50% | 100% |
| 2035 | 80% (flat, hardcoded) | 75% | 100% |
| 2040 | 80% (flat, hardcoded) | 100% | 100% |
| 2024/baseline | 80% (flat, hardcoded) | *(not modelled pre-2030 in GEI; study horizon starts its projections at 2030)* | *(same)* |

**Finding:** GEI's single most load-bearing assumption for India is this RE-procurement ramp — the report
states explicitly that "the projected availability of RE... and its cost are the key determining factors"
for whether electrification reduces or increases CO₂ emissions, "given India's very high grid emissions
factor." Under GEI's Baseline pathway, India's electric steam boilers still deliver net emissions
reductions from 2030 specifically *because* 50% RE procurement is assumed from the start — a lower share
would not guarantee this given India's grid EI. The model's flat 80% blend for every year since 2024
neither matches GEI's Baseline (50%→75%→100%) nor its Ambitious (100% from 2030) case, and — because it
applies from 2024, five years before GEI's earliest modelled year — cannot be benchmarked against either
GEI pathway in the near term at all. This is the strongest, most load-bearing, most clearly quantified gap
identified in this phase (see INT-02, §8.2).

### 6.3 Heat-Pump vs Resistance-Heating Technology Representation

| Parameter | Model `RE-Electrified` | GEI Heat Pump (India) | GEI Electric (Resistance) Boiler (India) |
|---|---|---|---|
| Electricity intensity concept | 6500 kWh/t fibre; note states "Electric boilers: 1 GJ heat from ~1.05 GJ electric" (near-unity, resistance-type) | COP 2.1–7.3 depending on process stage (scouring/mercerising/washing at 120°C: COP 2.9; sizing/dyeing/drying at 150°C: COP 2.1; HTHP feedwater preheat to 82°C: COP 7.3) | 99% boiler efficiency (steam), 98% (hot oil) — still near-unity, not COP-multiplied |
| Annual energy savings vs coal-fired boiler (typical facility) | Not modelled as a distinct figure | 48 GWh/yr | 18 GWh/yr |
| Cost-competitiveness timing (India) | Not modelled (single static route) | Cost-competitive from **2030**, even under 50% Baseline RE procurement | Not cost-competitive until **2035–2040** |
| Emissions reduction timing (India) | Not modelled | Reduces emissions from 2030 even under Baseline pathway (highest efficiency of all 4 technologies) | Reduces emissions from 2030 under Baseline, but remains cost-unattractive until 2035-2040 |

**Gap:** The model's single `RE-Electrified` route, at 6500 kWh/t with near-unity thermal-to-electric
conversion, structurally represents resistance-type electric boilers only. GEI's analysis — specific to
this sector, this geography, and conducted by the same authors who wrote the dedicated prior technology
report on this exact topic — treats heat pumps and electric boilers as two *economically and temporally
distinct* technologies with materially different COP, cost-competitiveness timing, and recommended
deployment sequencing (heat pumps first, from 2025–2030; electric boilers later, from 2035). See INT-01,
§8.1.

### 6.4 Carbon Price / CBAM Exposure

| Year | Model CPS | Model NZS | GEI (all 5 countries, incl. India) |
|---|---|---|---|
| 2030 | $15/tCO₂ | $30/tCO₂ | $10/tCO₂ (flat assumption, explicitly linked to "domestic policy... or a carbon border adjustment mechanism (CBAM) as proposed by the EU, which is likely to include textiles after 2030") |
| 2035 | ~$25/tCO₂ (interpolated) | ~$50/tCO₂ (interpolated) | $20/tCO₂ |
| 2040 | $35/tCO₂ | $70/tCO₂ | $30/tCO₂ |

**Gap, with an explicit evidence-strength caveat:** unlike steel (LSE Grantham's explicit CCTS Phase-1
INR 400–900/tCO₂e range) or cement (NITI 2026's explicit 3.62%-intensity / 264 MtCO₂e CCTS target),
**no sector-specific domestic carbon-pricing or CCTS-equivalent mechanism for textile was found in either
source reviewed in this phase.** GEI's $10→$20→$30/tCO₂ figure is a single flat assumption applied
identically across all five countries studied, explicitly caveated by GEI itself as a modelling convenience
("we assumed a carbon price of $10 in 2030...") rather than an India-specific policy projection, and is
driven by EU CBAM exposure (an *export* cost pass-through) rather than a domestic compliance instrument.
This is flagged honestly as the **weakest-evidenced of the five candidates** in this phase — see INT-03,
§8.4, which proposes testing it explicitly as a CBAM cost-pass-through scenario, not as a CCTS-equivalent
domestic carbon price, to avoid overstating the evidence base.

### 6.5 Biomass: Near-Term Transition Fuel vs Long-Term Phase-Out

| Year | Model CPS cap | Model NZS cap | GEI recommendation (India) |
|---|---|---|---|
| 2024 | 800 (GJ-equiv/yr basis) | 800 | "Explore certified sustainable biomass as an alternative fuel... Monitor biomass price compared to corporate RE procurement" (near-term-appropriate) |
| 2040 | 700 | 900 | "Not a long-term decarbonization solution as supply is limited. After 2030, focus on phase-out as electrification becomes widely implementable and biomass prices increase" |
| 2070 | 500 (declining, −37.5% vs 2024) | 1000 (**rising**, +25% vs 2024) | Explicit country-table recommendation: "Transition away from biomass once the assets retire, sustainable sources of biomass run out, or the economics of electrification with RE procurement becomes economically feasible" |

**Gap:** CPS's declining cap is directionally consistent with GEI's phase-out recommendation. **NZS's
rising cap is not** — and NZS is specifically the model's more-ambitious, faster-electrifying pathway,
which is exactly where GEI's own logic (biomass is phased out *as* electrification becomes viable) would
predict the fastest biomass decline, not the fastest biomass growth. Neither source gives an India-specific
textile-sector biomass-tonnage ceiling in units directly comparable to the model's `textile_share_gj_yr`
basis, so only the *direction* of the trajectory, not its exact magnitude, can be cross-checked. See INT-05,
§8.5.

### 6.6 Thermal/SEC Efficiency — Static vs Continuous Improvement

| Source | SEC improvement trajectory | Basis |
|---|---|---|
| Model (`textile_config.yaml` route energy intensities) | **0% — static for the full 2024–2070 horizon**, per route | Only route-switching changes average SEC |
| GEI (REF-015) | Not a single SEC % figure, but the heat-pump efficiency finding (48 vs 18 GWh/yr vs coal baseline) is itself an SEC-improvement result that the model has no mechanism to represent for a non-route-switching facility | §3.1 methodology, §3.3.2 India results |
| WB Pakistan (REF-016, non-India) | Current-technology savings 5–60% energy / up to 13% emissions; emerging-technology savings 50–60% energy / 30–95% emissions, technology-by-technology (Table 1, Annex 1) — **Pakistan CAPEX, not India-calibrated** | §"Existing & Emerging Opportunities" |
| NITI Vol.4 (REF-004, secondary/corroborating — not a primary source for this phase) | SEC +20% (CPS) / +27% (NZS) improvement by 2070 vs 2025 (AS-REAL-008, already in `data_extraction.xlsx`) | Corroborates the gap exists; not used as primary gap evidence per the Vol.4-is-baseline-not-source discipline |

**Gap:** Mirrors cement's INT-02 finding exactly. No `sec_improvement`-equivalent override key exists for
textile. The model can only reduce average SEC by shifting route mix (e.g., Coal-Conventional → an
electrified route), conflating fuel-switching with efficiency gains and giving no way to represent "the
same coal boiler, with WHR retrofitted" or "the same wet-processing line, with bio-scouring replacing
chemical scouring." See INT-04, §8.4(note: numbered §8.4 is the SEC candidate; §8.4-CBAM is a separate
numbered item — see the corrected numbering in §8 below).

---

## 7. Gap Analysis

### 7.1 Gap Candidates — Validated Through Comparison Chain

| Gap_ID | Parameter | Gap type | Key difference | Model treatment | Disposition |
|---|---|---|---|---|---|
| GAP-TEX-001 | Heat-pump technology representation | Technology-representation gap | GEI: heat pumps (COP 2.1–7.3) are the recommended first-wave technology, 48 GWh/yr savings, cost-competitive from 2030; Model: single `RE-Electrified` route at near-unity electric-to-heat conversion represents resistance heating only | No distinct heat-pump route or COP mechanism exists | **INT-01** |
| GAP-TEX-002 | Corporate RE-procurement share for electrified routes | Scenario gap (parameter static where source gives a time-phased, scenario-differentiated ramp) | GEI: Baseline 50%→75%→100% (2030/35/40), Ambitious 100% from 2030, explicitly the determining factor for India; Model: flat 80% for all years 2024–2070, both scenarios | `re_frac = 0.80` hardcoded in `route_co2_intensity()`, not read from config, not overridable | **INT-02** |
| GAP-TEX-003 | CBAM-linked carbon price for textile exports | Methodological + weak-evidence sensitivity | GEI: $10→$20→$30/tCO₂ (2030/35/40), explicitly CBAM-driven, flat across 5 countries (not India-specific policy); Model: PROJECT_PROPOSAL-sourced CPS/NZS trajectories unrelated to any cited mechanism | `carbon_price_usd_per_tco2` config block has no documented external basis | **INT-03** (flagged as weakest-evidenced of the five) |
| GAP-TEX-004 | Thermal SEC / energy-efficiency improvement trajectory | Technology-representation gap (structurally identical to cement's INT-02) | GEI's heat-pump efficiency result + WB Pakistan's costed EE technology menu (non-India) + NITI Vol.4's own +20–27% SEC improvement assumption (secondary/corroborating) all point to a continuous efficiency lever; Model: SEC is a static per-route constant | No `sec_improvement`-equivalent override key exists | **INT-04** |
| GAP-TEX-005 | Biomass-supply-cap trajectory direction under NZS | Scenario gap (trajectory direction mismatch) | GEI: explicit near-term-only, phase-out-by-2030–2035 recommendation, especially as electrification scales (i.e., in the model's own NZS-equivalent pathway); Model: NZS `textile_share_gj_yr` cap *rises* 800→1000 (2024→2070) while CPS declines 800→500 | `biomass_supply.textile_share_gj_yr.NZS` trajectory is internally inconsistent with the model's own NZS framing relative to GEI's logic | **INT-05** |

### 7.2 Non-Gaps (Model Already Covers, or Not Evidenced by the Two Primary Sources)

| Parameter | Initial hypothesis | Verdict | Reason |
|---|---|---|---|
| Natural gas disfavoured for India | Thought the model might not disfavour gas enough vs coal | **NOT A GAP** | Model's own price assumptions already put gas (CPS 2024: 8.0 $/GJ) well above coal (CPS 2024: 2.5 $/GJ) with `fossil_decline: true` and no new-build ramp beyond 0.5 Mt/yr — structurally consistent in direction with GEI's explicit "unlikely to be a viable alternative fuel for most facilities in India" finding, even though the model still carries 0.8 Mt of existing Gas-Transition capacity, a minor calibration note not escalated to an intervention |
| Green hydrogen for textile process heat | Thought this might be an under-modelled opportunity worth expanding | **NON-GAP / CONFIRMATION FINDING** | GEI — the dedicated thermal-roadmap source for exactly this sector and geography — does not evaluate H₂ combustion as one of its four assessed technologies at all. The model's `Green-H2-Steam` route already carries the highest CAPEX of any route ($450/t) and a `PROJECT_PROPOSAL`-tagged, low-confidence H₂-intensity figure ("limited textile-specific data") — consistent with, not contradicted by, GEI's implicit view that H₂ is not the primary lever for this sector's lower-temperature steam needs. Not escalated to an intervention; no India-specific quantitative basis exists in either source to build one on |
| Recycled-fibre (`Circular-Fibre`) supply cap | Thought this might be unconstrained or miscalibrated | **NOT ESCALATED — NO COMPARABLE EXTERNAL BENCHMARK FOUND** | Neither source gives an India-specific recycled-textile-feedstock quantity (WB Pakistan mentions recycling only qualitatively, TRL 8–9, no cost/volume figure). The model's existing `recycled_supply.available_mt` curve cannot be confirmed or refuted by either source reviewed in this phase |
| Process-level wet-processing EE (WHR, cold-pad-batch dyeing, bio-scouring, sc-CO₂ dyeing, ozone bleaching) | Thought the WB Pakistan technology menu could be used directly to populate a model lever | **PARTIAL GAP, DOWNGRADED TO SECONDARY EVIDENCE** | These are real, costed interventions, but costed for **Pakistan**, not India, and GEI (the India-relevant source) explicitly excludes Energy Efficiency from its own quantitative scope ("this report does not focus on energy efficiency, it is a core enabler"). The structural model gap (no SEC lever at all) is still real and is captured as GAP-TEX-004/INT-04, but the WB Pakistan cost figures are flagged as background technology-option reference only, not usable as India-calibrated inputs for any model parameter without further verification |

---

## 8. Intervention Shortlist

Five candidates, ranked by evidence strength and model feasibility.

---

### INT-01: Industrial Heat-Pump Route Distinct from Resistance Electrification

**Hypothesis:** The model's single `RE-Electrified` route (6500 kWh/t, near-unity electric-to-heat
conversion) conflates plain electric resistance boilers with steam-generating heat pumps, which GEI shows
have a fundamentally different (COP-driven) energy intensity, cost-competitiveness timing, and recommended
deployment sequence. Adding a distinct, lower-electricity-intensity heat-pump route tests whether the
model's current `RE-Electrified` economics understate the near-term case for electrification in India.

**Evidence:**
- GEI (REF-015) Figure 3.1.2: steam-generating heat pumps (SGHP) achieve COP 2.1 (150°C sizing/dyeing/
  drying), COP 2.9 (120°C scouring/mercerising/washing), and a high-temperature heat pump (HTHP) preheat
  stage at COP 7.3 (feedwater to 82°C from a 60°C waste-heat source).
- GEI: heat pumps deliver 48 GWh/yr energy savings vs 18 GWh/yr for electric resistance boilers, for the
  same typical facility, across all 5 countries studied.
- GEI, India-specific (§3.3.2): "the energy costs of heat pumps are highly favorable relative to
  conventional coal steam boilers... Due to the highest efficiency of all technologies studied, heat pumps
  can reduce emissions and cost by 2030 even with only 50% corporate RE procurement" — i.e., cost- and
  emissions-competitive five years earlier than plain electric boilers (2035+) under the same Baseline RE
  pathway.
- GEI's roadmap (§6.1.3, "Textile Heating Electrification Tool") explicitly recommends piloting heat pumps
  from 2025–2030, with scaled deployment by 2030, as the priority first-wave technology — ahead of electric
  resistance boilers.
- GEI's own decision tree (Figure ES5) routes facilities toward heat pumps first whenever corporate RE
  procurement is feasible, and even recommends heat pumps over biomass when RE procurement is not
  immediately feasible but the grid emissions factor is below 450 kg CO₂/MWh.

**Quantitative scenario (illustrative, not yet model-feasible without a config/code extension):**

| Variant | Electricity intensity vs current `RE-Electrified` (6500 kWh/t) | Rationale |
|---|---|---|
| Heat-Pump route (new) | ≈2500–3100 kWh/t (implied by COP 2.1–2.9 applied to the Coal-Conventional 16 GJ/t steam-equivalent baseline, scaled consistently with the config's own stated "Coal equiv 16 GJ → ~17 MWh elec" resistance-boiler conversion factor) | Derived from GEI's reported COP range; not independently verified against an India-specific heat-pump vendor quote — flagged as a derived, not directly sourced, figure |
| Current `RE-Electrified` (retained, relabelled "Electric Resistance") | 6500 kWh/t (unchanged) | Existing config value, now explicitly understood as resistance-type |

**Model parameter mapping:** Would require a **new route** in `textile_config.yaml` (e.g.
`Heat-Pump-Electrified`), analogous in structure to `RE-Electrified` but with a materially lower
`elec_kwh_per_t`, plus a small `textile_backend_v3.py` change to add it to `ROUTE_IDS` and handle it in
`route_co2_intensity()`. **Model extension required** — not achievable via existing override keys alone.
**Novelty:** First representation in the model of heat pumps as a technology distinct from resistance
electrification, directly testable against GEI's finding that heat pumps, not electric boilers, are the
economically rational first mover for Indian textile decarbonisation.

---

### INT-02: Time-Phased Corporate RE-Procurement Trajectory (Replacing the Fixed 80% Blend)

**Hypothesis:** The model's `RE-Electrified` route hardcodes `re_frac = 0.80` for every year from 2024 to
2070, in both CPS and NZS. GEI's single most consequential finding for India is that the share of
corporate RE procurement — not grid decarbonisation alone — determines whether electrification reduces or
raises emissions, and GEI gives an explicit, time-phased, scenario-differentiated ramp for India
specifically. Replacing the fixed blend with GEI's Baseline/Ambitious ramps tests how much of the model's
current `RE-Electrified` performance is an artefact of an optimistic, time-invariant assumption rather than
a realistic market-development pathway.

**Evidence:**
- GEI Table 3.2.2 (India-specific): Baseline Grid Plus RE Procurement — 50% (2030), 75% (2035), 100%
  (2040); Ambitious Grid Plus RE Procurement — 100% (2030, 2035, 2040).
- GEI, India corporate RE market context (§3.3.1): India ranks 13th on EY's PPA Index (highest of the five
  studied countries); estimated corporate contracted RE capacity ≈34 GW (Bridge to India 2024); mechanisms
  include self-generation (rooftop solar, space-constrained for textile facilities), Offsite Open Access
  PPAs, and declining-role RECs.
- GEI explicitly: "the projected availability of RE... and its cost are the key determining factors" for
  electrification outcomes, and without RE procurement, "electrifying industrial processes in countries
  that rely on fossil fuel-based grid electricity... would simply shift emissions to power generation
  instead of reducing them."
- GEI's own decision tree (Figure ES5) gates the choice between electric boilers, heat pumps, and biomass
  on whether corporate RE procurement is feasible by 2030 at all — making the RE-share assumption the
  single highest-leverage input in the entire technology-choice framework.

**Quantitative scenario (3 variants):**

| Variant | 2024 | 2030 | 2035 | 2040 | 2070 | Rationale |
|---|---|---|---|---|---|---|
| RE_Model_Baseline (=current) | 80% | 80% | 80% | 80% | 80% | Existing hardcoded `re_frac` |
| RE_GEI_Baseline | *(not given pre-2030 by GEI — model would need to interpolate or hold flat from 2024)* | 50% | 75% | 100% | 100% (held, GEI horizon ends 2040) | GEI Table 3.2.2, India Baseline pathway |
| RE_GEI_Ambitious | *(same caveat)* | 100% | 100% | 100% | 100% | GEI Table 3.2.2, India Ambitious pathway |

**Model parameter mapping:** `route_co2_intensity()`'s hardcoded `re_frac = 0.80` constant inside the
`RE-Electrified` branch. **Model extension required**: would need a new scenario-keyed, year-interpolated
config entry (e.g. `electricity.re_procurement_share.CPS`/`.NZS`) read the same way
`grid_ei_tco2_per_kwh` is, plus a `build_lp`/`route_co2_intensity` code change to use it instead of the
literal `0.80`. Low-to-moderate risk — the interpolation machinery (`interp_sc`) already exists and is used
identically for every other time-varying parameter in the config; only the `RE-Electrified`-specific
hardcoded line needs to change.
**Novelty:** Directly tests GEI's central finding — that the RE-procurement ramp, not grid decarbonisation
alone, is what makes or breaks India textile electrification — against the model's currently static,
unverified 80% assumption.

---

### INT-03: CBAM-Linked Carbon-Price Trajectory for Textile Exports (Weakest-Evidenced Candidate)

**Hypothesis:** GEI assumes a flat, cross-country carbon price ($10 in 2030, $20 in 2035, $30 in 2040),
explicitly motivated by EU CBAM extension to textiles post-2030 rather than any domestic Indian compliance
mechanism. Unlike steel/cement, no CCTS-equivalent sector-specific domestic carbon price was found for
textile in either source reviewed. Testing GEI's CBAM-linked assumption as an explicit "export cost
pass-through" scenario — clearly labelled as such, not as a domestic-policy price — provides at least some
evidence-grounded alternative to the model's currently unexplained `PROJECT_PROPOSAL` carbon price.

**Evidence:**
- GEI §3.1: "we assumed a carbon price of $10 in 2030, $20 in 2035, and $30 by 2040 across the countries
  due to either domestic policy (e.g. China's national emissions trading system) or a carbon border
  adjustment mechanism (CBAM) as proposed by the EU, which is likely to include textiles after 2030."
- GEI Table 1.1: India's textile export value was $48.1 billion (2021), 9% of India's manufacturing value
  added — establishing that India's textile sector has material EU/export exposure, though GEI does not
  give India's specific EU-bound export share (only aggregate export value).
- **Explicit evidence-strength caveat:** this figure is a single modelling convenience applied uniformly to
  five very different countries (China, India, Vietnam, Bangladesh, Indonesia) by GEI's own admission, not
  a derived India-specific policy projection. No equivalent to steel's LSE Grantham INR/tCO₂e market price
  or cement's NITI-stated 3.62% intensity-reduction target was found for textile in either source. This
  candidate is flagged as the weakest-evidenced of the five in this phase.

**Quantitative scenario (1 variant, explicitly caveated):**

| Variant | 2030 | 2035 | 2040 | 2070 | Rationale |
|---|---|---|---|---|---|
| CBAM_Proxy (textile exports) | $10 | $20 | $30 | *(not given beyond 2040 by GEI — any extrapolation to 2070 would be this document's own assumption, not sourced, and is therefore NOT proposed here)* | GEI §3.1, explicitly CBAM-framed |

**Model parameter mapping:** `carbon_price` (existing key — no code change needed). **Pre-implementation
note:** because GEI gives no post-2040 trajectory, this scenario should be run only through 2040 or paired
with an explicit, separately-labelled extrapolation assumption if extended to the model's full 2070
horizon — not silently extended.
**Novelty:** Provides the first externally-sourced (if weakly-evidenced) alternative to the model's
currently unexplained carbon-price trajectory, while being explicit that it represents export cost exposure
(CBAM), not a domestic compliance price — avoiding the CCTS-mechanism-mismatch framing used for steel and
cement, since no domestic textile carbon-pricing scheme was found in either source.

---

### INT-04: Within-Route Thermal-SEC / Energy-Efficiency Improvement Trajectory

**Hypothesis:** Mirrors cement's INT-02 exactly. The model's per-route energy intensities
(`coal_gj_per_t`, `elec_kwh_per_t`, etc.) are static for the full 2024–2070 horizon. GEI's heat-pump
efficiency result (a genuine SEC improvement for the electrified pathway specifically) and NITI Vol.4's own
scenario assumptions (SEC +20%/+27% improvement by 2070 under CPS/NZS, used here only as secondary,
corroborating evidence, not as the primary gap source) both point to a continuous within-technology
efficiency lever the model cannot represent except via route-switching.

**Evidence:**
- GEI's heat-pump/electric-boiler efficiency-gain finding (§8.1 above) is itself evidence that
  "efficiency, separate from fuel-switching" is a real, quantified lever — though GEI frames it as inherent
  to the heat-pump *technology choice* (addressed by INT-01) rather than as a retrofit lever applicable to
  the existing coal/gas/biomass fleet.
- WB Pakistan (REF-016, non-India, background only): costed technology menu showing 5–60% energy savings
  and up to 13% emissions reduction from existing technologies (WHR on compressors, cold-pad-batch dyeing,
  effluent waste-heat recovery, bio-scouring), and 50–95% reductions from emerging technologies (sc-CO₂
  dyeing, ozone bleaching) — **Pakistan CAPEX, explicitly not usable as an India-calibrated number without
  further verification** (see §7.2).
- NITI Vol.4 (REF-004, secondary/corroborating only, already in `data_extraction.xlsx` AS-REAL-008): SEC
  +20% (CPS) / +27% (NZS) improvement by 2070 vs 2025 — corroborates that the *concept* of a textile SEC
  improvement trajectory is already assumed by the model's own calibration source, even though the live
  backend has no mechanism to represent it.

**Quantitative scenario (illustrative, not yet model-feasible without an extension):**

| Variant | SEC improvement by 2070 (within-route, vs 2024 route value) | Rationale |
|---|---|---|
| SEC_Model_Baseline (=current) | 0% (static) | Existing behaviour |
| SEC_Vol4_Corroborated | −20% (CPS) / −27% (NZS) | NITI Vol.4's own textile scenario assumption (secondary evidence; not independently derived from GEI or WB) |
| SEC_WB_Technology_Menu (flagged non-India) | up to −60% energy (existing tech), up to −95% (emerging tech) | WB Pakistan Table 1/Annex 1 — explicitly flagged as Pakistan-sourced, not to be used without India verification |

**Model parameter mapping:** No existing override key. **Model extension required**, analogous to steel's
`sec_improvement` key — would need `coal_gj_per_t`/`gas_gj_per_t`/`elec_kwh_per_t` (per route) to accept a
year-indexed multiplier, read in `build_lp`'s per-route, per-year loop (currently read once per route
from `_route(rid)` with no year dependence).
**Novelty:** Separates the efficiency lever from the fuel-switching lever for the first time in this model,
matching cement's equivalent finding and partially corroborated (not primarily evidenced) by the model's
own Vol.4 calibration source.

---

### INT-05: Biomass-Supply-Cap Phase-Out Correction Under NZS

**Hypothesis:** The model's `biomass_supply.textile_share_gj_yr` trajectory declines under CPS (consistent
with GEI's phase-out logic) but rises under NZS (800→1000, 2024→2070) — the opposite of what GEI's own
recommendation would imply for the model's more-ambitious, faster-electrifying scenario. Testing a
corrected NZS trajectory that phases biomass down from 2030–2035 (matching GEI's explicit recommendation,
applied specifically to the scenario where electrification is assumed to scale fastest) tests how much of
the model's current NZS route mix depends on an biomass-availability assumption that runs against its own
source logic.

**Evidence:**
- GEI, India country-summary table (§7, p.99): "Not a long-term decarbonization solution as supply is
  limited. After 2030, focus on phase out as electrification becomes widely implementable and biomass
  prices increase" — and the matching recommendation cell: "Transition away from biomass once the assets
  retire, sustainable sources of biomass run out, or the economics of electrification with RE procurement
  becomes economically feasible."
- GEI's roadmap table (Figure 6.1, Deployment Stage 2030–2035): "Facilitate biomass phase-out due to
  projected cost increase and decreased availability of sustainable biomass in India, Vietnam, and
  Indonesia," and (Scale-Up Stage 2035–2040): "Fully transition away from biomass across all countries."
- GEI, India biomass status: 22% of India's total energy already from biomass/waste sources (one of the
  highest of the five countries studied), with competing demand from power generation explicitly flagged
  as a constraint that will tighten over time (Chauhan et al. 2022, cited in GEI) — directionally
  consistent with, though not numerically identical to, the model's CPS declining-cap logic.
- Neither source gives an India-textile-specific tonnage or GJ ceiling directly comparable to the model's
  `textile_share_gj_yr` basis, so only the trajectory *direction*, not its magnitude, is evidenced here.

**Quantitative scenario:**

| Variant | 2024 | 2030 | 2035 | 2040 | 2070 | Rationale |
|---|---|---|---|---|---|---|
| Biomass_NZS_Model_Baseline (=current) | 800 | ~833 (interpolated) | ~867 | 900 | 1000 | Existing config (rising) |
| Biomass_NZS_GEI_PhaseOut | 800 | 800 (hold through 2030, matching GEI's "after 2030, focus on phase out") | ~500 (interpolated toward near-zero by 2040) | ~200 | 0 (or a residual floor if the model requires `>0`) | GEI's explicit "fully transition away... by 2035–2040" roadmap language, applied to the model's NZS (fastest-electrifying) pathway only |

**Model parameter mapping:** `biomass_supply.textile_share_gj_yr.NZS` (existing config key — no code
change needed, config-value edit only, lowest-risk candidate of the five).
**Novelty:** Tests whether the model's NZS pathway's biomass contribution is an artefact of a supply-cap
trajectory that runs counter to its own source's logic, once that trajectory is corrected to match GEI's
explicit phase-out recommendation for the faster-electrifying case.

---

## 9. Rejected Candidates

| Candidate | Reason for rejection |
|---|---|
| India-specific process-level EE technology costing (WHR, cold-pad-batch dyeing, bio-scouring, sc-CO₂ dyeing, ozone bleaching) as a standalone intervention with specific CAPEX figures | All quantified cost/CAPEX data for these technologies in the sources reviewed is **Pakistan-specific** (WB Pakistan Knowledge Note). Building an India-calibrated intervention on Pakistan CAPEX figures would violate the no-invented-numbers discipline; the structural gap (no SEC lever) is captured in INT-04 using only the Vol.4-corroborated magnitude, with the Pakistan menu explicitly flagged as background-only, not as a sourced cost input |
| Captive coal power generation as a distinct model lever | NITI Vol.4's own textile assumptions (AS-REAL-008, already in the repo) describe a declining captive-coal-power share (80%→40% CPS / 0% NZS by 2070), but neither of this phase's two primary sources (GEI, WB) discusses captive power generation for textile at all. Per the methodology's discipline that Vol.4 is the model's calibration anchor, not a primary external source for gap identification, this is noted here for completeness but not escalated to an intervention candidate |
| Fibre-mix shift (cotton vs man-made fibre share) as a decarbonisation lever | Vol.4's own assumption (MMF share 27%→70% by 2070) describes a demand-composition shift, not a production-technology lever; neither GEI nor WB quantify an India-specific fibre-mix-driven emissions pathway. Out of scope for a thermal-energy/process-route model in the way the task brief defines "decarbonisation levers" |
| Green hydrogen combustion expansion for textile process heat | GEI — the dedicated source for exactly this technology question — does not evaluate H₂ as one of its four assessed options at all, implying it is not considered a near-term-relevant lever for this sector's temperature range. See §7.2 (non-gap/confirmation finding) |
| Direct adoption of WB Pakistan's Pakistan-specific emissions/energy percentages (e.g. "average energy consumption 54.1 GJ/t, carbon intensity 3.3 tCO₂/t") as India baseline figures | These are explicitly Pakistan sample-plant averages from a 15-facility survey (9 qualitative interviews, 6 onsite surveys); using them as India figures would misattribute Pakistan-specific data to India, exactly the risk the prior session's `source_register.xlsx` flag was designed to prevent |

---

## 10. Files Created / Modified

| File | Type | Status | Notes |
|---|---|---|---|
| `sector-backends/research/textile_sector_research.md` | New file | CREATED | This document |
| `reference_data_workflow/source_register.xlsx` (REF-015, REF-016 rows) | Existing workbook | **PENDING UPDATE** | `Content_Review_Status` should move from "Not reviewed"/"Needs review" to "Reviewed," with page ranges noted in this document (§3.1); REF-016's existing "BACKGROUND ONLY for India" flag is confirmed correct and should be retained, not weakened |
| `reference_data_workflow/scenario_register.xlsx` | Existing workbook | **PENDING UPDATE** | Add SC-TEXG-001 (GEI India Baseline RE pathway) and SC-TEXG-002 (GEI India Ambitious RE pathway); note SC-TEXP-001 (WB Pakistan technology menu) as non-scenario background, not a quantified scenario |
| `reference_data_workflow/data_extraction.xlsx` | Existing workbook | **PENDING POPULATION** | ~25–30 new `quant_observations` rows available from §5–§6 of this document (REF-015-attributed; REF-016 rows should be tagged Pakistan-geography explicitly, not India, to prevent accidental reuse) |
| `reference_data_workflow/assumption_comparison.xlsx` | Existing workbook | **PENDING POPULATION** | Rows per §6.1–§6.6 comparison tables |
| `reference_data_workflow/gap_register.xlsx` | Existing workbook | **PENDING POPULATION** | 5 new rows (GAP-TEX-001 through -005, §7.1); existing GAP-REAL-002 (sectors.ts Vol.4 textile constant mismatch) should be cross-referenced, not duplicated |
| `reference_data_workflow/research_matrix.xlsx` | Existing workbook | **PENDING POPULATION** | Matrix rows per §8 |
| No production model code modified | — | CONFIRMED | `sector-backends/textile_backend_v3.py` and `textile_config.yaml` were read but not edited, per task instructions |

---

## 11. Workbook Population Plan (for a future session — not performed now)

1. `source_register.xlsx` — update REF-015/REF-016 review status to "Reviewed"; no new source rows needed
   (both were already pre-registered by a prior session).
2. `scenario_register.xlsx` — add SC-TEXG-001/002 (GEI India Baseline/Ambitious RE-procurement pathways);
   add a non-scenario note row or `Scenarios_Verified = "Intervention menu, not scenarios"` confirmation
   for REF-016 (matches its existing register entry).
3. `data_extraction.xlsx` — add quant_observations for every numbered figure in §5–§6 above, each tagged
   REF-015 (India geography) or REF-016 (**Pakistan geography — must not be left ambiguous**), keeping
   assumptions and reported results in separate rows per the existing sheet schema.
4. `assumption_comparison.xlsx` — one row per cross-reference table entry in §6.
5. `gap_register.xlsx` — GAP-TEX-001 through GAP-TEX-005, cross-referencing the pre-existing GAP-REAL-002
   (sectors.ts/Vol.4 textile constant mismatch — same underlying NITI-citation-tracing issue, not
   duplicated here).
6. `research_matrix.xlsx` — one row per intervention candidate (§8), referencing the Gap_IDs.
7. Run the existing validator (`reference_data_workflow/scripts/validate_workbook.py`, if present,
   following the steel/cement precedent) — target 0 errors.

---

## 12. Next Steps

### Pre-implementation checks (before any model work):
1. **Verify the derived heat-pump electricity-intensity figure in INT-01** — the ≈2500–3100 kWh/t range is
   this document's own derivation from GEI's reported COP values applied to the config's existing
   resistance-boiler conversion factor, not a figure GEI states directly in kWh/t terms. This should be
   checked against GEI's underlying model (not published in the report) or an independent India heat-pump
   vendor quote before being used as a hard config value.
2. **Decide the INT-02 pre-2030 interpolation approach** — GEI's RE-procurement pathway starts at 2030;
   the model's horizon starts at 2024. A human decision is needed on whether to hold the 2030 value flat
   back to 2024, linearly ramp from some lower assumed 2024 starting share, or leave 2024–2029 at the
   current 80% and only override from 2030 onward.
3. **Confirm whether to pursue INT-03 at all**, given its explicitly weaker evidence base relative to
   INT-01/INT-02/INT-04/INT-05 — recommended to proceed only with the CBAM-cost-pass-through framing made
   explicit in any scenario label or documentation, never presented as a domestic CCTS-equivalent price.
4. **Cross-reference GAP-REAL-002** (pre-existing, unresolved) before any work on the model's demand
   trajectory — the frontend `sectors.ts` textile constants' partial mismatch with Vol.4's printed text is
   a separate, already-flagged issue from anything found in this phase.

### Model implementation candidates (after workbook population + verification), ranked by risk:
5. **INT-05 (biomass NZS phase-out)** — lowest risk: config-value-only edit to an existing key, no code
   change.
6. **INT-02 (RE-procurement trajectory)** — needs one new scenario-keyed config entry plus a small
   `route_co2_intensity()` code change to replace the hardcoded `0.80` constant; the interpolation
   machinery already exists and is reused unchanged.
7. **INT-03 (CBAM carbon-price proxy)** — uses the existing `carbon_price` override key; no code change
   needed, but should only be run with the explicit CBAM-not-CCTS framing and the 2040-horizon caveat from
   §8.3 respected.
8. **INT-04 (SEC/EE trajectory)** — needs a new year-indexed multiplier applied in the per-route,
   per-year loop in `build_lp`; moderate risk of double-counting with route-switching if not carefully
   separated, same caution the cement research raised for its equivalent candidate.
9. **INT-01 (heat-pump route)** — highest implementation effort: a genuinely new route (new `ROUTE_IDS`
   entry, new CO₂-intensity branch, new config block), though conceptually the lowest-risk in terms of
   evidence strength (GEI's single best-evidenced finding in this entire research phase).

### PROJECT_STATE.md update (not performed in this phase):
10. `PROJECT_STATE.md` §3–§6 should be corrected to say `textile_backend_v3.py` (not `_v2.py`) is the live
    backend, and to update the route list from v2's five labels to v3's actual six routes — this was
    discovered as a stale-documentation issue during repository inspection (§2.1), mirroring the cement
    research's equivalent finding, and is out of scope for this research-note task but is flagged here for
    a future session.
