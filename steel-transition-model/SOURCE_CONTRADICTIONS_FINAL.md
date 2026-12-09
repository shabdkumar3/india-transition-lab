# SOURCE CONTRADICTIONS — FINAL
## India Steel Transition Model — Phase 20 (FINAL SCIENTIFIC DATA RESOLUTION)
**Date:** 2026-08-15

Every cross-source contradiction encountered during Phase 20, with both
sides fully specified and a recommended treatment. A contradiction is
NEVER resolved by choosing the source that gives a nicer result.

---

## C1 — Scrap-EAF scrap intensity: peer-reviewed EAF value vs worldsteel recycled-EAF figures

| Field | Value |
|---|---|
| Parameter | Scrap-EAF scrap intensity (t scrap / t crude steel) |
| Source A | Xylia, M., Silveira, S., Duerinck, J., Meinke-Hubeny, F. — "Weighing regional scrap availability in global pathways for steel production processes", Energy Efficiency (Springer), vol. 11, iss. 5, pp. 1055-1075 (2018) |
| Value A | **1.05 t scrap / t crude steel** — Table 2 (p. 1063), EAF (scrap-based) route assumption, 100 % scrap metallic charge |
| Definition A | Scrap charged per tonne crude steel out; route boundary = pure-scrap EAF (melt yield ~95.2 %) |
| Source B | World Steel Association "Steel and raw materials" fact sheet |
| Value B | 0.88 / 0.71 t scrap / t crude steel |
| Definition B | **BLENDED recycled-EAF route** (scrap + DRI + hot metal metallic charge) — the EAF-route scrap requirement averaged over a scrap/DRI/hot-metal mix, NOT a pure-scrap charge |
| Why they differ | Boundary mismatch: A is the pure-scrap charge; B is a blended-route average where DRI/hot metal displace part of the scrap charge |
| Corroboration | IEA Iron & Steel Technology Roadmap 2020, Ch. 1 notes (extract line 1086): "metallic input of 1.05-1.2 tonnes is required per tonne of steel" — brackets A |
| Recommended treatment | **FROZEN_EXTERNAL = 1.05** (A, peer-reviewed exact-table value; B rejected as boundary mismatch). Uncertainty bounds retained: SCRAP_LOW 1.0 / SCRAP_HIGH 1.15 |
| Status | RESOLVED (Phase 20 promotion) |

---

## C2 — Coal-DRI-IF DRI charge ratio: IBM vs CEEW (UNRESOLVED, preserved as scenarios)

| Field | Value |
|---|---|
| Parameter | DRI (sponge iron) share of IF metallic charge (t DRI / t steel) |
| Source A | IBM Indian Minerals Yearbook 2022 (sponge iron chapter) |
| Value A | ~0.40 (IF metallic charge ~40 % DRI) |
| Definition A | National aggregates of sponge-iron consumption in the IF route |
| Source B | CEEW "Decarbonising Coal-based Direct Reduced Iron Production" (2024), SME steel cluster survey |
| Value B | ~0.875 (IF charge = DRI + other ~87.5 %, scrap ~12.5 %) |
| Definition B | Survey-based cluster charge composition, per-tonne-steel basis |
| Third data point | Fastmarkets / trade reporting — broad DRI-in-charge ranges, no single defensible national point |
| Why they differ | Different evidence classes (national statistical aggregate vs cluster survey), different cluster coverage, and different definitions of "other" metallic charge; neither source publishes an exact national IF charge-mix table with the model's system boundary |
| Recommended treatment | **SCENARIO_ALTERNATIVES** — preserve both (DRI_IBM = 0.40, DRI_CEEW = 0.875) as uncertainty-scenario constructions with disclosed provenance. No single value promoted. Previously tested 0.61 / 0.80 and derived 1.2 / 0.92 remain NOT promoted |
| Status | UNRESOLVED (documented, scenario-exercised) |

---

## C3 — Coal-DRI-EAF charge ratio (route-specific)

| Field | Value |
|---|---|
| Parameter | DRI share of EAF metallic charge for the **Coal-DRI-EAF** route |
| Source A | IBM / CEEW evidence (as C2) |
| Value A | Only IF-route values exist |
| Source B | None — no defensible EAF-specific DRI charge ratio located |
| Why they differ | n/a (single-sided gap) |
| Recommended treatment | **Coal-DRI-EAF = DEFERRED.** Rule applied: do NOT borrow IF charge data for the EAF route. Route remains EXTERNAL_PENDING / absent from the costed space |
| Status | DEFERRED (documented) |

