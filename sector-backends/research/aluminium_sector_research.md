# Aluminium Sector Research: Reference Scenarios, Gaps, and Intervention Candidates
**India Transition Lab — Research Phase**
*Author: Niti Lab | Date: 2026-10-26 | Status: COMPLETE (ready for workbook population; model NOT run)*

**Directory placement note:** This file lives at `sector-backends/research/aluminium_sector_research.md`,
mirroring the steel and cement precedents (`steel-transition-model/research/steel_sector_research.md`,
`sector-backends/research/cement_sector_research.md`), not under `aluminium-transition-model/research/`.
Confirmed during repository inspection (§2 below): `D:\niti\combined_backend.py` line 49 imports
`aluminium_backend_v3` (not `_v2`, and not anything under `aluminium-transition-model/`), and
`aluminium-transition-model/` has no `.yaml` config files anywhere in its tree (`src/aluminium_model/`,
`webapp/`, `scripts/` all contain legacy code but no live parameter source). The live aluminium model is
`sector-backends/aluminium_backend_v3.py` + `sector-backends/configs/aluminium_config.yaml`, so the
research note follows that model — exactly the reasoning cement's research applied.

---

## 1. Executive Summary

This document captures the full research phase for extending the India Transition Lab's aluminium
sector model, following the exact methodology used for steel and cement: external sources → reference
scenarios → source assumptions AND reported results (kept separate) → common data format →
cross-source comparison → gap identification → intervention candidates → model feasibility check.
**No model runs were performed in this phase.**

Aluminium is the richest literature set of the four non-steel sectors reviewed to date (CEEW MACC study,
a three-document IAI global-scenario bundle with a machine-readable dataset, and a 96-page NITI 2026
national roadmap — all read in full this session). The single most important technical fact that shapes
this entire sector is the **primary/secondary split**: primary (Hall-Héroult electrolysis, captive-coal-powered
in India) runs 20-21 tCO₂/t, while secondary (scrap remelting) runs 0.4-0.6 tCO₂/t — a ~40-50× difference
that the model already represents as five distinct routes.

**Key findings in brief:**

| Finding | Significance |
|---|---|
| India's aluminium emission intensity is 20-21 tCO₂/t (NITI 2026, current) vs CEEW's 20.88 tCO₂/t (FY2019-20 baseline) vs NITI Vol.4's 23.5 tCO₂/t (2025) — three non-identical "current intensity" figures from three sources, with different base years and scope conventions | Calibration-accuracy observation (mirrors the steel/cement precedent of multiple non-reconcilable baseline figures), not a decarbonisation-lever gap — flagged for the record, not built into an intervention |
| NITI 2026's own three-pillar roadmap is (i) short-term RE-RTC, (ii) **medium-term captive nuclear power** (2030-2040, SMRs/BSRs, target 5% of green power share by 2035), (iii) **long-term CCUS on captive coal power** (2040+) — the model has **no nuclear route at all** and **no CCUS mechanism at all** for aluminium (unlike steel and cement, which already have CCUS at least as a toggle) | The two largest genuinely absent, quantified, India-calibrated levers found in this phase — both require model extension (new route / new route modifier) |
| The model's PFC (perfluorocarbon, from anode effects) and anode-carbon CO₂ values are **static per-route constants** for the full 2024-2070 horizon — the only way they change is by switching routes entirely; no override key exists for a continuous, within-route reduction (e.g. "advanced pot-control analytics" or "automated anode-effect suppression"), which NITI 2026 (Fig 12) and CEEW both treat as a distinct, quantified lever | Genuine model gap, structurally identical to steel's `sec_improvement` absence-pattern for cement, now found a third time for aluminium |
| NITI 2026's own Fig 9 gives a national secondary-share-of-total-production trajectory (18%→50%, 2023→2070) that, applied to NITI's own demand trajectory, implies **~18.5 Mt of secondary production by 2070** — the model's `scrap_supply.available_mt` cap tops out at 9.5 Mt (CPS) / 14.0 Mt (NZS), **below NITI's own implied trajectory even under NZS** | Quantified, India-calibrated, genuine gap; lowest-risk to test since the `scrap_cap_mult` override key already exists and is already wired into the LP |
| Unlike steel (explicit CCTS price range) and cement (explicit 3.62%-intensity-target table), the NITI 2026 **aluminium** roadmap gives **no aluminium-specific CCTS compliance target, baseline year, obligated-entity count, or implied credit price anywhere in the 96 pages read** — CCTS appears only in the abbreviations list and once in passing with no numbers attached | A genuine *absence* of evidence, not a gap to build an intervention from — flagged explicitly as **insufficient evidence**, in contrast to the steel/cement precedent where this same structural question was well-evidenced |

**Recommended candidates (4, plus one explicitly screened out for insufficient evidence):** (1) within-route
PFC/anode-effect reduction trajectory, (2) captive nuclear power as a new primary-aluminium route, (3) CCUS
on captive coal power plants, (4) scrap/secondary supply cap alignment with NITI's own national trajectory,
(5) CCTS-faithful carbon signal — **screened out, insufficient evidence**.

---

## 2. Repository Inspection Summary

### 2.1 Which aluminium model is actually live?

- `PROJECT_STATE.md` (dated 2026-09-01) still describes `aluminium_backend_v2.py` as the port-8002
  backend ("| 8002 | Aluminium | scipy MILP (HiGHS) | `D:\niti\sector-backends\aluminium_backend_v2.py` |",
  and again at "### Aluminium Backend (`aluminium_backend_v2.py`, port 8002)", and in the files-table).
  This is **stale**, confirmed by direct read of `D:\niti\combined_backend.py` line 49:
  `aluminium_app, aluminium_err = _import_app("aluminium_backend_v3")`. `aluminium_backend_v2.py` still
  exists on disk (586 lines, vs v3's 627) but is not what `combined_backend.py` (the service actually
  started by `start_all.ps1`) serves — exactly the same stale-documentation pattern found for
  `cement_backend_v2.py`/`_v3.py` during the cement research phase.
