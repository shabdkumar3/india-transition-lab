// Historical calibration data (Chapter 9, Validation & Uncertainty).
//
// Independently researched from government and industry-body sources on
// 2026-12-14 (Ministry of Steel, Ministry of Mines/IBM, Department of
// Fertilizers, Infomerics/CMA-sourced cement data, IBEF/CEIC textile
// data) rather than assumed from this project's own configuration.
// Compared against each sector's own model-calibrated 2024 baseline.
//
// Data completeness varies sharply by sector -- reported honestly rather
// than filled in. Only steel has a sufficiently complete, consistent
// multi-year published series to support a real deviation calculation;
// the other 4 sectors are reported as single-point comparisons against
// the best available recent figure, with the specific gap stated.

export interface HistoricalDataPoint {
  sector: string;
  year: string;            // calendar or fiscal year as published
  value: number;
  unit: string;
  source: string;
  sourceDetail: string;
}

export const HISTORICAL_PRODUCTION: HistoricalDataPoint[] = [
  // Steel -- World Steel Association figures as republished by the
  // Ministry of Steel, calendar year.
  { sector: "Steel", year: "2017", value: 102, unit: "Mt crude steel", source: "Ministry of Steel", sourceDetail: "World Steel Association calendar-year data, republished in Ministry of Steel sector overviews" },
  { sector: "Steel", year: "2018", value: 109, unit: "Mt crude steel", source: "Ministry of Steel", sourceDetail: "as above" },
  { sector: "Steel", year: "2019", value: 111, unit: "Mt crude steel", source: "Ministry of Steel", sourceDetail: "as above" },
  { sector: "Steel", year: "2020", value: 100, unit: "Mt crude steel", source: "Ministry of Steel", sourceDetail: "as above (COVID-19 disruption year)" },
  { sector: "Steel", year: "2021", value: 118, unit: "Mt crude steel", source: "Ministry of Steel", sourceDetail: "as above" },
  { sector: "Steel", year: "2022", value: 125, unit: "Mt crude steel", source: "Ministry of Steel", sourceDetail: "as above" },
  { sector: "Steel", year: "2023", value: 141, unit: "Mt crude steel", source: "Ministry of Steel", sourceDetail: "as above" },
  { sector: "Steel", year: "2024", value: 149.4, unit: "Mt crude steel", source: "Ministry of Steel", sourceDetail: "calendar-year figure, Ministry overview" },
  // JPC fiscal-year series (April-March), reported separately as the
  // convention differs from the calendar-year series above and the two
  // should not be averaged together.
  { sector: "Steel", year: "FY2019-20", value: 109.137, unit: "Mt crude steel", source: "Joint Plant Committee", sourceDetail: "JPC fiscal-year statistics" },
  { sector: "Steel", year: "FY2020-21", value: 103.54, unit: "Mt crude steel", source: "Joint Plant Committee", sourceDetail: "as above" },
  { sector: "Steel", year: "FY2021-22", value: 120.29, unit: "Mt crude steel", source: "Joint Plant Committee", sourceDetail: "as above" },
  { sector: "Steel", year: "FY2022-23", value: 127.20, unit: "Mt crude steel", source: "Joint Plant Committee", sourceDetail: "as above" },
  { sector: "Steel", year: "FY2023-24", value: 144.30, unit: "Mt crude steel", source: "Joint Plant Committee", sourceDetail: "as above" },
  { sector: "Steel", year: "FY2024-25", value: 151.97, unit: "Mt crude steel", source: "Joint Plant Committee", sourceDetail: "provisional" },

  // Cement -- fiscal year, Indian Bureau of Mines / industry reports.
  // Sources disagree on several years (noted in the calibration summary).
  { sector: "Cement", year: "FY2017-18", value: 297.71, unit: "Mt cement", source: "Indian Bureau of Mines", sourceDetail: "IBM Cement commodity report" },
  { sector: "Cement", year: "FY2018-19", value: 337.32, unit: "Mt cement", source: "Indian Bureau of Mines", sourceDetail: "IBM figure; an IBEF-cited deck gives 304.2 Mt for the same year -- sources disagree" },
  { sector: "Cement", year: "FY2019-20", value: 334.37, unit: "Mt cement", source: "Indian Bureau of Mines", sourceDetail: "IBM Cement commodity report" },
  { sector: "Cement", year: "FY2020-21", value: 299.94, unit: "Mt cement", source: "Indian Bureau of Mines", sourceDetail: "a CMA-sourced figure for the same year gives 294.4 Mt" },
  { sector: "Cement", year: "FY2021-22", value: 360.19, unit: "Mt cement", source: "Indian Bureau of Mines", sourceDetail: "a CMA-sourced figure for the same year gives 355.46 Mt" },
  { sector: "Cement", year: "FY2023-24", value: 427, unit: "Mt cement", source: "Infomerics industry report", sourceDetail: "November 2024 report; not an IBM/CMA primary figure" },

  // Aluminium -- Ministry of Mines fiscal-year figures (precise, early
  // years); later years from secondary sources that disagree with each
  // other, noted explicitly.
  { sector: "Aluminium", year: "FY2018-19", value: 3.70, unit: "Mt primary aluminium", source: "Ministry of Mines", sourceDetail: "9% increase over prior year" },
  { sector: "Aluminium", year: "FY2019-20", value: 3.635, unit: "Mt primary aluminium", source: "Ministry of Mines", sourceDetail: "official production table" },
  { sector: "Aluminium", year: "FY2020-21", value: 3.619, unit: "Mt primary aluminium", source: "Ministry of Mines", sourceDetail: "provisional" },
  { sector: "Aluminium", year: "FY2023-24 (est.)", value: 4.1, unit: "Mt primary aluminium", source: "Secondary industry sources", sourceDetail: "estimates for this year range 4.0-4.2 Mt across sources; one AL Circle figure of >4.5 Mt looks inconsistent with the others and is not used here" },

  // Fertiliser -- Department of Fertilizers (urea) + CEEW (ammonia,
  // approximate). Urea and ammonia are not the same molecule; conversion
  // uses urea's known ~0.567 NH3-equivalent mass fraction where stated.
  { sector: "Fertiliser", year: "FY2018-19", value: 23.9, unit: "Mt urea", source: "CRU industry report", sourceDetail: "0.5% decline from the prior year" },
  { sector: "Fertiliser", year: "FY2021-22", value: 25.07, unit: "Mt urea", source: "Department of Fertilizers", sourceDetail: "lowest year in the FY22-FY25 window" },
  { sector: "Fertiliser", year: "FY2023-24", value: 31.4, unit: "Mt urea", source: "Ministry of Chemicals and Fertilizers", sourceDetail: "record high, per PIB press release" },
  { sector: "Fertiliser", year: "2020s (approx.)", value: 18, unit: "Mt ammonia (NH3)", source: "CEEW estimate", sourceDetail: "India's total ammonia consumption for fertiliser production (urea + DAP + other complex fertilisers), stated as a 17-19 Mt/yr range, not a single-year figure" },

  // Textile -- incomplete; cotton (bales) and man-made fibre (tonnes)
  // cannot be summed directly without a bale-to-tonne conversion, and no
  // single source gives total fibre production including wool/jute/silk.
  { sector: "Textile", year: "FY2018", value: 6.29, unit: "Mt raw cotton (37.3M bales @ 170kg)", source: "IBEF industry report", sourceDetail: "cotton only, not total fibre" },
  { sector: "Textile", year: "FY2017", value: 1.364, unit: "Mt man-made fibre", source: "IBEF industry report", sourceDetail: "MMF only, not total fibre" },
  { sector: "Textile", year: "FY2024 (approx.)", value: 5.44, unit: "Mt raw cotton (~32M bales)", source: "Industry report", sourceDetail: "cotton only; no matching-year MMF figure found" },
];