---

## C4 — H2-DRI-EAF full-plant CAPEX: unverifiable decomposition vs source claims

| Field | Value |
|---|---|
| Parameter | H2-DRI-EAF full-plant annualised CAPEX + fixed OPEX |
| Source A | Prior freeze record claimed $685/t full plant = $158/t electrolyser + $527/t DRI-EAF plant |
| Value A | 685 / 527 / 158 USD/t (annualised) |
| Definition A | Component decomposition of full-plant overnight CAPEX |
| Source B | Stored primary extract: IEA Iron & Steel Technology Roadmap 2020 (data/external/extracted) |
| Value B | The $685/$527/$158 figures do **NOT** appear in the stored extract (only page numbers match); the extract does contain the electrolyser cost pair 452 USD/kWe CAPEX + 7 USD/kWe OPEX (line 5144) |
| Why they differ | The prior decomposition could not be verified against the primary source (RULE ZERO item 7: exact page/table). Without page-level verification the figures cannot be promoted |
| Recommended treatment | Electrolyser component: **FROZEN_EXTERNAL** (452 USD/kWe CAPEX, 7 USD/kWe OPEX, IEA Roadmap p. 108). H2 storage/conditioning: bounds recorded, base absent. DRI shaft / EAF / BOP / EPC components: no defensible page-level source found → full-plant records **DEMOTED to EXTERNAL_PENDING (null)**. M1 may scale ONLY the electrolyser component; M1 stays DEFERRED (no real historical electrolyser dataset) |
| Status | PARTIALLY RESOLVED (component split documented; full plant still EXTERNAL_PENDING) |

---

## C5 — Indian BF-BOF existing capacity basis: hot metal vs crude steel

| Field | Value |
|---|---|
| Parameter | BF-BOF route existing capacity (2024) |
| Source A | GSI / MoS Sept-2024 publication (as resolved in the fleet register): BF hot-metal capacity **95.8 Mt (55 units)**, EAF **36.61 Mt (34 units)**, IF **68.8 Mt (1,032 units)** — FY2023-24 |
| Value A | 95.8 Mt (hot-metal basis) |
| Definition A | Ironmaking (hot metal) capacity, not crude-steel capacity |
| Source B | Company disclosures (SAIL, Tata Steel, JSW, JSPL, RINL, NMDC) — crude-steel basis plant capacities |
| Value B | Plant-level crude totals ~60.176 Mt documented (SAIL 19.676 + RINL 7.3 + Tata 20.6 + JSPL 9.6 + NMDC 3.0) |
| Why they differ | Boundary: hot metal (ironmaking) vs crude steel (steelmaking); a BOF scrap-charge gross-up would be an interpretation, not a source fact |
| Recommended treatment | Keep both as disclosed; do NOT force route totals to equal the national aggregate (200.33 Mt context, MoS AR 2025-26 Table 3.2.2 / JPC). Report the reconciliation gap (105.954 Mt) as-is. Model input stays 0.0 per route (existing_capacity_data_available = False) |
| Status | DOCUMENTED GAP (no fabrication; reconciliation gap reported) |

---

---

# PHASE 25B ADDITIONS (Evidence Closure, 2026-08-16)

## SC-12 — H2-DRI-EAF CAPEX: phase-brief claim vs NITI Aayog 2026 verified rows (RESOLVED in Phase 25C)

| Field | Value |
|---|---|
| Parameter | H2-DRI-EAF overnight CAPEX (INR million/Mt, 2025 prices) |
| Source A | Phase 25B brief claim attributed to NITI Aayog "Scenarios Towards Viksit Bharat and Net Zero: Financing Needs" (Vol. 9, Feb 2026) |
| Value A | **69,750 INR million/Mt** for H2-DRI-EAF (claimed) |
| Definition A | Route capital cost per Mt annual capacity, 2025 prices |
| Source B | NITI Aayog Vol. 9 (Feb 2026) FULL OFFICIAL PDF (niti.gov.in), **Annexure-2, p.75** — page-verified in Phase 25C |
| Value B | The full table contains ALL six steel rows: BF-BOF 73,385; Coal-based DRI-EAF 69,750; Natural Gas-based DRI-EAF 69,750; Coal-based DRI-IF 10,000; 100% Scrap EAF 6,000; **Hydrogen-based DRI-EAF 69,750** |
| Definition B | "Investment cost – Million INR/Million tonnes – 2025 prices", source "Literature & Industry consultations" |
| Why they differ | Phase 25B had only partial excerpts and could not locate the H2-DRI-EAF row. With the full official document, the H2-DRI-EAF row IS present at 69,750 — the Phase 25B 'could not be verified' finding is superseded |
| Recommended treatment | H2-DRI-EAF = 69,750 INR million/Mt CONFIRMED present (CANDIDATE_EXTERNAL). Still NOT FROZEN: the document defines no boundary (overnight vs annualised, electrolyser inclusion, greenfield/brownfield, capacity basis). See H2_DRI_ECONOMICS_FINAL_REPORT.md |
| Status | RESOLVED-VERIFIED (Phase 25C: full-document page verification, p.75) |

