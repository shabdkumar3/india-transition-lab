// National-context data layer (Chapter 2: "India and the Transition Challenge").
// Every figure here is either read directly from NITI Aayog's "Scenarios
// Towards Viksit Bharat and Net Zero: An Overview" (Vol.1, 2026) -- the PDF
// at reference_data_workflow/sources/national/NITI_2026_Scenarios_Viksit_
// Bharat_NetZero_Overview_Vol1.pdf, read directly for this extraction on
// 2026-12-14 -- or flagged explicitly where it could not be independently
// verified against a source held locally. Page numbers below are PDF page
// index (0-based + 1 for the printed page shown in the running header).

export interface NationalFigure {
  id: string;
  value: string;
  label: string;
  source: "REF-001"; // NITI Vol.1
  page: number;      // printed page number (PDF page index + offset varies by section; see note field)
  quote: string;      // the exact or near-exact sentence this is drawn from
  note?: string;
}

export const NATIONAL_FIGURES: NationalFigure[] = [
  {
    id: "NF-01", value: "7-8%", label: "Required real GDP growth through 2047",
    source: "REF-001", page: 1,
    quote: "Achieving Viksit Bharat will require sustained high growth of 7-8% over the next 25 years.",
  },
  {
    id: "NF-02", value: "USD 30 trillion", label: "Viksit Bharat 2047 target economy size",
    source: "REF-001", page: 1,
    quote: "...by 2047, the centenary of Independence, India should become Viksit Bharat, a USD 30 trillion developed economy.",
  },
  {
    id: "NF-03", value: "USD 500 billion/yr", label: "Net Zero transition financing requirement",
    source: "REF-001", page: 1,
    quote: "India's Net Zero transition will require around USD 500 billion per annum, far above current annual flows that stand at only one-quarter to one-fifth of this level.",
    note: "First real financing figure found for Chapter 8 (Financial Assessment) -- current flows are ~USD 100-125bn/yr by this statement's own arithmetic, a USD 375-400bn/yr annual gap. Not yet cross-checked against a second source.",
  },
  {
    id: "NF-04", value: "46% / 14.7%", label: "Agriculture: workforce / GVA share (2023-24)",
    source: "REF-001", page: 6,
    quote: "...nearly 46% of the workforce is in agriculture, generating about 14.7% of Gross Value Added (GVA) in 2023-24 (PLFS 2023-24).",
  },
  {
    id: "NF-05", value: "~18%", label: "Manufacturing GVA share (vs China ~25%, Vietnam ~24%)",
    source: "REF-001", page: 6,
    quote: "Manufacturing share is around 18%, which highlights the substantial opportunity to expand labour-intensive and high-productivity industry... (China-~25% & Vietnam-~24%).",
    note: "This is manufacturing specifically, a narrower measure than 'industry' (manufacturing + construction + utilities + mining). Do not conflate with the broader industry GVA share used elsewhere on this site.",
  },
  {
    id: "NF-06", value: "55% / 30%", label: "Services: GVA / workforce share (2023-24)",
    source: "REF-001", page: 6,
    quote: "Services contribute 55% to Gross Value Added (GVA) while employing 30% of the workforce.",
  },
  {
    id: "NF-07", value: "53% → 63-67%", label: "Industry's share of national final energy demand, 2025 → 2070",
    source: "REF-001", page: 49,
    quote: "Industry becomes the dominant force in India's energy demand, with its share rising from 53% in 2025 to 63-67% by 2070. This surge is driven by rising per-capita consumption of steel, cement, and aluminium... fuel consumption increases by more than 3 times in CPS and more than 2.5 times in NZS.",
    note: "This is the direct, sourced justification for why these 5 sectors are the right ones to study: industry overtakes every other sector as the dominant driver of national energy demand growth, and steel/cement/aluminium are named explicitly.",
  },
  {
    id: "NF-08", value: "1,811 / 1,465 Mtoe", label: "Final energy demand, 2070, CPS vs NZS",
    source: "REF-001", page: 49,
    quote: "Figure 4.1: Final Energy Demand Projections, Mtoe -- 2070 CPS 1811, NZS 1465.",
  },
  {
    id: "NF-09", value: "Coal 30%→3%, RE 32%→63%", label: "Primary energy supply mix, 2070, CPS vs NZS",
    source: "REF-001", page: 51,
    quote: "By 2070, fossil fuel shares in Current Policy Scenario (CPS) are coal at 30%, oil at 16%, and gas at 8%, while renewables reach 32%. In NZ Scenario, the share of coal, oil and gas is 3%, 7% and 4% respectively, while RE contributed 63% by 2070.",
  },
  {
    id: "NF-10", value: "21% → 60% (NZS) vs 40% (CPS)", label: "Electricity's share of final energy, 2025 → 2070",
    source: "REF-001", page: 62,
    quote: "Under the Net Zero Scenario (NZS), electricity's share of final energy is projected to increase from 21% in 2025 to 60% by 2070 compared to 40% in Current Policy Scenario (CPS).",
  },
  {
    id: "NF-11", value: "402 → 345 Mt (CPS 2050→2070)", label: "National oil demand, CPS vs NZS",
    source: "REF-001", page: 53,
    quote: "Figure 4.5: Projected Oil demand under CPS and NZS -- 2050: CPS 402 / NZS 257; 2070: CPS 345 / NZS 149 (Million Tonnes).",
  },
];

