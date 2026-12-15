// Financial Assessment data layer (Chapter 8).
//
// National figures: read directly from NITI Aayog Vol.1, Chapter 6
// "Financing Net Zero Pathways for India" (pp.114-119 printed, PDF pages
// 159-164), reference_data_workflow/sources/national/NITI_2026_Scenarios_
// Viksit_Bharat_NetZero_Overview_Vol1.pdf -- read directly this session,
// 2026-12-14.
//
// Per-sector figures: this project's OWN model output, NOT an independent
// published estimate. Computed by summing each sector's `total_investment`
// (steel) or `investment_by_route` (cement/aluminium/fertiliser/textile)
// field across every year 2024-2070 in the canonical "niti"-demand static
// run (see scripts/rebake_canonical.py). Units: USD million. This is a
// real, reproducible calculation from the live solver's own capex terms
// (the same capex figures shown in lib/... framework page, sourced from
// each sector's config.yaml) -- not an independent estimate, and not
// cross-checked against a third-party industry-investment study.

export interface NationalInvestmentFigure {
  id: string;
  label: string;
  cps_usd_trillion: number;
  nzs_usd_trillion: number;
  incremental_usd_trillion: number;
  source: "REF-001";
  page: number;
  quote: string;
}

// Figure 6.2, NITI Vol.1 p.116 -- NITI's own sector-wise cumulative
// investment requirement for Net Zero by 2070.
export const NATIONAL_INVESTMENT_BY_SECTOR: NationalInvestmentFigure[] = [
  {
    id: "FIN-01", label: "Power sector",
    cps_usd_trillion: 7.79, nzs_usd_trillion: 12.33, incremental_usd_trillion: 4.54,
    source: "REF-001", page: 116,
    quote: "Figure 6.2: Sector-wise estimates of cumulative and incremental investment requirements for Net Zero by 2070.",
  },
  {
    id: "FIN-02", label: "Transport sector",
    cps_usd_trillion: 3.44, nzs_usd_trillion: 4.30, incremental_usd_trillion: 0.86,
    source: "REF-001", page: 116,
    quote: "Figure 6.2.",
  },
  {
    id: "FIN-03", label: "Industry (including captive power)",
    cps_usd_trillion: 3.42, nzs_usd_trillion: 6.11, incremental_usd_trillion: 2.69,
    source: "REF-001", page: 116,
    quote: "Figure 6.2 -- this is the national 'Industry' bucket NITI Vol.1 models: all of India's industrial sector including captive power, not just the 5 sectors this project models.",
  },
  {
    id: "FIN-04", label: "Total (all 3 sectors)",
    cps_usd_trillion: 14.66, nzs_usd_trillion: 22.74, incremental_usd_trillion: 8.08,
    source: "REF-001", page: 116,
    quote: "Figure 6.2 total. A separate estimate in the same chapter (§6.2.1 text, p.115) gives USD 22.7 trillion cumulative NZS investment through 2070, power >50% of the total, USD 8 trillion front-loaded by 2050 (~USD 5 trillion in power) -- consistent with this table to rounding.",
  },
];

export const NATIONAL_FINANCING_NOTES = {
  globalContext: "Globally, finance for climate action rose to about USD 1.9 trillion annually in 2023 but remained well below the USD 6-9 trillion required annually to stay on a 1.5°C trajectory. 80% of flows concentrate in East Asia, Western Europe and North America.",
  indiaGapEstimate1: "India's cumulative investment needs are estimated at USD 15-20 trillion by 2070 (one cited estimate), translating to USD 300-450 billion per year, compared to current annual flows of USD 135 billion (2024) -- of which only USD 70-80 billion supports clean energy.",
  mobilisationEstimate: "With coordinated domestic and international reforms (deepening the corporate bond market, etc.), the report estimates India can credibly mobilise around USD 16.2 trillion of the USD 22.7 trillion needed by 2070 -- a financing gap of roughly USD 6.5 trillion even under a favourable mobilisation scenario.",
  crossStudyCaveat: "NITI Vol.1 itself notes that CEEW and UBS estimates differ from its own, due to differences in scope, methodology and time-horizon (Figure 6.1) -- it does not present its own USD 22.7tn figure as the only credible number.",
};

// ── Per-sector model-computed cumulative investment, 2024-2070 ──────────
export interface SectorInvestment {
  sector: string;
  cps_usd_million: number;
  nzs_usd_million: number;
}
export const SECTOR_INVESTMENT: SectorInvestment[] = [
  { sector: "Steel",      cps_usd_million: 60484.7,  nzs_usd_million: 72332.5 },
  { sector: "Cement",     cps_usd_million: 462995.5, nzs_usd_million: 489899.0 },
  { sector: "Aluminium",  cps_usd_million: 193156.4, nzs_usd_million: 181530.6 },
  { sector: "Fertiliser", cps_usd_million: 120299.7, nzs_usd_million: 133044.6 },
  { sector: "Textile",    cps_usd_million: 47117.8,  nzs_usd_million: 47112.0 },
];