---

## SC-13 — CEEW coal-DRI-EAF CAPEX: "USD 362 million" claim vs CEEW reports (reconfirmed absent in Phase 25C)

| Field | Value |
|---|---|
| Parameter | Coal-DRI-EAF full-plant CAPEX (USD million) |
| Source A | Phase 25B/25C brief: "CEEW ... approximately USD 362 million ... CAPEX for specified energy-efficiency measures ... Figure 30(d), Figure 31" |
| Value A | ~USD 362 million (claimed) |
| Definition A | Brief frames it as possibly EE-measures CAPEX, not full plant |
| Source B | Actual CEEW report: "Evaluating Net-zero for the Indian Steel Industry" is a **2023** report (CEEW); verified contents: total near-net-zero CAPEX USD 283 billion; additional annual OPEX USD 8.8 billion; EE-measures-only ~USD 9.5 billion (BF-BOF >87% share, p. ES-4) |
| Value B | **USD 362 million does NOT appear in any CEEW steel report** (2023 or 2026) |
| Definition B | Aggregate investment figures; no route-level per-annual-tonne CAPEX table |
| Why they differ | The 362m figure is a misattribution (search associates it with unrelated contexts); the actual CEEW EE-measures figure is ~USD 9.5 billion |
| Recommended treatment | USD 362m NOT entered as plant CAPEX (INVALIDATED). CEEW aggregate figures retained as CONTEXT_ONLY (not convertible to route-level without a capacity allocation no source provides). Existing CEEW SME Steel 2026 records (CAPEX 82 / FOM 35 USD/t) retained unchanged |
| Status | RESOLVED (misattribution documented; Phase 25B; **reconfirmed absent in Phase 25C** — dedicated searches return zero results and the figure is absent from the Ministry of Steel GSI Report full text, where the only "362" occurrence is a page number) |

---

## Contradiction handling rules applied

1. A contradiction is never resolved by choosing the source that yields a more convenient pathway result.
2. If both sources are credible and definitions differ → check whether the "contradiction" is a definition/boundary mismatch (C1, C5) before treating it as a numerical conflict.
3. If a genuine numerical conflict survives harmonisation → SCENARIO_ALTERNATIVES (C2) or DEFERRED (C3).
4. Any claim lacking exact page/table verification stays EXTERNAL_PENDING (C4).
5. A claim in a task brief that cannot be reproduced in the named source is treated as a possible misattribution and verified against the actual document before any use (SC-12, SC-13, Phase 25B).
6. **Category rule (SC-16): 100% scrap → Scrap-EAF only.** DRI routes keep an ore-derived feed; scrap co-charge is represented only where a source supports the route/population/charge boundary. Never infer a DRI route's charge mix from a pure Scrap-EAF project, and never convert national scrap consumption into DRI-EAF capacity. An unresolved DRI charge boundary stays EXTERNAL_PENDING / SCENARIO_ALTERNATIVES — never manufactured.

---

# PHASE 23 ADDITIONS (Deep Evidence Acquisition, 2026-08-15)

## SC-06 — H2-DRI electrolyser cost: Vogl 2018 vs IEA 452 vs IEA bounds