export interface SectorCalibrationSummary {
  sector: string;
  modelValue2024: number;
  modelUnit: string;
  comparisonValue: number;
  comparisonYear: string;
  comparisonSource: string;
  deviationPct: number | null;
  assessment: string;
}
export const SECTOR_CALIBRATION: SectorCalibrationSummary[] = [
  {
    sector: "Steel", modelValue2024: 144.29, modelUnit: "Mt crude steel",
    comparisonValue: 149.4, comparisonYear: "CY2024", comparisonSource: "Ministry of Steel (World Steel Association figures)",
    deviationPct: -3.42,
    assessment: "Close match. Against the fiscal-year 2024-25 JPC figure (151.97 Mt, provisional) the deviation is -5.1% instead -- the two published series differ because one is calendar-year and the other fiscal-year, not because of a calibration error. Both deviations are small relative to the scale of change (~5.7x) the model projects to 2070, and the model's anchor sits consistently on the lower, more conservative side of the two published figures.",
  },
  {
    sector: "Cement", modelValue2024: 395, modelUnit: "Mt cement",
    comparisonValue: 427, comparisonYear: "FY2023-24", comparisonSource: "Infomerics industry report",
    deviationPct: -7.49,
    assessment: "A real, larger gap than steel's. Published cement production figures for this sector disagree with each other by 1-5% even between official-source years (e.g. FY2020-21: 299.94 Mt per IBM vs 294.4 Mt per a CMA-sourced figure), so part of this gap reflects genuine data uncertainty, not only model calibration error. The model's anchor is below the single most recent figure found; a lower-uncertainty comparison would need the Cement Manufacturers Association's own primary series, not located in this research pass.",
  },
  {
    sector: "Aluminium", modelValue2024: 4.4, modelUnit: "Mt primary aluminium",
    comparisonValue: 4.1, comparisonYear: "FY2023-24 (est.)", comparisonSource: "Secondary industry sources (range 4.0-4.2 Mt)",
    deviationPct: 7.32,
    assessment: "The model's anchor sits slightly above the available estimate range, the opposite direction from steel and cement. The underlying FY2024 figure itself is not well-established -- sources disagree by up to 10% for this specific year, and no primary International Aluminium Institute country-level series was located in this research pass.",
  },
  {
    sector: "Fertiliser", modelValue2024: 17.3, modelUnit: "Mt ammonia (NH3)",
    comparisonValue: 18, comparisonYear: "2020s (approx.)", comparisonSource: "CEEW estimate (17-19 Mt/yr range)",
    deviationPct: -3.89,
    assessment: "Within the cited estimate range, though the comparison figure is itself a multi-year approximation rather than a single official annual ammonia statistic -- no government series reporting ammonia (as distinct from urea) production by year was located. Urea production, which is tracked officially, rose from 23.9 Mt (FY2018-19) to a record 31.4 Mt (FY2023-24), a trajectory the model's own demand ramp is broadly consistent with in direction, though not expressed in the same unit as a direct check.",
  },
  {
    sector: "Textile", modelValue2024: 8.4, modelUnit: "Mt fibre (all types)",
    comparisonValue: 6.8, comparisonYear: "FY2024 (approx.)", comparisonSource: "Cotton + man-made fibre, summed from non-matching years",
    deviationPct: null,
    assessment: "A precise deviation cannot be honestly computed: available cotton and man-made-fibre figures come from different years and measurement conventions (bales vs tonnes), and this project's 'all fibre' scope also includes categories (wool, jute, silk, other) for which no production series was located in this research pass. The approximate cotton+MMF total (~6.8 Mt) is lower than the model's 8.4 Mt figure, directionally consistent with the model including fibre categories the available two-component estimate omits, but this is an inference, not a verified reconciliation.",
  },
];

export const CALIBRATION_METHOD_NOTE =
  "A full historical-calibration exercise, as an academic evaluator would expect, compares a multi-year simulated trajectory against a multi-year observed series using an error metric such as MAE or RMSE. That was not possible for 4 of the 5 sectors in this research pass: steel is the only sector with a sufficiently complete, single-convention published series (2017-2024) to support more than a single-point check, and even steel's model only takes 2024 as a fixed calibration anchor -- it does not independently simulate 2017-2023, so no genuine multi-year residual exists to compute MAE/RMSE against. What follows is therefore reported as single-point anchor validation for all 5 sectors, which is a real and useful check, but a narrower one than full trajectory validation. Closing this gap would require either extending each model to simulate historical years under historical conditions (a model-structure change) or obtaining a primary multi-year series from each sector's own authoritative body (Joint Plant Committee for steel, Cement Manufacturers Association for cement, International Aluminium Institute for aluminium, the Fertiliser Association of India for ammonia, and the Office of the Textile Commissioner for fibre) -- none of which was accessible in this research pass beyond the figures cited above.";