export const SECTOR_INVESTMENT_TOTAL_CPS_TN =
  SECTOR_INVESTMENT.reduce((s, r) => s + r.cps_usd_million, 0) / 1e6;
export const SECTOR_INVESTMENT_TOTAL_NZS_TN =
  SECTOR_INVESTMENT.reduce((s, r) => s + r.nzs_usd_million, 0) / 1e6;

export const TOP_DOWN_VS_BOTTOM_UP_NOTE =
  "This project's 5 sectors, summed, require ~USD 0.88 trillion (CPS) to ~USD 0.92 trillion (NZS) cumulative investment by 2070 by the live model's own capex terms -- roughly 26% of NITI's national 'Industry' CPS figure (USD 3.42tn) but only ~15% of its NZS figure (USD 6.11tn). This is a real, reportable finding, not a discrepancy to paper over: these 5 sectors are a major but partial share of India's industrial economy (excluding chemicals, auto manufacturing, electronics, pharma, food processing and most captive-power decarbonisation capex), so a share below 100% is expected. The more notable gap is growth rate: NITI's national industry figure grows 79% from CPS to NZS (3.42->6.11), while this project's 5-sector sum grows only ~4.5% (0.88->0.92) -- aluminium's model-computed NZS investment is actually LOWER than CPS (NZS shifts toward lower-capex secondary/scrap routes). This suggests the national NZS industry figure is likely driven substantially by capex this project's current sector models do not yet price -- CCUS infrastructure, green-hydrogen production plant and captive renewable power, each of which exists as a toggle/cap in these models but may not carry its own full capex term in every backend. Flagged as an open item for Phase 1 model extension, not resolved here.";

// ── Implied cost per tonne abated ("marginal abatement cost"-style)
//    for 2 interventions, computed directly: (cumulative total_cost with
//    the intervention minus cumulative total_cost under RUN-0) divided by
//    (cumulative CO2 avoided), summed year-by-year across 2024-2070 from
//    the live solver. This is an UNDISCOUNTED, whole-model total-cost
//    figure (capex + opex + carbon price, everything in the objective),
//    not a standard discounted/levelized MAC curve point -- stated
//    explicitly, not presented as equivalent to one.
export interface ImpliedCostPerTonne {
  sector: string;
  intervention: string;
  deltaCostUSDMillion: number;
  deltaCO2CumulativeMt: number;
  impliedUSDPerTonne: number;
  comparisonNote: string;
}
export const IMPLIED_COST_PER_TONNE: ImpliedCostPerTonne[] = [
  {
    sector: "Steel", intervention: "Comprehensive CCUS deployment (INT-03)",
    deltaCostUSDMillion: 1070604.3, deltaCO2CumulativeMt: -23623.3,
    impliedUSDPerTonne: 45.32,
    comparisonNote: "Consistent in order of magnitude with typically-cited CCUS abatement costs in the literature (commonly USD 40-100/t for industrial CCUS), though this figure is undiscounted and whole-model, not a standard levelized cost.",
  },
  {
    sector: "Aluminium", intervention: "Scrap/secondary supply-cap realignment (INT-04)",
    deltaCostUSDMillion: -505238.6, deltaCO2CumulativeMt: -1661.8,
    impliedUSDPerTonne: -304.02,
    comparisonNote: "Negative (cost-saving), the same DIRECTION the manuscript's own cited source gives (CEEW's MAC curve ranks scrap as the most cost-negative lever, at approximately -USD 25/tCO2), but the MAGNITUDE here is roughly 12x larger. This discrepancy is reported explicitly, not reconciled -- the two figures likely differ in scope (this project's whole-model total-cost change vs CEEW's narrower marginal process-cost estimate) and this has not been independently investigated further.",
  },
];
export const IMPLIED_COST_METHOD_NOTE =
  "This is not a standard discounted or levelized marginal abatement cost (MAC) curve. A proper MAC point requires discounting both the cost and the abatement to present value over the asset's life and expressing the result per tonne of ANNUAL abatement at a reference year, not per tonne of UNDISCOUNTED CUMULATIVE abatement summed across 47 years, as computed here. This simpler calculation (total undiscounted cost change / total undiscounted CO2 change, both cumulative 2024-2070) is presented as an illustrative, directionally useful figure, not a publication-grade MAC curve point -- building the latter is listed as remaining work in the research tracker.";