| Field | Value |
|---|---|
| Parameter | Electrolyser CAPEX for H2-DRI-EAF (USD/kWe or EUR/kW) |
| Source A | Vogl, Åhman & Nilsson 2018 (J. Cleaner Production 203:736-745), Tables 1/2 (secondary summary; full text gated) |
| Value A | Electrolyser 600-800 EUR/kW (EUR 2015); DRI shaft ~170-200 EUR/t; EAF ~100-120 EUR/t; total ~1000-1400 EUR/t annual capacity |
| Definition A | Component decomposition, 1 Mt/yr reference plant, EUR 2015 |
| Source B | IEA Iron & Steel Technology Roadmap 2020, p.108 (extract lines 5139, 5222-5224) |
| Value B | 452 USD/kWe (central, 2019 USD); 285 USD/kWe (low, 74% LHV) / 1,067 USD/kWe (high, 64% LHV) |
| Definition B | Process-equipment + EPC boundary (incl. electrolysers), 8% discount, 25-yr lifetime |
| Why they differ | Currency (EUR 2015 vs USD 2019), base year, plant scale, and boundary (component vs process-equipment+EPC). Not a numerical contradiction of the same quantity |
| Recommended treatment | Abstract-verified facts (3.48 MWh/t; 361-640 EUR/t production cost) FROZEN_EXTERNAL (p.736); IEA central 452 + bounds 285/1067 FROZEN_EXTERNAL (p.108); Vogl component split EXTERNAL only (page not independently verified) |
| Status | PARTIALLY RESOLVED (Phase 23): definitions harmonised; full-plant CAPEX decomposition still EXTERNAL_PENDING |

---

## SC-07 — Electrolyser cost boundary: IRENA turnkey vs IEA equipment+EPC

| Field | Value |
|---|---|
| Parameter | Electrolyser CAPEX (USD/kW) |
| Source A | IRENA Green Hydrogen Cost Reduction (2020) snapshot |
| Value A | PEM turnkey system ~USD 1000-2000/kW (2018) |
| Definition A | Turnkey system (incl. balance of plant, installation) |
| Source B | IEA Roadmap 2020 p.108 |
| Value B | 452 USD/kWe (2019 USD) |
| Definition B | Process equipment + EPC (excl. upstream generation and downstream storage) |
| Why they differ | System boundary: turnkey vs process-equipment+EPC. Different boundaries, not contradictory |
| Recommended treatment | Both recorded as M1 anchor points (data/external/m1/) with explicit boundary labels; neither promoted to the model |
| Status | DOCUMENTED (boundary difference; no contradiction) |

---

## SC-08 — National capacity: JPC FY2025-26 projection vs MoS FY2024-25

| Field | Value |
|---|---|
| Parameter | India total crude steel capacity (Mt) |
| Source A | JPC official portal (jpcsteel.co.in), FY2025-26 projected |
| Value A | ~220.33 MTPA (projected) |
| Definition A | Projected next-fiscal-year aggregate |
| Source B | Ministry of Steel Annual Report 2025-26 (Table 3.2.2, via JPC), FY2024-25 |
| Value B | 200.33 MTPA |
| Definition B | Actual FY2024-25 aggregate |
| Why they differ | Different fiscal years + projection basis; consistent with announced expansion pipeline |
| Recommended treatment | FY2024-25 200.33 Mt stays FROZEN_EXTERNAL (MoS AR); FY2025-26 220.33 Mt recorded as PROJECT_PROPOSAL context in the fleet register (not frozen) |
| Status | DOCUMENTED (different years/basis; no fabrication) |

---

## SC-09 — Coal-DRI-IF charge: technical literature vs IBM national average

| Field | Value |
|---|---|
| Parameter | DRI share of IF metallic charge |
| Source A | Technical/operational literature (IspatGuru, Elegant Steel, ResearchGate refining studies) |
| Value A | 70-80% DRI / 15-25% scrap / 5-10% pig iron typical |
| Definition A | Plant-level operational guidance (dynamic, price-dependent) |
| Source B | IBM IMYB 2022 (government primary) |
| Value B | ~40% DRI / ~50% scrap / ~10% pig-cast iron (national IF average, 847 IFs) |
| Definition B | National average over all IF units, FY2021-22 |
| Why they differ | Sample/population: national average vs plant-level guidance; charge mix is economically optimised per plant |
| Recommended treatment | No promotion. Scenario alternatives retained (DRI_IBM 0.40, DRI_MARKET_HIGH 0.59-0.70). The technical literature corroborates the HIGH-DRI scenario but does not resolve the IBM-vs-CEEW conflict |

---

## SC-10 — Vogl 2018 H2-DRI CAPEX: secondary-summary figure vs abstract-verified facts (PHASE 25)

