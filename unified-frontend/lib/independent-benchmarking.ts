// Independent benchmarking (Chapter 9, Validation & Uncertainty).
//
// Compares this project's own model output against the ORIGINAL
// published projections of the two sector-specific NITI Aayog roadmaps
// held locally (reference_data_workflow/sources/cement/ and /aluminium/),
// read directly on 2026-12-15 -- not the model-fitted "niti" demand
// anchor already used elsewhere on this site, but the roadmap's own
// stated Business-As-Usual and net-zero-achievable emissions figures.

export interface BenchmarkFigure {
  sector: string;
  source: string;           // publication
  page: number;
  quote: string;
  production2023or2024: string;
  production2070: string;
  emissions2070_BAU: string;
  emissions2070_NZ: string | null; // null where not located in the source
}

export const ROADMAP_BENCHMARKS: BenchmarkFigure[] = [
  {
    sector: "Cement",
    source: "NITI Aayog, Roadmap for Cement Sector Decarbonisation (2026)",
    page: 44,
    quote: "India's cement production is projected to rise nearly sevenfold, from 334 Mt per year in 2020 to 2,100 Mt by 2070... Emissions are projected to increase from 246 MtCO2e in 2023 to 1,323 MtCO2e by 2070 due to demand growth. However, through the implementation of key levers such as alternative fuels (AF), decarbonisation of electricity, clinker substitutes and CCUS, emissions are expected to be reduced to approximately 198-252 MtCO2e by 2070.",
    production2023or2024: "391 Mt (2023) / 427 Mt (FY2023-24)",
    production2070: "2,100 Mt",
    emissions2070_BAU: "1,323 MtCO2e",
    emissions2070_NZ: "198-252 MtCO2e",
  },
  {
    sector: "Aluminium",
    source: "NITI Aayog, Roadmap for Aluminium Sector Decarbonisation (2026)",
    page: 7,
    quote: "Production is expected to rise from 4 MT in 2023 to 37 MT in 2070. However, this expansion will face several challenges, as the sector is projected to increase GHG emissions from 83 million tonnes of CO2 equivalent (MTCO2e) to 376 MTCO2e annually in 2070, under the Business-As-Usual scenario.",
    production2023or2024: "4 Mt (2023)",
    production2070: "37 Mt",
    emissions2070_BAU: "376 MTCO2e",
    emissions2070_NZ: null,
  },
];

export interface BenchmarkComparison {
  sector: string;
  projectCPS2070: number;
  projectNZS2070: number;
  roadmapBAU2070: number;
  roadmapNZ2070: number | null;
  demandAssumptionNote: string;
  cpsVsBauNote: string;
  nzsVsNzNote: string;
}
export const BENCHMARK_COMPARISONS: BenchmarkComparison[] = [
  {
    sector: "Cement",
    projectCPS2070: 614.68, projectNZS2070: 557.7,
    roadmapBAU2070: 1323, roadmapNZ2070: 225, // midpoint of 198-252
    demandAssumptionNote: "This project's model uses a 1,900 Mt 2070 demand anchor; the Cement Roadmap's own figure is 2,100 Mt, and NITI Vol.4's Table E1 gives a third figure, 1,985 Mt -- a three-way disagreement within NITI's own published material, already documented as a research gap elsewhere on this site. The Roadmap itself states explicitly that its demand figures (CMA-sourced) and NITI Aayog's macro-economic scenario figures 'are therefore not directly comparable' -- an acknowledgement from the source itself, not an inference drawn here.",
    cpsVsBauNote: "This project's CPS (614.68 Mt) sits well below the Roadmap's own BAU figure (1,323 Mt) -- less than half. This is expected in direction (CPS already assumes some decarbonisation policy, unlike a pure no-intervention BAU case) but the SCALE of the gap, combined with the demand-assumption mismatch above, means the two numbers answer different questions and should not be read as a direct validation check of CPS against BAU.",
    nzsVsNzNote: "This project's NZS (557.7 Mt) is 2.2-2.8x HIGHER than the Roadmap's own stated net-zero-achievable range (198-252 Mt, midpoint 225 Mt). This is the more serious, genuinely comparable discrepancy: both scenarios are meant to represent an ambitious, lever-maximised decarbonisation case for the same sector. The Roadmap's own breakdown attributes 35-54% of its total reduction to CCUS alone -- the single largest lever by a wide margin -- so the most likely explanation is that this project's NZS does not activate CCUS as aggressively, or over as long a ramp period, as the Roadmap's own net-zero case assumes. This has not been independently confirmed by re-running the model with a CCUS-maximised configuration; it is reported as the leading hypothesis, not a settled finding.",
  },
  {
    sector: "Aluminium",
    projectCPS2070: 59.1, projectNZS2070: 43.8,
    roadmapBAU2070: 376, roadmapNZ2070: null,
    demandAssumptionNote: "Production assumptions align closely: the Roadmap's own 2070 figure (37 Mt) is within 2.6% of this project's 38 Mt demand anchor, and its 2023 anchor (4 Mt) is close to this project's 4.4 Mt figure for 2024 -- unlike cement, aluminium's demand assumptions do not appear to be a source of disagreement.",
    cpsVsBauNote: "This project's CPS (59.1 Mt) is dramatically lower than the Roadmap's own BAU figure (376 Mt) -- about 84% lower, a far larger gap than cement's equivalent comparison. Since the production assumptions match closely, this gap is not explained by a demand mismatch; it indicates that this project's CPS (current policy, not no-policy) scenario already assumes substantially more abatement than a genuine business-as-usual case would, which is consistent with CPS's definition but means the two figures are not a like-for-like check.",
    nzsVsNzNote: "The Roadmap's own net-zero-achievable emissions figure for aluminium was not located in this research pass (its decarbonisation levers are presented differently from cement's clean BAU-to-net-zero waterfall), so this project's NZS (43.8 Mt) cannot currently be benchmarked against a published aluminium-specific net-zero target. This is reported as an open gap, not inferred from an unrelated figure.",
  },
];

export const BENCHMARKING_SCOPE_NOTE =
  "This benchmarking exercise is limited to the 2 sectors (cement, aluminium) for which a NITI Aayog sector-specific decarbonisation roadmap with an explicit, quantified Business-As-Usual and/or net-zero emissions trajectory is held locally. Steel, fertiliser and textile's comparisons elsewhere on this site are against the broader literature's qualitative levers and assumptions (see each sector's 'What the literature says' section), not against an equivalent quantified third-party BAU/NZ trajectory -- no equivalent document for those 3 sectors was located in this research pass.";