- `D:\niti\aluminium-transition-model\` (`src/aluminium_model/`, `webapp/app/`, `results/`, `scripts/`,
  `tests/`) is legacy. A directory search for `*.yaml`/`*config*` anywhere in this tree returns nothing.
  The `results/` subdirectory contains five old run outputs dated 2026-08-18 and 2026-09-01
  (`mode_a_control`, `mode_b_cps`, `mode_b_nzs` runs) — stale artefacts from before the v3 rewrite, not
  live configuration. No information was found there that is absent from
  `sector-backends/aluminium_backend_v3.py` + `aluminium_config.yaml`.
- This research note therefore treats **`sector-backends/aluminium_backend_v3.py` +
  `sector-backends/configs/aluminium_config.yaml`** as the current model and ignores
  `aluminium_backend_v2.py` and `aluminium-transition-model/`.

### 2.2 What the live model represents

`aluminium_backend_v3.py` is a config-driven **annual LP (scipy HiGHS `milp`, continuous relaxation)**,
2024-2070, matching the structural pattern of the other `_v3` sector backends (cement, textile, fertiliser).
It explicitly implements **three-part CO₂ accounting per route**: (a) electricity CO₂ (captive-coal-specific
or grid-trajectory-based, depending on route), (b) PFC emissions (CF₄+C₂F₆ from anode effects, a process
emission distinct from combustion), (c) anode-carbon CO₂ (from carbon-anode consumption during
electrolysis). This is a genuinely sophisticated feature not found in a typical v2-style backend, and
directly mirrors the IAI/NITI/CEEW sources' own emission taxonomy.

**Routes modelled (5):**

| Route | 2024 existing (Mt) | Capex (USD/t/yr) | Elec. (kWh/t Al) | PFC (tCO₂e/t) | Anode CO₂ (t/t) | Notes |
|---|---|---|---|---|---|---|
| CoalPP-Primary | 3.2 | 2,800 | 14,500 | 1.8 | 1.6 | Captive coal EI 1.20 kgCO₂/kWh (CEA 2022); `max_ramp_mt_yr: 0.15` (effectively no new coal-captive); cutoff 2030 (CPS)/2026 (NZS); `fossil_decline: true` |
| GridPP-Primary | 0.9 | 2,600 | 14,000 | 0.8 | 1.5 | Uses declining grid-EI trajectory (not captive) |
| RE-Primary | 0.0 | 3,400 | 13,500 | 0.5 | 1.4 | Dedicated RE+storage; zero scope-2 CO₂; start 2027 |
| Inert-Anode | 0.0 | 4,200 | 13,000 | 0.0 | 0.0 | Start 2035; PFC and anode CO₂ both zero by stoichiometry (no carbon anode consumed) |
| Secondary-Al | 0.8 | 380 | 700 | 0.0 | 0.0 | 95% energy saving vs primary; scrap-supply-constrained |

**ALLOWED overrides (Lab payload keys actually parsed by `build_lp`):** `carbon_price`, `coal_price_adj`,
`grid_price_adj`, `re_price_adj`, `demand_anchors`, `demand_model`, `capex_by_route`, `green_premium`,
`wacc`, `grid_ei_2070`, `pli_active`, `inert_anode_active`, `secondary_cap_pct`, `scrap_cap_mult`.
**There is no PFC- or anode-improvement-equivalent key** (steel has `sec_improvement`; cement has none
either, confirmed as a gap there) — PFC and anode CO₂ are hardcoded per-route constants, invariant across
years and scenarios. **There is no `ccus`-equivalent key** (steel has `ccus.enabled`) — no route in the
aluminium config has any CCUS-related fields at all. There is no nuclear-power route in `ROUTE_IDS`.

**CPS/NZS are both internal scenario configurations, not external references** — exactly as the steel/cement
precedent requires, introduced here only as the model's own baseline:
- CPS carbon price: $5/tCO₂ (2024) → $100/tCO₂ (2070); NZS: $5 → $175/tCO₂.
- Grid EI: CPS 0.71 kg (2024) → 0.07 kg (2070); NZS 0.71 → 0.01 kg/kWh — both sourced in-config to
  "CEA 2022 CO2 Baseline Database India; IEA India NZS trajectory" (provenance: EXTERNAL).
- Scrap supply (`scrap_supply.available_mt`): CPS 0.85 Mt (2024) → 9.50 Mt (2070); NZS 0.85 → 14.0 Mt.
  Config comment: "NZS higher: accelerated collection programs + import scrap under policy."
- Demand: **six** named trajectories exist (`niti`, `model_fitted`, `india_policy`, `international`,
  `high_ev`, `efficiency_driven`) — more than cement's five and steel's two-scenario-only approach. The
  `niti` trajectory is explicitly sourced to "NITI Aayog Sectoral Insights: Industry Vol.4 (Feb 2026), Fig
  3.12 + p.75 text" (2024: 4.4 Mt → 2070: 38 Mt) — a **different NITI document** from the NITI 2026
  Aluminium Roadmap (REF-012) reviewed as a primary source this session (see §6.1 for the resulting
  three-way comparison, which turns out to be a near-match, unlike cement's three-way conflict).
- `vol4_reference.co2_intensity_tco2_per_t_al`: 2024: 23.5 → 2030: 10.0 → 2070: 0.5 tCO₂/t Al — used as
  a reported target/benchmark, not wired into the LP's constraints (same pattern as cement's
  `vol4_reference`).

### 2.3 Calibration observations (not literature gaps — flagged for the record)

- **Three non-identical "current emission intensity" figures circulate across the sources already in the
  repository plus this session's reads:** NITI Aayog Vol.4 (REF-004, pre-existing in `data_extraction.xlsx`
  as `QO-REAL-031`): **23.5 tCO₂/t aluminium in 2025**. NITI 2026 Aluminium Roadmap (REF-012, this
  session): **20-21 tCO₂/t** (current, no single base year stated — Suman Bery's foreword message and
  Fig 10 both state "20-21"). CEEW 2024 (REF-010, this session): **20.88 tCO₂/t, FY2019-20 baseline**
  (chosen specifically "to negate the skewing effects of the post-pandemic energy markets" per the source's
  own text). These three figures are close enough to be directionally consistent (all cluster around
  20-23 tCO₂/t) but are not from the same base year or necessarily the same system boundary (Vol.4's 2025
  figure vs CEEW's FY2019-20 vs the roadmap's unstated "current"), so none should be silently substituted
  for another. This is noted for the record, in the same spirit as the cement research's GAP-REAL-002
  cross-reference, but **not escalated to an intervention** since all three support the same qualitative
  conclusion (India ~1.3-1.5× the global average) rather than conflicting on it.
- **Demand trajectories nearly match, unlike cement's three-way conflict:** the model's `niti` trajectory
  (sourced to Vol.4, 2070: 38 Mt) and the NITI 2026 Aluminium Roadmap's own total-demand figure (2070: 37
  Mt, preface) differ by only ~3%, and the roadmap's **primary-production-only** figure (4.1 Mt 2023 →
  18.6 Mt 2070, 3.3%/yr) is a *different quantity* from total demand (both primary and secondary) by
  construction, since secondary is explicitly projected to reach 50% of the total by 2070. This is the
  single most important interpretation caveat in this phase: **"India aluminium demand" (37-38 Mt by 2070)
  and "India primary aluminium production" (18.6 Mt by 2070) are not the same number**, and a source or a
  reader conflating them would materially misstate the primary/secondary split. The model's config
  correctly treats `demand_trajectories` as *total* demand (both primary and secondary compete for it via
  the LP), consistent with this. No intervention is needed here — this is a definitional note for anyone
  extending the demand-comparison tables in future research.
- **NITI 2026's own text states explicitly** (Fig 3 caption) that *"[there is] very low scope for further
  decarbonisation of secondary aluminium — growth of metals recycling industry not covered under scope of
  the committee."* I.e. NITI's own working group deliberately did not deep-dive into secondary-route
  decarbonisation technology, only its *supply growth*. This caveat is carried into Gap/Intervention
  INT-04 (§8.4) below.

---

## 3. Sources Reviewed

### 3.1 Primary Sources (Downloaded + Fully Read, this session)

| Ref_ID (existing register) | Title | Year | Pages Read | Provenance |
|---|---|---|---|---|
| REF-010 | Evaluating Net-zero for the Indian Aluminium Industry: MACC of Carbon Mitigation Technologies | Apr 2024 | 1-22 full text + references (30 pp total incl. covers) | EXTERNAL, India-specific, National |
| REF-011 | Aluminium Sector Greenhouse Gas Pathways to 2050 (IAI bundle: Report, Exec Summary, Data Calculation, Dataset) | Sep-Oct 2021 | All 3 PDFs read in full (3+2+2 pp); dataset xlsx structure inspected (4 sheets, not line-by-line extracted) | EXTERNAL, Global, Industry association |
| REF-012 | Roadmap for Aluminium Sector Decarbonisation | Jan 2026 | 1-96, full text (all chapters, annexures, and references) | EXTERNAL, India-specific, National, Government (NITI Aayog + WRI India) |

All three were already pre-registered in `reference_data_workflow/source_register.xlsx` with
`Content_Review_Status = "Not reviewed"` by a prior session (2026-09-27 audit, "phase1-agent"); this phase
performs the actual full read and extraction, matching the cement precedent exactly (REF-008/REF-009 were
in the same pre-registered-but-unread state before that research phase).

### 3.2 IAI dataset structure (xlsx, inspected not fully extracted)

`IAI_2021_1.5_Degree_Scenario_Dataset.xlsx` contains 4 sheets: `1.5` (66 rows), `B2DS` (65 rows), `BAU`
(69 rows), `Historical` (60 rows) — each headed "Table 1: [Scenario] GHG Budget Aluminium Sector" and
structured as year-by-year series (consistent with the figures already extracted from the PDF report and
exec summary, which give the same headline numbers — e.g. 2018 baseline 1,095 Mt CO₂e, 2050 B2DS 250 Mt
CO₂e, 2050 1.5DS 53 Mt CO₂e). This machine-readable bundle is noted as available for future, more granular
extraction (e.g. a full global production/emissions time series per year) if a future session needs it;
this phase relied on the PDF-reported headline figures, which are sufficient for the cross-comparison in §6.

### 3.3 Secondary sources cited *within* the three primary documents (not independently fetched, per task scope)

| Source cited | Appears in | What it's cited for |
|---|---|---|
| McKinsey MineSpans / Aluminium Decarbonisation Pathway Model Q2 2024 | NITI 2026, §2.1-2.1.2 | Global demand/supply by production-type (grey primary, low-CO₂ primary, ultra-low-CO₂ primary, green/grey secondary), 2020-2040 |
| CRISIL 2022, "Assessment of the Secondary Industry in India" | NITI 2026, §2.5 | India's current recycling rate (30%: 18% organised + 12% unorganised) |
| BEE 2023, "Impact of Energy Efficiency Measures for FY2021-22" | NITI 2026, §3.3.1 | PAT cycle energy-intensity targets/achievements for Hindalco, Vedanta Jharsuguda-1/2, NALCO |
| CEA 2024, "Techno-Economic Analysis of RE-RTC Supply" | NITI 2026, §3.2.1, Table 1 | PHS vs BESS cost/lifetime/yield comparison for RE-RTC backup storage |
| Elango et al. 2023 / Nitturu et al. 2023 (CEEW steel/cement MACC studies) | CEEW 2024, §4.1-4.2 | CEEW's own aluminium-refining and aluminium-smelting EE abatement costs are explicitly *borrowed by analogy* from the authors' own prior steel and cement MACC studies, due to "a lack of data regarding the efficacy of specific energy efficiency measures in the context of alumina refineries" — CEEW states this limitation explicitly, not silently |
| IPCC 2006 Guidelines Vol.3 Ch.4 | aluminium_config.yaml (not an external doc read this session, but cited in-config) | PFC emission factors (Tier 1 default), already used as the model's own provenance tag for CoalPP-Primary's PFC value |

---

## 4. Reference Scenarios Defined

### 4.1 Existing Model Scenarios (Internal — not a source)

| Scenario_ID | Name | Carbon signal | Demand default (2024→2070) | Grid EI (2024→2070) | Scrap cap (2024→2070) |
|---|---|---|---|---|---|
| SCEN_CPS | Current Policy Scenario | $5→$100/tCO₂ | niti: 4.4→38 Mt | 0.71→0.07 kg/kWh | 0.85→9.50 Mt |
| SCEN_NZS | Net Zero Scenario | $5→$175/tCO₂ | niti: 4.4→38 Mt (same anchors) | 0.71→0.01 kg/kWh | 0.85→14.0 Mt |

### 4.2 External Reference Scenarios

| Scenario_ID | Source | Name | Scope | Carbon/policy instrument |
|---|---|---|---|---|
| SC-IAI-001 | REF-011 | Business as Usual (BAU) | Global, aluminium | No additional policy; emissions 1.1 Gt (2018) → 1.6 Gt (2050) |
| SC-IAI-002 | REF-011 | 1.5 Degree Scenario (1.5DS) | Global, aluminium | IEA Net-Zero-by-2050-aligned; no explicit carbon price — least-cost technology deployment to hit a sector GHG budget (53 Mt CO₂e by 2050) |
| SC-IAI-003 *(new, this session)* | REF-011 | Beyond 2 Degrees Scenario (B2DS) | Global, aluminium | IEA B2DS-aligned; sector budget 250 Mt CO₂e by 2050 (171 Mt direct process + 8 Mt smelting-electricity + 69 Mt IAI-estimated mining/non-CO₂/transport/ancillary) |
| SC-CEEWAL-001 *(new, this session)* | REF-010 | Net-zero MACC Trajectory | India, aluminium (primary only; plant-boundary Scope 1+2) | No single carbon price; marginal-abatement-cost-ordered technology deployment from 20.88 → 0 tCO₂/t, FY2019-20 baseline |
| SC-ALUMR-001 | REF-012 | Business as Usual (roadmap baseline) | India, national | No policy intervention; emissions 83 MtCO₂e (2023) → 376 MtCO₂e (2070) |
| SC-ALUMR-002 *(new, this session)* | REF-012 | "Prioritised Solutions" pathway (unnamed in source) | India, national | Phased: short-term RE-RTC (to 2030) → medium-term nuclear (2030-2040) → long-term CCUS on captive coal (2040+); target green-power share 3% (2030) → 20% (2035, 15pp RE-RTC + 5pp nuclear) |

---

## 5. Common Parameter Framework

| Parameter | Model key | Unit | CPS 2070 | NZS 2070 | IAI 1.5DS 2050 (global) | IAI B2DS 2050 (global) | NITI 2026 (India, current→2070) |
|---|---|---|---|---|---|---|---|
| Primary production | `existing_mt`/LP output | Mt/yr | model output | model output | 68 | 81 | 4.1 (2023) → 18.6 (2070) |
| Secondary production | `existing_mt`/LP output | Mt/yr | model output | model output | 81 (68 post-consumer + 13 pre-consumer) | — | 50% of total by 2070 (vs 18% in 2023) |
| Emission intensity, primary | model output | tCO₂e/t Al | model output | model output | 0.5 (2050) | 2.5 (2050) | 20-21 (current) |
| Emission intensity, secondary | model output | tCO₂e/t Al | model output | model output | 0.1 (2050) | 0.2 (2050) | 0.4-0.6 (current; CEEW sources this figure, not the roadmap) |
| Scrap/secondary supply cap | `scrap_supply.available_mt` | Mt/yr | 9.50 | 14.0 | n/a (global, not India) | n/a | ~18.5 Mt implied by Fig 9 × preface demand (2070) |
| Carbon price / signal | `carbon_price_usd_per_tco2` | USD/tCO₂ | $100 | $175 | not a single figure (least-cost optimisation) | not a single figure | **not given for aluminium specifically** (CCTS mentioned once, no numbers) |
| Grid/captive power EI | `electricity.grid_ei_tco2_per_kwh` | tCO₂/kWh | 0.00007 | 0.00001 | — | — | India currently 99% coal-fed captive power (vs global avg. 56% coal) |
| CCUS (on power generation) | **ABSENT** | — | — | — | Mentioned qualitatively only (Pathway 1, electricity decarbonisation) | Mentioned qualitatively only | Long-term (2040+) pillar; 8.77 MtCO₂ abatable (CEEW), $50-90/tCO₂ (CCS) to ~$480/tCO₂ (CCU, implied) |
| Nuclear power | **ABSENT** | — | — | — | Not discussed | Not discussed | Medium-term (2030-2040) pillar; capacity factor 90%; 5pp of a 20% green-power-share target by 2035 |
| PFC (within-route trajectory) | **ABSENT** (static per route) | tCO₂e/t Al | CoalPP: 1.8 (fixed) | CoalPP: 1.8 (fixed) | Direct-process intensity: -93% by 2050 vs 2018 (1.5DS) | -58% (B2DS) | Bundled into an 11% smelting-stage abatement potential (not isolated) |

Where a cell says "not given" or "not a single figure," no value has been estimated or interpolated to fill it.

---

## 6. Cross-Reference Comparison Table

### 6.1 Demand / Production Trajectory

| Year | Model `niti` (CPS/NZS, total) | IAI global (BAU/B2DS/1.5DS, total) | NITI 2026 Roadmap total demand | NITI 2026 Roadmap **primary only** |
|---|---|---|---|---|
| 2018/2020 | — | 95 Mt (2018, 64 primary + 31 secondary) | — | — |
| 2023/2024 | 4.4 Mt | — | 4-5 Mt (Fig 8: "5") | 4.1 Mt |
| 2030 | 9.0 Mt | — | 9 Mt | — |
| 2040 | 20.0 Mt | 142 (BAU) | 18 Mt | — |
| 2050 | 29.0 Mt | — | 28 Mt | — |
| 2070 | 38.0 Mt | n/a (IAI horizon ends 2050) | 37 Mt | 18.6 Mt |

**Finding:** The model's `niti` trajectory (Vol.4-sourced, 38 Mt @2070) and the NITI 2026 Aluminium
Roadmap's own total-demand figure (37 Mt @2070) are close enough (~3% apart) that **no intervention is
proposed to reconcile them** — unlike cement's three-way, ~200 Mt-apart conflict. The genuinely important
distinction instead is total demand (37-38 Mt) vs primary-only production (18.6 Mt) — see §2.3. IAI's
global figures (95 Mt in 2018, growing "up to 80% by 2050" per the Exec Summary) are not India-specific
enough to cross-check India's demand anchors directly, consistent with the steel/cement precedent that
global IEA/IAI totals can confirm *direction* but not arbitrate between India-specific figures.

### 6.2 Emission Intensity Trajectory (Primary Aluminium)

| Year | Model CPS/NZS | IAI 1.5DS (global) | IAI B2DS (global) | NITI 2026 (India, current) | CEEW 2024 (India, FY19-20 baseline) |
|---|---|---|---|---|---|
| 2018/2019-20 | — | 16.1 (2018) | 16.1 (2018) | — | 20.88 |
| current/2025 | model output (CPS 2024 implied from vol4_reference: 23.5) | — | — | 20-21 | 20.88 |
| 2050 | model output | 0.5 | 2.5 | not given | not given |
| 2070 | model output (`vol4_reference`: 0.5) | n/a | n/a | — | — |

**Gap/calibration note:** The global IAI figure for 2018 (16.1 tCO₂e/t Al, primary) is *lower* than all
three India-specific current-intensity figures (20-23.5), directly consistent with NITI's own framing that
India is "significantly higher than the global average" because of its near-total captive-coal dependence
(99% vs global 56%, per NITI Fig 20). This is confirmatory, not conflicting, across all four sources. The
`vol4_reference` 2024 anchor of 23.5 tCO₂/t embedded in the model's config is the only one of the three
India-current-intensity figures actually wired as a reported benchmark in the LP's results — the other two
(NITI 2026's "20-21" and CEEW's "20.88") are not cited in the model config at all, since both were
published/reviewed after the config's `vol4_reference` block was written.

### 6.3 Electricity Source Mix and Captive-vs-Grid Treatment

| Source | India coal share of Al-sector power | Global coal share | Key implication |
|---|---|---|---|
| Model (config) | CoalPP-Primary uses fixed captive-coal EI (1.20 kg/kWh); GridPP-Primary uses declining grid-EI trajectory | n/a (India-only model) | Two routes already separate captive-coal from grid-sourced primary production — directionally matches both external sources |
| NITI 2026 (Fig 20) | **99%** | 56% (world ex-China), 24% (World ex-China column reads differently per region) | India is the most coal-dependent major aluminium producer in NITI's own regional comparison table (vs e.g. South America 17% coal/81% hydro, CIS 6% coal/94% hydro) |
| CEEW 2024 | "100%" assumed for baseline-emissions calculation purposes (simplifying assumption, explicitly stated) | n/a | CEEW's baseline methodology assumes all CPP electricity is coal-sourced for the FY19-20 baseline year — a modelling simplification, not necessarily literally 100% in reality, but directionally consistent with NITI's 99% figure |

**Non-gap:** The model's CoalPP-Primary vs GridPP-Primary split, and the captive-specific emission factor
(1.20 kgCO₂/kWh, CEA 2022-sourced) vs grid-trajectory treatment, is **already well calibrated** to both
external sources' emphasis on captive coal power as the dominant national characteristic. No intervention
needed here.

### 6.4 CCUS

| Source | CCUS for aluminium | Capture rate | Cost | Timing/pilot scale |
|---|---|---|---|---|
| Model (CPS/NZS) | **ABSENT** — no `ccus` key, no route field for it | — | — | — |
| IAI (global) | Mentioned qualitatively only, under "Pathway 1: Electricity decarbonisation" — "decarbonised power generation and the deployment of CCUS offer the most significant opportunity" | Not quantified | Not quantified | Not quantified |
| NITI 2026 (India) | Long-term pillar (2040+); CCUS on **captive coal power plants** specifically (not on smelter process emissions) | Not quantified in the roadmap itself | Not quantified in the roadmap itself | A "pilot-scale CCUS demonstration" is recommended but **no MTPA pilot target is given** (contrast: cement's NITI roadmap gave an explicit 0.67 MTPA National CCUS Mission pilot target for cement specifically) |
| CEEW 2024 (India) | CCS and CCU both modelled in the MACC, applied to alumina-refining thermal emissions and captive-smelting electricity emissions | 85-90% (stated as a general CCUS parameter) | CCS: scenarios at USD 50/tCO₂ and USD 90/tCO₂ tested (Fig ES3); CCU appears as the second-most-expensive MAC-curve bar, roughly on par with carbon offset (~$480/tCO₂ implied from Fig ES2's cumulative curve, not stated as a single number in text) | CAPEX: USD 3.3bn (CCS) / USD 4.2bn (CCU) nationally, for 8.77 MtCO₂/yr of captured CO₂ (combined alumina-refining + smelting scope) |

**Gap:** CCUS is a genuine, quantified (via CEEW's cost data), India-calibrated-pillar (via NITI's roadmap
structure) gap — the model represents none of it. Unlike cement's precedent (where CCUS already existed as
a route and only its *ramp realism* was the gap), aluminium's gap is CCUS's **complete absence**, closer to
steel's original INT-03 finding before that was implemented. See INT-03 (§8.3).

### 6.5 Nuclear Power

| Source | Nuclear for aluminium | Capacity factor | Cost | Timing |
|---|---|---|---|---|
| Model (CPS/NZS) | **ABSENT** — no nuclear route, no related override key | — | — | — |
| IAI / CEEW | Not discussed in either source | — | — | — |
| NITI 2026 (India) | **Medium-term (2030-2040) pillar** — the roadmap's #1 recommended lever after short-term RE-RTC; three deployment models (SMR/BSR near-site, group-captive large reactor, PPA/open-access); SHANTI Act 2025 opens the sector to private participation; BARC's BSMR-200 (200 MW) cited as an indigenous design target | 90% | **Not quantified anywhere in the 96-page roadmap** — no $/kWh, $/MWh, or capex figure for nuclear generation is given, a notable gap *in the source itself* | Target: nuclear contributes 5 percentage points of a 20% total green-power-share target by 2035 |

**Gap:** This is the single largest, most clearly India-specific, most explicitly prioritised (NITI's own
roadmap puts it second of three pillars) lever found in this phase, and the model represents **zero** of
it. However, the source itself does not supply a cost figure, which materially constrains how the
intervention can be quantified (see INT-02, §8.2, and the explicit caveat there).

### 6.6 Scrap / Secondary Supply

| Year | Model CPS cap | Model NZS cap | NITI 2026 implied secondary production (Fig 9 share × preface demand) | IAI global secondary (1.5DS) |
|---|---|---|---|---|
| 2023/2024 | 0.85 Mt | 0.85 Mt | ~0.9 Mt (18% × 5 Mt) | 31 Mt (2018, global) |
| 2030 | 1.40 Mt | 1.60 Mt | ~2.8 Mt (31% × 9 Mt) | — |
| 2040 | 3.00 Mt | 4.00 Mt | ~7.4 Mt (41% × 18 Mt) | — |
| 2050 | 4.80 Mt | 7.00 Mt | ~12.6 Mt (45% × 28 Mt) | — |
| 2070 | 9.50 Mt | 14.0 Mt | ~18.5 Mt (50% × 37 Mt) | 81 Mt (2050, global 1.5DS) |

**Gap:** Both model scenarios undershoot NITI's own implied national secondary-production trajectory from
~2040 onward, and the gap widens to 2070 (CPS undershoots by ~48%, NZS by ~24%). This is the strongest,
most directly quantifiable, lowest-implementation-risk gap found in this phase. See INT-04 (§8.4) — with
the explicit caveat from §2.3 that NITI's own committee did not deep-dive into the *mechanism* by which
this secondary share would be achieved (collection infrastructure, import scrap policy, EPR mandates are
all recommended qualitatively, not quantitatively costed).

### 6.7 Within-Route PFC / Smelting Energy-Efficiency Levers

| Source | Lever | Quantified reduction potential | Cost | Model treatment |
|---|---|---|---|---|
| NITI 2026 (Fig 12) | "Advanced Analytics to reduce NCC [non-compliance costs / anode effects]," "Enhancement of potline/pot-feeding system with automated controls," "Cell operation optimisation" | Bundled into an **11% total smelting-stage abatement potential** (which also includes inert-anode retrofit, natural-gas anode baking, high-temp carbothermic reduction, and carbochlorination — not separable into a PFC-only figure in the source) | Not isolated | **No equivalent key** — PFC and anode CO₂ are static per-route constants |
| CEEW 2024 | "Cell operation optimisation," part of the 18%/14%-inert-anode-inclusive "Energy efficiency — aluminium smelting" MAC-curve bucket, MAC ≈ -$25.64/tCO₂ (negative, i.e. cost-saving) | Part of an 18% smelting-stage reduction (14 percentage points of which CEEW attributes specifically to inert-anode retrofit) | Negative (cost-saving) | Same gap |
| IAI (global) | Not broken out as a distinct lever; folded into "direct process" emissions, which the 1.5DS requires to fall 93% by 2050 vs 2018 | -93% (1.5DS) / -58% (B2DS), direct-process-intensity only, global | Not quantified | Same gap |

**Gap:** Confirmed, genuine, but **the magnitude is not independently quantifiable from any single source**
— every source bundles the "within-route PFC/anode-effect control" lever together with route-switching
levers (inert anode) or other smelting-stage measures (fuel switching for anode baking, which doesn't apply
to electrolysis PFC at all). Any quantitative scenario built from this evidence must say explicitly that it
is assuming an isolated sub-share of the bundled figure, not reading one off a source. See INT-01 (§8.1).

---

## 7. Gap Analysis

### 7.1 Gap Candidates — Validated Through Comparison Chain

| Gap_ID | Parameter | Gap type | Key difference | Model treatment | Disposition |
|---|---|---|---|---|---|
| GAP-ALU-001 | Within-route PFC / anode-effect reduction trajectory | Technology-representation gap | NITI: bundled 11% smelting-stage potential (non-isolable); CEEW: cell-operation-optimisation MAC bucket (negative cost); IAI: -93%/-58% direct-process intensity (global, bundled); Model: PFC and anode CO₂ are static per-route constants, no time trajectory | No override key exists; only full route-switch changes these values | **INT-01** (evidence bundled — flagged explicitly) |
| GAP-ALU-002 | Captive nuclear power as a primary-aluminium route | Technology absence (new route) | NITI: explicit medium-term (2030-2040) #1-after-RE-RTC pillar, 90% capacity factor, 5pp of a 20% green-power-share target by 2035, three deployment models, SHANTI Act 2025 regulatory opening; Model: zero representation | No route, no override key | **INT-02** (cost data absent even in source — flagged) |
| GAP-ALU-003 | CCUS on captive coal power | Technology absence (new route modifier) | NITI: long-term (2040+) pillar, pilot-scale recommended (no MTPA target given); CEEW: quantified CCS ($50-90/tCO₂, 8.77 MtCO₂ abatable, $3.3bn capex) and CCU (higher cost) MAC data; Model: zero representation, no `ccus` key (unlike steel which has one) | No route modifier, no override key | **INT-03** |
| GAP-ALU-004 | Scrap/secondary supply cap vs NITI's own national secondary-share trajectory | Scenario gap (ramp-rate/cap mismatch) | NITI Fig 9: 18%→50% secondary share of total production by 2070, implying ~18.5 Mt secondary by 2070; Model CPS cap: 9.5 Mt (48% short); NZS cap: 14.0 Mt (24% short) | `scrap_cap_mult` override **already exists** and is already wired to the LP constraint | **INT-04** (lowest risk — existing key) |
| GAP-ALU-005 | Carbon market mechanism (CCTS) for aluminium | Methodological / evidentiary absence | No aluminium-specific CCTS target, baseline year, entity count, or price is given anywhere in REF-012 (96 pp read in full); REF-010 and REF-011 do not mention CCTS at all | `carbon_price` key exists (absolute $/tCO₂, same structural mismatch pattern as steel/cement *if* CCTS numbers existed) | **INT-05 — SCREENED OUT, insufficient evidence** |

### 7.2 Non-Gaps (Model Already Covers)

| Parameter | Initial hypothesis | Verdict | Reason |
|---|---|---|---|
| Primary vs secondary route distinction | Thought this might be a single blended route (as in some simpler backends) | **NOT A GAP** | Model already has 5 explicit routes cleanly separating CoalPP/GridPP/RE/Inert-Anode primary from Secondary-Al, each with its own capex/PFC/anode/elec parameters — this is the sector's single most important distinction and it is fully represented |
| Three-part CO₂ accounting (electricity / PFC / anode) | Thought PFC might be lumped into a generic "process emissions" bucket | **NOT A GAP** | `route_co2_intensity()` explicitly separates electricity CO₂, PFC (tCO₂e/t, GWP pre-applied), and anode-carbon CO₂ as three additive terms — more granular than CEEW's own MACC treatment, which does not separate PFC from other process emissions in its baseline chart |
| Captive coal vs grid power distinction | Thought the model might use one blended electricity-EI trajectory for all primary routes | **NOT A GAP** | CoalPP-Primary uses a fixed captive-coal EI (1.20 kg/kWh, CEA-sourced); GridPP-Primary uses the declining grid trajectory — directly matches NITI's own emphasis (Fig 19/20) that captive-vs-grid is the first-order determinant of emission intensity |
| Inert-anode route existence and timing | Thought inert anode might be entirely absent, as nuclear/CCUS are | **NOT A GAP** | `Inert-Anode` route exists with `start_year: 2035`, capex $4,200/t, correctly zeroed PFC and anode-carbon CO₂ by stoichiometry — timing is consistent with NITI's TRL-7-but-not-yet-commercial-at-scale framing and IAI's "ultra-low CO₂" primary-aluminium category appearing from ~2030 onward globally |
| Demand/production trajectory to 2070 | Thought this might show the same ~200 Mt-scale three-way conflict found for cement | **NOT A GAP** (minor calibration note only, §2.3) | Model's `niti` trajectory (38 Mt @2070) and the NITI 2026 Roadmap's own total-demand figure (37 Mt @2070) differ by only ~3% — materially different from cement's situation |

---

## 8. Intervention Shortlist

Four candidates are recommended for implementation, plus one explicitly screened out for insufficient
evidence (shown for completeness and methodological transparency, following the task's instruction to
report a disposition category of "insufficient evidence" rather than silently omitting a considered
candidate).

---

### INT-01: Within-Route PFC / Anode-Effect Reduction Trajectory

**Hypothesis:** The model's PFC (tCO₂e/t Al) and anode-carbon-CO₂ (t/t Al) values are fixed constants per
route for the entire 2024-2070 horizon. Both NITI 2026 and CEEW 2024 treat continuous improvement in
anode-effect frequency/duration (via automated pot-feeding controls, predictive analytics, cell-operation
optimisation) as a distinct, deployable lever *within* the existing Hall-Héroult routes — separate from
switching to the Inert-Anode route altogether. Testing a within-route PFC-reduction trajectory would
isolate how much of the model's current trajectory is an artefact of the all-or-nothing route-switch
mechanism versus a genuinely available incremental lever.

**Evidence:**
- NITI 2026, Fig 12: aluminium smelting has "~11%" total abatement potential, including "Advanced
  Analytics to reduce NCC," "Enhancement of potline/pot-feeding system with automated controls," alongside
  inert anode, natural-gas anode baking, high-temperature carbothermic reduction, and carbochlorination —
  **not separable into a PFC-only percentage** in the source.
- CEEW 2024, Fig 10/ES1: "Cell operation optimisation" is one line item within an "18% Energy
  efficiency-Aluminium smelting" MAC-curve bucket (of which "Retrofit with inert anodes" is a separate,
  larger sub-component at -2.9 tCO₂/t of the -10.14 total bucket reduction); overall aluminium-smelting EE
  MAC ≈ -USD 25.64/tCO₂ (cost-saving).
- IAI 2021 Data Calculation doc: global direct-process emission intensity must fall 93% (1.5DS) or 58%
  (B2DS) by 2050 vs 2018 — a global, bundled figure that includes both route-switching and within-route
  improvement.
- Gibbs et al. 2000 (cited in NITI 2026, Fig 1 caption) establishes that PFC quantity depends specifically
  on anode-effect frequency/duration — the physical mechanism that automated pot-control technology
  targets, independent of anode-material choice.

**Quantitative scenario (illustrative — explicitly an assumption, not read from a source):**

| Variant | PFC reduction by 2040 (within-route, vs 2024 route value) | PFC reduction by 2070 | Rationale |
|---|---|---|---|
| PFC_Model_Baseline (=current) | 0% (static) | 0% (static) | Existing behaviour |
| PFC_NITI_Bundled_Conservative | -15% | -25% | Treats roughly a third of NITI's bundled 11% smelting-stage potential as attributable to non-route-switch, non-fuel-switch levers (pot control + cell optimisation specifically) — **this fraction is an assumption, flagged as such, not a source-stated figure** |
| PFC_IAI_Pace | -40% (interpolated toward 2050 target) | -60% | Applies the IAI 1.5DS *global* direct-process-intensity decline pace (-93% by 2050 vs 2018) proportionally to the horizon, acknowledging this bundles far more than PFC alone and is likely an over-estimate if applied to PFC in isolation |

**Model parameter mapping:** No existing override key. **Model extension required**: analogous to steel's
`sec_improvement` — would need a new scenario-keyed, year-indexed multiplier on `pfc_tco2e_per_t_al` and
(optionally, separately) `anode_co2_t_per_t_al` per route, read inside `route_co2_intensity()` in place of
the current static `rc.get("pfc_tco2e_per_t_al", 0.0)` lookup.

**Disposition:** **ADDITIONAL-INTERVENTION**, with the explicit caveat that no source gives a PFC-isolated
percentage — any quantitative variant built from this evidence must state its decomposition assumption
up front, as done above, rather than presenting it as source-derived.

---

### INT-02: Captive Nuclear Power as a New Primary-Aluminium Route

**Hypothesis:** NITI 2026 names captive nuclear power (SMRs, Bharat Small Reactors, group-captive large
reactors, or open-access PPAs with upcoming plants) as its medium-term (2030-2040) decarbonisation pillar
— ranked second only to short-term RE-RTC, and ahead of long-term CCUS. The model has no nuclear route at
all. Adding one tests whether a realistic nuclear-powered primary-aluminium option materially changes the
LP's optimal route mix in the medium term, where RE-Primary's land/intermittency constraints and
CoalPP-Primary's cutoff year leave a potential gap.

**Evidence:**
- NITI 2026 §4.2/§3.4.2(B): three concrete deployment mechanisms — (i) SMRs/BSRs (Bharat Small Reactors,
  220 MW PHWR) sited near industrial clusters; (ii) group-captive model for large reactors (minimum 26%
  ownership, 51% annual offtake, per prevailing captive-consumer norms); (iii) long-term PPAs or open
  access from upcoming nuclear plants.
- NITI 2026, Fig 21 (Table of smelter electricity decarbonisation archetypes): conventional nuclear
  reactor capacity factor 90%, "C" (commercialised) readiness; SMR capacity factor 90%, "P" (pilot-stage)
  readiness — both rated as "highly applicable" for 100% of smelter load.
- The Sustainable Harnessing and Advancement of Nuclear Energy for Transforming India (SHANTI) Act, 2025
  (cited throughout NITI 2026 Ch.4) — opens nuclear power plant ownership/operation and fuel fabrication
  to private companies and JVs for the first time, directly enabling captive industrial nuclear generation.
- BARC's 200 MW Bharat Small Modular Reactor (BSMR-200), explicitly designed "for repurposing thermal
  power plants and establishing captive power plants in energy-intensive hard-to-abate industries" (NITI
  2026 §4.2), budget-announced for deployment by 2033.
- NITI 2026's explicit target: nuclear contributes 5 percentage points of a 20% total green-power-share
  target by 2035 (the remaining 15pp from RE-RTC).

**Critical evidence gap, stated explicitly:** **No $/kWh, $/MWh, or capex-per-tonne-aluminium figure for
nuclear power is given anywhere in the 96-page NITI 2026 roadmap.** This is a gap *in the source itself*,
not something this research phase can resolve without pulling in a different, independently-sourced
nuclear-cost reference (e.g. a Department of Atomic Energy or NPCIL cost disclosure), which was out of
scope for this phase (the task instructed working from the four provided aluminium sources only).

**Quantitative scenario (illustrative — capex is a placeholder pending the gap above, flagged explicitly):**

| Parameter | Value | Source / status |
|---|---|---|
| Nuclear-Primary entry year | 2032 | Mid-point of NITI's stated 2030-2040 medium-term window |
| Capacity factor | 0.90 | NITI 2026 Fig 21 |
| Elec. consumption | 13,500-14,000 kWh/t Al | Assume parity with existing primary routes (no source-given change) |
| PFC / anode CO₂ | Unchanged from standard Hall-Héroult routes (1.4-1.8 / 1.4-1.6) unless paired with Inert-Anode | Electrolysis chemistry is route-power-source-independent; only the elec_ei term changes |
| elec_ei_tco2_per_kwh | 0.0 (nuclear is zero-carbon generation) | Standard treatment, consistent with how RE-Primary is already coded |
| Capex (USD/t Al/yr) | **NOT SPECIFIED — flagged gap, no source value available** | — |
| Target ramp (implied from NITI's green-power-share language) | ~5% of green power share by 2035 — **does not translate directly to Mt/yr of production without an additional assumption about what "green power share" is measured against** | Flagged ambiguity |

**Model parameter mapping:** **REQUIRES MODEL EXTENSION** — a new route entry in `aluminium_config.yaml`
(`routes.Nuclear-Primary`) and a corresponding addition to `ROUTE_IDS` (derived automatically from the
config's `routes` dict, so no code change needed there) plus the standard capex/opex/PFC/anode fields. No
existing override key covers this.

**Disposition:** **ADDITIONAL-INTERVENTION** — highest novelty and most clearly prioritised by the source
of any candidate in this phase, but implementation should wait on sourcing an external nuclear-generation
cost figure before any model run, since NITI's own roadmap does not supply one.

---

### INT-03: CCUS on Captive Coal Power

**Hypothesis:** NITI 2026's long-term (2040+) pillar is CCUS retrofit on captive coal power plants
specifically (not on smelter process emissions, which NITI treats as a separate, shorter-term lever via
inert anodes). CEEW 2024 provides India-specific CCUS cost data (CCS and CCU separately) that the model
currently has no mechanism to represent at all — unlike steel, which already has a `ccus.enabled` key.

**Evidence:**
- NITI 2026 §4.3: "Long-term use of CCUS can play a crucial role in the long-term decarbonisation of
  coal-based captive power plants... immediate support is required for the establishment of at least a
  pilot-scale CCUS project." **No MTPA pilot target is given** (contrast with NITI's own cement roadmap,
  which specified a 0.67 MTPA National CCUS Mission pilot target for cement specifically) — this is
  flagged as weaker quantification than the cement precedent.
- CEEW 2024 Fig ES2/ES3: CCS and CCU scenarios tested at USD 50/tCO₂ and USD 90/tCO₂ (CCS) respectively,
  with CCU appearing as one of the two most expensive levers on the MAC curve (alongside carbon offset via
  afforestation). CO₂ capture efficiency stated at 85-90% (standard assumption, matches steel's treatment).
- CEEW 2024 §6.1/6.2: CAPEX for a national-scale CCS deployment (8.77 MtCO₂/yr captured, combined alumina
  refining + aluminium smelting scope) estimated at INR 25,441 crore (~USD 3.3bn); CCU at INR 31,523 crore
  (~USD 4.2bn). These are **aggregate national figures**, not a per-route $/tCO₂-captured or $/t-Al unit
  cost ready for direct LP plug-in — a unit-cost derivation would be needed before implementation (flagged,
  not performed here, consistent with "do not invent numbers").
- CEEW's recommendation explicitly separates CCS-on-electricity (addresses the 76%-of-baseline
  electricity-CO₂ share) from CCS/CCU-on-alumina-refining-thermal-emissions — the model's CoalPP-Primary
  route's electricity-CO₂ term is the natural target for the smelting-side CCUS lever.

**Quantitative scenario:**

| Parameter | Value | Source |
|---|---|---|
| CCUS entry year | 2040 | NITI 2026's own "long-term, 2040 and beyond" framing |
| Capture rate | 85-90% | CEEW 2024 / IAI standard assumption |
| CCS cost (2040) | USD 50-90/tCO₂ captured | CEEW 2024 Fig ES3 (two tested scenarios) |
| CCU cost | Materially higher than CCS, not given as a single number | CEEW 2024 Fig ES2 (qualitative ranking only) |
| Eligible route | CoalPP-Primary (electricity-CO₂ term only — PFC and anode-carbon CO₂ are process emissions, not addressable by power-plant CCUS) | Physical/mechanistic reasoning, consistent with steel's BF-BOF CCUS treatment |

**Model parameter mapping:** **REQUIRES MODEL EXTENSION** — no `ccus` key or route-modifier mechanism
exists anywhere in `aluminium_backend_v3.py`. Would need a new config block (e.g. `ccus.capex_add`,
`ccus.opex_add`, `ccus.capture_fraction`, mirroring steel's `ccus.enabled` structure) and a corresponding
read in `build_lp()` that adds capex/opex to `CoalPP-Primary` and reduces its `elec_co2` term (not its PFC
or anode-carbon terms) by `(1 - capture_fraction)`.

**Disposition:** **ADDITIONAL-INTERVENTION** — cost evidence exists (CEEW), but the India-specific pilot-scale
realism check that was possible for cement (an explicit MTPA pilot target) is not possible here, since
NITI's aluminium roadmap gives no equivalent number. A pilot-cap mechanism (analogous to cement's INT-03)
cannot be built with sourced numbers for aluminium at this time — flagged as a weaker-evidenced ramp
constraint than cement's equivalent, even though the lever's existence and cost are reasonably well
evidenced.

---

### INT-04: Scrap/Secondary Supply Cap Alignment with NITI's Own National Trajectory

**Hypothesis:** NITI 2026's Fig 9 gives an explicit national secondary-share-of-total-production
trajectory (18% in 2023, rising to 50% by 2070). Applying this share to NITI's own total-demand trajectory
(Fig 8) implies a secondary-production level that the model's `scrap_supply.available_mt` cap falls short
of under **both** CPS and NZS, with the shortfall growing over time. Since the Lab override key
`scrap_cap_mult` already exists and is already wired directly into the LP's upper-bound constraint on the
Secondary-Al route's activity variable, this is the lowest-implementation-risk candidate in this phase.

**Evidence:**
- NITI 2026 Fig 9 (secondary share of total production): 18% (2023) → 30% (2025) → 31% (2030) → 41% (2040)
  → 45% (2050) → 50% (2070).
- NITI 2026 Fig 8 (total production, India): ~5 Mt (2023) → 6 (2025) → 9 (2030) → 18 (2040) → 28 (2050) →
  37 (2070) — applying the Fig 9 shares gives implied secondary production of ~0.9 → 1.8 → 2.8 → 7.4 →
  12.6 → **18.5 Mt** across the same years.
- CRISIL 2022 (cited in NITI 2026 §2.5): current India recycling rate ~30% (18% organised + 12%
  unorganised sector) — broadly consistent with the Fig 9 trajectory's near-term values.
- NITI 2026 §2.5 identifies specific bottlenecks constraining faster scrap-supply growth: lack of
  standardised post-consumer collection channels, scrap-quality/impurity issues, limited automation, and —
  critically — the **absence of a dedicated national aluminium recycling policy** (unlike steel's 2019
  Scrap Recycling Policy), with five concrete policy recommendations given (national recycling policy,
  domestic scrap utilisation promotion, mandatory EPR for aluminium-intensive sectors, a scrap exchange
  portal, and public-project low-emission-aluminium quotas) — none of which are currently reflected in the
  model's NZS "accelerated collection programs + import scrap under policy" config comment, which is an
  unexplained, un-cited **PROJECT_PROPOSAL**-provenance assumption, not sourced to NITI 2026.
- IAI 2021 (global): secondary production reaches 81 Mt globally by 2050 under the 1.5DS (up from 31 Mt
  in 2018), i.e. roughly 2.6× growth over 32 years — directionally consistent with, though not directly
  comparable to, NITI's India-specific ~20× growth over 47 years from a much smaller base.
- **Caveat, stated explicitly per §2.3**: NITI's Fig 9 "secondary" share may include imported scrap in
  addition to domestic EoL/post-industrial scrap (the model's own NZS config comment references "import
  scrap under policy"), so the comparison here is reasonable in magnitude but not a precise apples-to-apples
  match on scope.

**Quantitative scenario (3 variants):**

| Variant | 2030 | 2040 | 2050 | 2070 | Rationale |
|---|---|---|---|---|---|
| Scrap_Model_Baseline (=CPS, current) | 1.40 | 3.00 | 4.80 | 9.50 | Existing config |
| Scrap_NITI_Aligned | 2.8 | 7.4 | 12.6 | **18.5** | NITI Fig 9 share × NITI Fig 8 total demand, this session's derivation |
| Scrap_NITI_Aligned_Conservative | 1.8 | 5.5 | 10.0 | 16.0 | Midpoint between the model's existing NZS trajectory and the full NITI-aligned trajectory, acknowledging NITI's own bottleneck list (§ above) as a reason the full trajectory may be optimistic without the five named policy interventions in place |

**Model parameter mapping:** `scrap_cap_mult` (**existing key**) — float multiplier on
`CFG["scrap_supply"]["available_mt"]`, already read at `aluminium_backend_v3.py` line ~336
(`scrap_cap = interp_sc(CFG["scrap_supply"]["available_mt"], sc, y) * scrap_cap_mult`). No code change
needed; a config-level trajectory addition (new named scrap-supply series) or an appropriately time-varying
`scrap_cap_mult` value passed via the Lab payload would both work, with the config-addition route being
closer to how the other sector backends name their alternative trajectories.

**Disposition:** **CONFIRMED INTERVENTION** — lowest risk of any candidate in this phase; no model
extension required.

---

### INT-05: CCTS-Faithful Carbon Signal for Aluminium — SCREENED OUT (Insufficient Evidence)

**Hypothesis considered:** Following the steel and cement precedent (both found that CCTS, as actually
notified, is an intensity-reduction compliance scheme rather than the model's absolute $/tCO₂ `carbon_price`
key), test whether a CCTS-faithful signal for aluminium similarly fails to drive route transitions.

**Why this is screened out rather than proposed:**
- Steel's precedent had an explicit LSE Grantham-sourced Phase-1 price range (INR 400-900/tCO₂e).
- Cement's precedent had an explicit NITI 2026 Cement Roadmap table: 186 obligated entities, FY2023-24
  baseline, 3.62% average intensity-reduction target, 264 MtCO₂e potential — even though cement's roadmap
  *also* lacked a credit price, the intensity-target magnitude itself was fully specified and usable as an
  alternative (non-price) intervention mechanism.
- The NITI 2026 **aluminium** roadmap, read in full this session (96 pages), gives **none of this**:
  "CCTS" appears exactly twice — once in the abbreviations list (defined as "Carbon Credit Trading
  Scheme"), and once in passing at Subcategory 7 ("Mandate Incremental Adoption of EE Measures in Smelters
  and Refineries... The BEE can lead this initiative using the Carbon Credit Trading Scheme (CCTS)"), with
  no obligated-entity count, baseline year, percentage target, or MtCO₂e figure attached. CEEW 2024 and the
  IAI bundle do not mention CCTS at all.
- Building a quantitative scenario here would require either (a) borrowing steel's or cement's CCTS price
  by cross-sector analogy — which cement's research already flagged as a weaker, explicitly-labelled
  substitution even for cement, and would be a second-order borrow (steel→cement→aluminium) with even less
  justification here — or (b) inventing a plausible-sounding number, which directly contradicts this
  phase's "do not invent numbers" instruction.

**Disposition:** **INSUFFICIENT EVIDENCE.** This candidate is recorded here, rather than silently omitted,
specifically so that a future session does not re-propose it without first checking whether a
CCTS-for-aluminium notification (with actual numbers) has since been published — at which point it would
become a legitimate, evidence-backed candidate following exactly the steel/cement pattern.

---

## 9. Rejected Candidates

| Candidate | Reason for rejection |
|---|---|
| Carbo-chlorination (greenfield smelting technology) | NITI 2026 itself rates this TRL 4, greenfield-only (not a retrofit option), with cost data given only as a *global* EU/North-America greenfield capex comparison (Fig 17), not India-specific. No India-calibrated, quantified deployment pathway exists in any source reviewed — rejected per the same standard that excluded steel's coal-gasification-for-H₂ candidate. |
| Hydrogen calciner / MVR+H₂ (alumina refining decarbonisation) | NITI 2026 rates this TRL 5 ("pilot-stage... limited industrial deployment"), with cost given only as a ~2.2× capex multiple vs conventional natural-gas calcination (USD 350 vs 160 per t Al, EU/NA context) — no India-specific cost or deployment timeline. Rejected, parallel to steel's blue-hydrogen rejection. |
| Hydropower allocation for smelting (NITI Subcategory 5) | NITI's own text frames this as requiring "prioritising industrial use over [pumped hydro storage]" — i.e. a reallocation of an already-constrained, largely-already-committed resource, not a quantified new-supply pathway. India's hydro capacity is not meaningfully expandable for this specific purpose within the horizon per the source's own framing. Also, the model has no separate "hydro-specific primary" route distinct from RE-Primary, so this would not map to a new model object anyway. |
| Biomass co-firing in captive power plants (NITI Subcategory 3) | Quantified by NITI (5% co-firing mandate → 2-3% production-cost change within 3 years) but the impact magnitude is small relative to the three headline pillars (RE-RTC, nuclear, CCUS) and the lever is mechanistically similar to the model's existing `grid_price_adj`/`coal_price_adj` override pattern rather than a structurally new lever — deprioritised as a minor sensitivity rather than a primary intervention candidate. |
| Exclusive green power grid / CTU-STU dual-connectivity / regulatory reforms (NITI §4.4, non-fiscal measures) | These are transmission-licensing and grid-interconnection regulatory recommendations, not techno-economic parameters with a cost or emission-intensity figure attachable to any route — out of scope for a cost-optimisation LP, consistent with the steel/cement precedent of excluding pure-policy/administrative recommendations that have no quantifiable model mapping. |
| PLI (production-linked incentive) recalibration for green aluminium routes | The model's existing `policy.pli_usd_per_t` values (RE-Primary, Inert-Anode) are tagged `PROJECT_PROPOSAL` provenance in-config — i.e. already acknowledged as internal, not externally sourced. NITI 2026 mentions PLI schemes only in passing (EV/packaging context, National Aluminium Mission) with no $/t Al figure for aluminium-production PLI specifically. No external source gives a number to correct the existing assumption against — flagged as a calibration note (§2.3-adjacent) rather than escalated to an intervention. |

---

## 10. Files Created / Modified

| File | Type | Status | Notes |
|---|---|---|---|
| `sector-backends/research/aluminium_sector_research.md` | New file | CREATED | This document |
| `reference_data_workflow/source_register.xlsx` (REF-010, REF-011, REF-012 rows) | Existing workbook | **PENDING UPDATE** | `Content_Review_Status` should move from "Not reviewed" to "Reviewed," with page ranges noted in §3.1 of this document |
| `reference_data_workflow/scenario_register.xlsx` (SC-IAI-001, SC-IAI-002, SC-ALUMR-001 rows) | Existing workbook | **PENDING UPDATE** | `Extraction_Status` should move from "Not started" to populated, using §4.2 of this document; 3 new rows needed for SC-IAI-003 (B2DS), SC-CEEWAL-001 (CEEW net-zero MACC trajectory), SC-ALUMR-002 (NITI "prioritised solutions" pathway) |
| `reference_data_workflow/data_extraction.xlsx` | Existing workbook | **PENDING POPULATION** | ~35-40 new `quant_observations` rows available from §5-§6 of this document (REF-010/REF-011/REF-012-attributed; existing aluminium rows QO-REAL-027 through 035 are all REF-004/REF-001-attributed, so no duplication) |
| `reference_data_workflow/assumption_comparison.xlsx` | Existing workbook | **PENDING POPULATION** | Rows per §6.1-§6.7 comparison tables |
| `reference_data_workflow/gap_register.xlsx` | Existing workbook | **PENDING POPULATION** | 5 new rows (GAP-ALU-001 through -005, §7.1) |
| `reference_data_workflow/research_matrix.xlsx` | Existing workbook | **PENDING POPULATION** | Matrix rows per §8, including the explicit "insufficient evidence" disposition for INT-05 |
| No production model code modified | — | CONFIRMED | `sector-backends/aluminium_backend_v3.py` and `aluminium_config.yaml` were read but not edited, per task instructions |

---

## 11. Workbook Population Plan (for a future session — not performed now)

1. `source_register.xlsx` — update REF-010/REF-011/REF-012 review status; no new source rows needed (all
   three were already pre-registered).
2. `scenario_register.xlsx` — populate SC-IAI-001/002 and SC-ALUMR-001 (already-registered placeholders)
   and add SC-IAI-003 (B2DS), SC-CEEWAL-001 (CEEW net-zero MACC trajectory), SC-ALUMR-002 (NITI
   "prioritised solutions" pathway).
3. `data_extraction.xlsx` — add `quant_observations` for every numbered figure in §5-§6 above, each tagged
   REF-010, REF-011, or REF-012 (and Scenario_ID where applicable), keeping assumptions and reported
   results in separate rows per the existing sheet schema.
4. `assumption_comparison.xlsx` — one row per cross-reference table entry in §6.
5. `gap_register.xlsx` — GAP-ALU-001 through GAP-ALU-005 (the last one disposed as "insufficient evidence"
   rather than an actionable gap).
6. `research_matrix.xlsx` — one row per intervention candidate (§8), referencing the Gap_IDs, including
   INT-05's explicit "insufficient evidence, do not implement without new source data" disposition.
7. Run the existing validator (`reference_data_workflow/scripts/validate_workbook.py`, if present —
   referenced by the steel/cement precedent) — target 0 errors.

---

## 12. Next Steps

### Pre-implementation checks (before any model work):
1. **Source an India- or at least Asia-specific nuclear generation cost figure** before implementing
   INT-02 — NITI 2026 does not supply one, and this phase's scope (the four provided aluminium sources)
   does not permit inventing or cross-sector-borrowing one without flagging it as such.
2. **Derive a per-route unit cost ($/tCO₂ captured or $/t Al) for CCUS from CEEW's aggregate national
   CAPEX/OPEX figures** before implementing INT-03 — the $3.3-4.2bn national totals need a defensible
   unit-cost derivation, not a direct plug-in.
3. **Decide the INT-01 PFC-decomposition assumption explicitly with a human reviewer** before implementing
   — every source bundles PFC reduction with other smelting-stage levers, so the isolated percentage used
   in any model run is necessarily an assumption, not a sourced figure, and should be reviewed as such
   before being presented as evidence-backed.
4. **Re-check for a published aluminium-specific CCTS notification** before re-opening INT-05 — this
   candidate was screened out for lack of evidence, not lack of relevance; a future NITI/MoEFCC/BEE
   notification could resurrect it with real numbers.

### Model implementation candidates (after workbook population + verification), ranked by risk:
5. **INT-04 (scrap/secondary supply alignment)** — lowest risk: uses the existing `scrap_cap_mult` override
   key, or a config-only addition analogous to a new named demand trajectory; no code change needed.
6. **INT-01 (PFC/anode-effect trajectory)** — needs a new scenario-keyed, year-indexed multiplier read
   inside `route_co2_intensity()`; moderate risk given the explicit decomposition-assumption caveat.
7. **INT-03 (CCUS on captive coal power)** — needs a new config block and a `build_lp()` read, analogous
   to steel's `ccus.enabled` implementation (which is itself a useful template to copy from); moderate
   risk, needs the unit-cost derivation from checkpoint 2 above first.
8. **INT-02 (nuclear power route)** — highest risk and highest novelty; needs a full new route definition
   in `aluminium_config.yaml` plus the external cost-sourcing step from checkpoint 1 above; should be
   implemented last.

### PROJECT_STATE.md update (not performed in this phase):
9. `PROJECT_STATE.md` §3 and the aluminium backend section should be corrected to say
   `aluminium_backend_v3.py` (not `_v2.py`) is the live backend — this was discovered as a
   stale-documentation issue during repository inspection (§2.1) and is out of scope for this
   research-note task, but is flagged here for a future session, exactly as the same finding was flagged
   for `cement_backend_v2.py` during the cement research phase.