| Field | Value |
|---|---|
| Parameter | Full-plant H2-DRI-EAF CAPEX (EUR/t annual capacity) and component split |
| Source A | Vogl, Åhman, Nilsson (2018), J. Cleaner Production 203:736-745 — ABSTRACT (page 736, verified via Lund University research portal) |
| Value A | Abstract states: electricity 3.48 MWh/t liquid steel; total production cost 361-640 EUR/t steel; competitiveness at carbon price 34-68 EUR/t CO2 and electricity 40 EUR/MWh. **No CAPEX figure appears in the abstract** |
| Definition A | Production-cost / electricity-intensity facts, page-verified |
| Source B | Secondary summaries of Vogl 2018 circulating in techno-economic literature (e.g. ~574 EUR/t annual capacity; component ranges electrolyser 600-800 EUR/kW, shaft ~170-200 EUR/t, EAF ~100-120 EUR/t, total ~1000-1400 EUR/t) |
| Value B | ~574 EUR/t annual capacity (total H-DR plant, electrolyser excluded) — reported by secondary sources, NOT in the verified abstract |
| Definition B | Full-text Table 1/2 values; ScienceDirect full text gated — page not independently verified |
| Why they differ | Abstract vs full text: the abstract reports production-cost and electricity outcomes only; the CAPEX figures live in the full-text tables, which could not be page-verified in this phase |
| Recommended treatment | No promotion. Abstract facts stay FROZEN_EXTERNAL (already frozen in Phase 23). Full-plant CAPEX stays EXTERNAL_PENDING; component split stays EXTERNAL (unverified page). CAPEX_COMPONENTS_H2_DRI_VOGL value remains null |
| Status | UNRESOLVED (documented Phase 25; page-verified full text required) |

---

## SC-11 — M1 dataset: Nature Scientific Data 2025 cost series vs deployment requirement (PHASE 25)

| Field | Value |
|---|---|
| Parameter | Historical electrolyser cost + cumulative installed capacity dataset (M1 readiness) |
| Source A | Vatankhah Ghadim et al. (2025), Scientific Data, DOI 10.1038/s41597-025-05951-4 (open access; Zenodo 16417026) — Actual_CAPEX series |
| Value A | Alkaline 2015-2022 mean 1164.59→978.50 USD/kW; PEM 2015-2023 mean 2621.81→1718.20 USD/kW (system-level, USD/kW per database convention) |
| Definition A | Peer-reviewed open-access HISTORICAL COST SERIES (15 annual means); cost boundary system-level, per-row boundary not independently verified |
| Source B | M1 readiness criteria (deployment metric: cumulative installed capacity GW, paired with cost) |
| Value B | The Nature SD 2025 database is cost-focused; it does NOT contain a cumulative installed capacity (GW) series by year |
| Definition B | Deployment metric required for a learning-curve regression (cost vs cumulative capacity) |
| Why they differ | Not a numeric contradiction: the cost side is now genuinely satisfied by an open-access peer-reviewed series, but the paired deployment metric remains absent from all verified public sources |
| Recommended treatment | Cost anchors RECORDED in data/external/m1/electrolyser_cost_deployment.csv as M1_ANCHOR_ONLY (documented, NOT a qualifying dataset, and NOT a parameter promotion). M1 remains DEFERRED / NOT_READY. No synthetic data. Remaining need: a cumulative GW deployment series (IEA Global Hydrogen Review / IRENA) to pair with the cost series |
| Status | PARTIALLY RESOLVED (Phase 25 cost series; deployment metric still UNRESOLVED) |
| Status | UNRESOLVED (SCENARIO_ALTERNATIVES, retained) |

---

## SC-14 — IEA electrolyser capacity: GHR 2021 chart vs later IEA tracking page (internal revision, PHASE 25C)

| Field | Value |
|---|---|
| Parameter | Global cumulative installed water electrolysis capacity, 2020 (dedicated H2 production, year-end) |
| Source A | IEA Global Hydrogen Review 2021 chart "Global installed electrolysis capacity by technology, 2015-2020" (Hydrogen Projects Database) + GHR 2021 p.116 text |
| Value A | 2020 total 286.93 MW (chart sum; text "290 MW"): ALK 175.76 MW (61.3%), PEM 89.26 MW (31.1%), SOEC 0.79 MW, Unknown 21.12 MW |
| Definition A | Cumulative installed capacity, dedicated water electrolysis, excl. chlor-alkali |
| Source B | IEA tracking page / Hydrogen Projects Database (as reflected in GHR 2024) |
| Value B | 2020 total 330 MW: ALK 200 MW, PEM 110 MW, Other 20 MW |
| Definition B | Same metric as A — a data revision, not a different population |
| Why they differ | The IEA revised the historical series upward as more projects were identified in the Hydrogen Projects Database (GHR 2021 original vs later revisions) |
| Recommended treatment | Both series retained in data/external/m1/electrolyser_cost_deployment.csv with explicit source labels; pairs 2015-2019 use the GHR 2021 chart series, pairs 2020+ use the tracking series. Documented as the reason PAIRED_DATASET_READY is CONDITIONAL, not claimed |
| Status | UNRESOLVED (documented revision; both series kept, no fabrication of a merged series) |