// ── CPS vs NZS production comparison, by sector, from each sector's own
//    manuscript RUN-0 (verified against the manuscripts directly, see
//    RESEARCH_SYSTEM_PLAN.md section "5-sector verification matrix").
//    This is model output, not an independent NITI Vol.4 figure -- the
//    distinction matters, see the note.
export interface SectorTransitionRow {
  sector: string;
  demand2070: string;      // same under both scenarios (fixed demand trajectory)
  co2_2070_cps: string;
  co2_2070_nzs: string;
  reduction: string;
}
export const SECTOR_TRANSITION_TABLE: SectorTransitionRow[] = [
  { sector: "Steel",      demand2070: "821 Mt",   co2_2070_cps: "645.8 Mt", co2_2070_nzs: "51.6 Mt",  reduction: "-92.0%" },
  { sector: "Cement",     demand2070: "1,900 Mt", co2_2070_cps: "614.7 Mt", co2_2070_nzs: "557.7 Mt", reduction: "-9.3%" },
  { sector: "Aluminium",  demand2070: "38 Mt",    co2_2070_cps: "59.1 Mt",  co2_2070_nzs: "43.8 Mt",  reduction: "-25.9%" },
  { sector: "Fertiliser", demand2070: "~40 Mt NH₃", co2_2070_cps: "4.5 Mt",  co2_2070_nzs: "3.0 Mt",   reduction: "-33.9%" },
  { sector: "Textile",    demand2070: "61 Mt",    co2_2070_cps: "7.5 Mt",   co2_2070_nzs: "1.1 Mt",   reduction: "-85.5%" },
];
export const SECTOR_TRANSITION_NOTE =
  "These CPS/NZS figures are THIS PROJECT'S OWN model output (RUN-0 under each sector's internally-configured NZS carbon-price and technology-availability assumptions), not an independent NITI Vol.4 scenario result. NITI Vol.4 (the sector-specific pathways volume where an official Table E1 CPS/NZS comparison would live) is not held locally this session and its figures could not be independently re-verified here -- see the Research Gaps below for a documented, previously-found inconsistency specifically regarding cement's Vol.4 demand figure. Cement's unusually small CPS→NZS reduction (-9.3%, far below steel's -92.0%) reflects that ~55-60% of cement's emissions are process CO2 from limestone calcination, which no technology switch alone removes -- this is a genuine structural finding, documented in the cement manuscript and the Methodology page, not a modelling error.";

// ── National primary energy supply mix, 2070, CPS vs NZS (NITI Vol.1,
//    Figure 4.3, p.51) -- the real, sourced equivalent of an energy
//    supply/demand breakdown, visualised here as a stacked comparison
//    rather than a Sankey diagram, since the underlying PDF extraction
//    did not yield the year-by-year, source-to-sector flow data a true
//    Sankey needs (see RESEARCH_SYSTEM_PLAN.md for this scoping note).
export interface EnergyMixRow {
  scenario: "CPS" | "NZS";
  coal: number; oil: number; gas: number; renewables: number; other: number;
}
// coal/oil/gas/renewables are the 4 categories the source text names
// explicitly with numbers; "other" is the arithmetic residual to 100%
// (Figure 4.3's legend also lists Nuclear and Bioenergy as separate
// categories, but the source text extracted did not give their
// individual 2070 percentages) -- shown honestly as an unlabelled
// residual, not invented or silently folded into renewables.
export const ENERGY_MIX_2070: EnergyMixRow[] = [
  { scenario: "CPS", coal: 30, oil: 16, gas: 8, renewables: 32, other: 14 },
  { scenario: "NZS", coal: 3, oil: 7, gas: 4, renewables: 63, other: 23 },
];

// ── Genuine evidence conflicts carried over from lib/briefing-data.ts GAPS
//    (already-extracted, carefully page-cited findings about where NITI's
//    own volumes disagree with each other or with this project's repo --
//    surfaced here for the first time; previously only counted, never shown).
export const NATIONAL_EVIDENCE_GAPS_NOTE =
  "8 documented evidence gaps/conflicts exist in this project's gap register (lib/briefing-data.ts GAPS), extracted in an earlier session with page-level citations. 3 concern national-level figures specifically: Vol.4's cement 2070 demand is reported identically under CPS and NZS (1,985 Mt per Table E1 and §3.2.2 text), which conflicts with this repo's own cement model config (1,900 Mt) and with an uncited figure in an internal project document (~800/~700 Mt CPS/NZS) -- no printed Vol.4 source value was found to support either repo figure. A second gap documents further Vol.1-vs-Vol.4 internal disagreements (industry green-hydrogen 2070: 19 vs 24 Mt CPS, 35 vs 42 Mt NZS; CCUS 2050 NZS: ~35 vs ~100 Mt CO2/yr). These are reported as open, unresolved evidence conflicts, not silently picked one way.";