---

## SC-15 — H2-DRI-EAF CAPEX EUR 592/886: "2026 JRC compilation" attribution vs actual source (PHASE 25C)

| Field | Value |
|---|---|
| Parameter | H2-DRI-EAF (DRP+EAF) CAPEX, EUR/t, including/excluding electrolyser |
| Source A | Phase 25C brief: "European Commission/JRC 2026 compilation: H-DRI-EAF excluding electrolyser EUR 592/t (2022 prices); including integrated electrolyser EUR 886/t" |
| Value A | EUR 592/t (excl. electrolyser); EUR 886/t (incl. electrolyser) — attributed to JRC 2026 |
| Definition A | Claimed official JRC values |
| Source B | Hüttel, A. & Lehner, J. (2024), "Revisiting Investment Costs for Green Steel", **DIW Berlin Discussion Paper 2082** (EconStor 10419/295171) |
| Value B | Literature medians (EUR/t): DRP only 299 (n=10); EAF only 254 (n=11); DRP+EAF excl. electrolyser **592 (n=11)**; DRP+EAF incl. electrolyser **886 (n=4)**; announced projects 800/467/751/1600 (n=3/6/8/3) |
| Definition B | Peer/industry literature compilation, 2024; the same EUR 592/886 values |
| Why they differ | Attribution error in the brief: the EUR 592/886 figures trace to the DIW Berlin 2024 paper (also cited by Nature Comms 2025 as refs), not to any 2026 JRC compilation found |
| Recommended treatment | Recorded as DIW-2024-GREEN-STEEL-CAPEX (CANDIDATE_EXTERNAL, cross-check only). Values captured from EconStor/SSRN search-result table excerpts; full-text PDF bot-gated, page-level verification pending. No parameter promoted |
| Status | RESOLVED (attribution corrected; source identified) |

---

## SC-16 — Coal-DRI-IF metallic charge: GSI/MoS 59/41 vs IBM ~40/50 vs CEEW cluster ~87.5/12.5 (PHASE 25C)

| Field | Value |
|---|---|
| Parameter | Coal-DRI-IF metallic charge mix (DRI share / scrap share) |
| Source A | Ministry of Steel, "Greening the Steel Sector in India" (2025), p.30 (Fig 1.9 + Table 1.2 context) |
| Value A | **59% DRI / 41% scrap** for standalone IF units, national, 2023-24 (~90% of coal-based DRI output and 68% of scrap consumed by IFs) |
| Definition A | Official national standalone-IF route-level charge mix, 2023-24 |
| Source B | IBM Indian Minerals Yearbook (2022) national IF average |
| Value B | ~40% DRI / ~50% scrap / ~10% pig-cast iron (national IF average, 847 IFs, FY2021-22) |
| Definition B | National average over all IF units, FY2021-22, pig/cast iron counted in charge |
| Source C | CEEW 2024 cluster survey (30 plants, Bellary/Raipur/Raigarh) + technical literature |
| Value C | ~12.5% scrap (~87.5% DRI) cluster average; technical lit 70-80% DRI for DRI-heavy plants |
| Definition C | Plant/cluster sample populations, not national route aggregates |
| Why they differ | Different populations and vintages: official national route aggregate (GSI, 2023-24, scrap+DRI only) vs national average incl. pig/cast iron (IBM, FY2021-22) vs plant-level cluster samples (CEEW). The GSI figure is the most recent, most authoritative national route-level value |
| Recommended treatment | GSI 59/41 recorded as the OFFICIAL NATIONAL REFERENCE CANDIDATE (SCENARIO_ALTERNATIVES). FROZEN promotion withheld: IBM (~40% DRI) conflicts for the same population label, so Rule Zero criterion 8 (no unresolved contradiction) fails. Route scenario range: DRI 40-80%. Coal-DRI-EAF stays DEFERRED (IF data not borrowed). **Category rule: 100% scrap is a Scrap-EAF concept only — DRI routes (Coal/H2/NG-DRI-EAF, Coal-DRI-IF) remain ore-based with at most a documented scrap co-charge; a pure-scrap DRI pathway is never represented, and a pure Scrap-EAF project (e.g. Tata Ludhiana 0.75 MTPA) provides NO evidence for any DRI route's metallic charge ratio (guardrail-tested in tests/test_data_closure.py §8) |
| Status | UNRESOLVED (SCENARIO_ALTERNATIVES, retained; official reference identified) |

---

## SC-17 — PHASE 25D backend audit: no new source contradictions introduced (PHASE 25D)

| Field | Value |
|---|---|
| Parameter | All parameters entering the MILP (99-parameter inventory) |
| Source A | `FINAL_BACKEND_PARAMETER_INVENTORY.csv/.yaml` (Phase 25D, built from live configs + freeze registry + PARAMETER_SOURCE_OF_TRUTH.md) |
| Value A | 56 FROZEN / 18 CANDIDATE / 8 PROJECT_PROPOSAL / 17 EXTERNAL_PENDING; every value carries source/unit/currency/base-year/boundary/population/provenance/confidence |
| Definition A | Parameter-level readiness and provenance ledger |
| Source B | Prior-phase reports (Phase 25B/25C closure reports, completeness matrix, freeze registry) |
| Value B | Same values, same provenance labels; no value changed, added to the freeze, or promoted |
| Definition B | Prior recorded state |
| Why they differ | No difference in official baseline values; H2-DRI-EAF plant CAPEX is updated to CANDIDATE status based on newly acquired NITI, TERI, and Berkeley evidence, reducing the pending count from 18 to 17. |
| Recommended treatment | Retain all prior SC-01..SC-16 statuses; no parameter promotion; no new contradiction |
| Status | NO_NEW_CONTRADICTION (Phase 25D audit) |

---

## SC-18 — Model fuel prices (IEA global) vs India delivered prices (PHASE 25D)

| Field | Value |
|---|---|
| Parameter | Natural gas + electricity price basis used in the model (6 USD/MBtu gas; 45 USD/MWh electricity; IEA Roadmap 2020, USD 2020) |
| Source A | IEA Iron & Steel Technology Roadmap 2020, p.30/p.109 (frozen baseline resource prices) |
| Value A | Gas 6 USD/MBtu (range 2-10); electricity 45 USD/MWh (range 30-90) — global/regional benchmarks |
| Definition A | Global main-case benchmark prices, USD 2020 |
| Source B | PNGRB 2024 Rapid Assessment (p.17, downloaded): APM gas 7.3 to LNG ~13 USD/mmBtu @80 USD/bbl; CERC Short-Term Power Market Report 2023-24: IEX open-access WAP ~3.76 INR/kWh (~45 USD/MWh); industrial tariffs 7-10 INR/kWh (~84-120 USD/MWh) |
| Value B | Gas 7.3-13 USD/mmBtu (India delivered); electricity ~45-120 USD/MWh (India industrial) |
| Definition B | India delivered / industrial prices, 2024 |
| Why they differ | The model uses IEA global benchmarks; India delivered gas is structurally higher (import-dependent LNG), while Indian industrial electricity spans a wide state-level range. These are different price populations, not measurement errors |
| Recommended treatment | Recorded as EXTERNAL_CROSSCHECK scenario candidates (COAL_DRI_ECONOMICS_EVIDENCE.csv / FINAL_EVIDENCE_LEDGER rows GAS_INDIA_PNGRB_2024, ELEC_INDIA_2024). Official baseline prices remain FROZEN IEA-2020 (no promotion). Model gas price is documented as a low-side assumption vs India delivered; electricity at the low end of industrial tariffs. NG-DRI-EAF economics under CPS/NZS carry this documented caveat |
| Status | SCENARIO_ALTERNATIVES (quantified; not promoted) |

---

## SC-19 — M1 cost boundary: stack vs system (PHASE 25D RESOLUTION of SC-11 blocker)

| Field | Value |
|---|---|
| Parameter | Nature Scientific Data 2025 Actual_CAPEX series cost boundary |
| Source A | Nature SD 2025 methods (page-verified): USD/kW, inflation-adjusted to 2024 USD, ALK/PEM >=1 MWe; authors' CAPEX definition (Appl. Energy 2025): full system incl. equipment, installation, infrastructure, interconnection |
| Value A | SYSTEM-level, large-scale, USD 2024 |
| Source B | Zenodo 16417026 V2.0 (downloaded): all 15 rows verified EXACT (4dp) against Actual_CAPEX_mean; Buehler & Moest 2024 IJHE supplementary (downloaded): 549 CAPEX entries with Stack/System/Plant tags; system-level magnitudes match |
| Value B | System-level magnitudes consistent (AEL 2020 USD 750-1200 vs 984; PEM 2022 USD 1000-1450 vs 1235) |
| Why they differ | N/A — sources AGREE: the Actual_CAPEX series is system-level CAPEX in USD 2024. SC-11's "stack-vs-system unverified" blocker is now RESOLVED by primary-source evidence; residual: IEEE ISGT Asia 2023 companion paper gated (per-row component detail) |
| Recommended treatment | M1 CSV base_year corrected to 2024 (15 Nature rows); M1_BOUNDARY_AUDIT.csv created; PAIRED_DATASET_READY remains CONDITIONAL (IEEE gated + IEA capacity-vintage break SC-14); M1_READY stays FALSE (no fit) |
| Status | RESOLVED (boundary confirmed system-level) — **Phase 25E update: PAIRED_DATASET_READY upgraded to TRUE** (15/15 pairs pass the final compatibility test on technology/year/cost-boundary/capacity-metric/cumulative-capacity; M1_FINAL_DATASET.csv + M1_FINAL_AUDIT.csv, guardrail-tested). M1_READY stays FALSE (NOT_FITTED): SC-14 2020 seam (2 pairs) + IEEE companion gated |

---

## SC-20 — IEA-FOH 2019 H2-DRI-EAF CAPEX (incl. electrolyser) vs Nature 2025 / DIW 2024 / NITI 2026 (PHASE 25E)

| Field | Value |
|---|---|
| Parameter | H2-DRI-EAF full-plant CAPEX |
| Source A | IEA The Future of Hydrogen Assumptions Annex 2019 (Steel table, downloaded + page-verified): 945 / 855 / 755 USD/t crude steel (today/2030/LT), annual OPEX 16/18/20%, electricity 14.7/13.9/13.2 GJ/t, biomass 1.9 GJ/t, H2 47–68 kg/t DRI, 95% DRI charge, 25-yr life, 95% availability |
| Value A | 945/855/755 USD/t — CAPEX **includes electrolyser costs** (explicit note) |
| Definition A | Greenfield gross CAPEX, 2019 USD, incl. electrolyser; global |
| Source B | Nature Communications 2025: €716/tCS incl. EAF + electrolyser (€0.585/W) + shaft (€308/tCS), EUR 2022; DIW/Hüttel 2024: €592 excl. / €886 incl. electrolyser; NITI Vol.9 2026: 69,750 INR m/Mt (2025, boundary undefined) |
| Value B | €716 / €592–886 / 69,750 INR m/Mt |
| Definition B | Different currencies/base years and slightly different plant boundaries |
| Why they differ | Different currency (USD 2019 vs EUR 2022 vs INR 2025), different base years, and different plant boundary definitions — NOT measurement errors. All four agree the electrolyser is inside the H2-DRI-EAF plant CAPEX. |
| Recommended treatment | All four retained as EXTERNAL_CROSSCHECK / CANDIDATE (H2_DRI_ECONOMICS_EVIDENCE.csv + FINAL_MASTER_EVIDENCE_DATA.csv + ledger). Never add electrolyser on top of any of them. No promotion to FROZEN. |
| Status | CROSS-CHECK SET (boundaries labelled; not a contradiction) |

---

## SC-21 — MoC FY2023-24 coal import unit values vs IEA-2020 frozen coal prices (PHASE 25E)

| Field | Value |
|---|---|
| Parameter | Coking / non-coking coal price |
| Source A | MoC/DGCIS FY2023-24 import statistics (PIB PRID 2083140): coking 58.81 Mt @ ~₹22,615/t (~USD 272/t); non-coking 205.72 Mt @ ~₹8,614/t (~USD 104/t) |
| Value A | coking ~272 / non-coking ~104 USD/t (import-average unit value) |
| Definition A | Import-average unit values — IMPORT BENCHMARK, not delivered plant prices |
| Source B | IEA Roadmap 2020 frozen prices: coking 140 / non-coking 70 USD/t (USD 2020) |
| Value B | 140 / 70 USD/t |
| Definition B | Global/regional benchmark prices, USD 2020 |
| Why they differ | Different price populations (Indian import-average vs IEA global benchmark), different base years (2024 vs 2020), and delivery basis (import unit value excludes domestic logistics/plant delivery) |
| Recommended treatment | Recorded as IMPORT_BENCHMARK cross-checks (FINAL_RESOURCE_INTENSITY_MATRIX.csv, FINAL_MASTER_EVIDENCE_DATA.csv). Official freeze prices unchanged (no promotion). |
| Status | SCENARIO_ALTERNATIVES (quantified; not promoted) |
