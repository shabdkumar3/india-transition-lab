// Thesis Repository (Chapter 11) data layer.
//
// Builds a proper academic bibliography from the already-verified
// EXTERNAL_SOURCES (lib/briefing-data.ts), writes out the actual
// mathematical formulation matching the real solver code (verified
// against optimization/objective.py and constraints.py directly, not
// re-derived from memory), and lists exact reproducible experiment
// payloads already used elsewhere on this site -- not placeholders.

import { EXTERNAL_SOURCES, type Source } from "./briefing-data";

/** Format one source as a single reference-list entry, author-date style
 *  (institution standing in for author, since these are institutional
 *  publications, not individually authored papers). */
export function formatCitation(s: Source): string {
  const year = s.year ?? "n.d.";
  return `${s.institution} (${year}). ${s.title}. ${s.geography !== "India" ? s.geography + ". " : ""}Retrieved from ${s.url}`;
}

export const BIBLIOGRAPHY: { id: string; citation: string; category: string }[] =
  [...EXTERNAL_SOURCES]
    .sort((a, b) => a.institution.localeCompare(b.institution))
    .map(s => ({ id: s.id, citation: formatCitation(s), category: s.category }));

export interface MathBlock {
  title: string;
  latex: string;     // written in plain-text math notation (sets/sums), not actual LaTeX rendering
  note: string;
}

// Verified directly against steel's optimization/objective.py and the
// scipy-based sectors' build_milp() functions on 2026-12-15 -- this is
// the actual formulation the deployed solvers use, not a textbook MILP
// template.
export const MATH_FORMULATION: MathBlock[] = [
  {
    title: "Decision variables",
    latex: "NCAP[i,t], CAP[i,t], ACT[i,t] for each route i in routes, year t in {2024,...,2070}\nRES[r,t] for each resource r (iron ore, coking coal, hydrogen, scrap, etc.)\nRET[i,t]  -- capacity retired at route i, year t\nSLACK[t]  -- unmet demand in year t (penalised, not hard-constrained, to keep the LP always feasible)",
    note: "NCAP = new capacity added that year; CAP = cumulative installed capacity; ACT = actual production/activity level, bounded above by CAP. Variables are continuous (scipy-based sectors) or mixed-integer for new-build decisions (steel's Pyomo/HiGHS model).",
  },
  {
    title: "Objective function (cost minimisation)",
    latex: "minimize  Σ_t  df[t] * [ Σ_i ( annCapex[i] * NCAP[i,t] + (FOM[i]+VOM[i]) * ACT[i,t] )\n                      + Σ_r  price[r,t] * RES[r,t]\n                      + carbonPrice[t] * CO2[t]\n                      + 10000 * SLACK[t] ]",
    note: "df[t] is the year's discount factor. The shortfall penalty (10,000 $/unit on SLACK) is set deliberately high so the solver only uses it when every other route is genuinely infeasible, keeping the LP solvable even under an aggressive combined-intervention test rather than returning no solution at all.",
  },
  {
    title: "Demand satisfaction",
    latex: "Σ_i ACT[i,t] + SLACK[t]  =  Demand[t]   for every year t",
    note: "Verified directly from the solver's own output (see Validation & Uncertainty, Mathematical Verification): across all 10 canonical runs checked, SLACK[t] is exactly zero at 2070 and production sums to demand within 0.0001 Mt.",
  },
  {
    title: "Capacity accounting",
    latex: "CAP[i,t]  =  CAP[i,t-1] + NCAP[i,t] - RET[i,t]\nACT[i,t]  ≤  CAP[i,t]\nNCAP[i,t]  ≤  maxRampRate[i]   (route-specific build-speed limit)",
    note: "This is the mechanism behind every 'supply cap binds before price matters' finding on this site: a route cannot scale faster than its own ramp-rate limit regardless of how favourable its economics become.",
  },
  {
    title: "Resource accounting",
    latex: "RES[r,t]  =  Σ_i ACT[i,t] * Intensity[i,r,t]",
    note: "Intensity[i,r,t] is the per-tonne consumption of resource r by route i in year t, read through a provenance gate (see Validation & Uncertainty, steel re-investigation) that permits only EXTERNAL, PROJECT_PROPOSAL or explicitly-allowed EXTERNAL_PENDING coefficients -- never a silently-zeroed one.",
  },
];

export interface ReproducibleRun {
  label: string;
  endpoint: string;
  payload: string;
  resultNote: string;
}
export const REPRODUCIBLE_RUNS: ReproducibleRun[] = [
  {
    label: "Steel RUN-0 (CPS), canonical niti demand",
    endpoint: "POST /steel/api/run",
    payload: `{"scenario":"CPS","overrides":{"demand_anchors":{"2024":144.29,"2050":624.0,"2070":821.0}}}`,
    resultNote: "2070 CO2 total = 645.8198 Mt (verified 2026-12-14/15, matches the steel manuscript exactly)",
  },
  {
    label: "Steel Proposed Integrated Scenario (INT-01+03+05 combined)",
    endpoint: "POST /steel/api/lab/run",
    payload: `{"scenario":"LAB","carbon_price":{"2024":2,"2030":15,"2050":80,"2070":130},"ccus":true,"scrap_collection_rate":0.90,"demand_anchors":{"2024":144.29,"2050":624.0,"2070":821.0},"use_dynamic_scrap":true,"use_endogenous_learning":true}`,
    resultNote: "2070 CO2 total = 306.12 Mt (-52.6% vs RUN-0) -- see Interventions & Scenario Builder, Module J",
  },
  {
    label: "Cement RUN-0 (CPS), canonical niti demand",
    endpoint: "POST /cement/api/run",
    payload: `{"scenario":"CPS","overrides":{"demand_model":"niti"}}`,
    resultNote: "2070 CO2 total = 612.2419 Mt. Note: differs from the manuscript's own no-override RUN-0 (614.68 Mt) by a documented, investigated ~0.4% -- see Research Overview data-ownership notes for the reconciliation.",
  },
  {
    label: "Cement Proposed Integrated Scenario (INT-02+03+04 combined)",
    endpoint: "POST /cement/api/lab",
    payload: `{"scenario":"CPS","overrides":{"sec_improvement":{"2024":0,"2030":0.03,"2050":0.08,"2070":0.14},"ccus_pilot_cap_mt":0.67,"ccus_pilot_cutoff_year":2035,"carbon_price":{"2024":2,"2030":15,"2050":80,"2070":130}}}`,
    resultNote: "2070 CO2 total = 578.7931 Mt (-5.84% vs RUN-0)",
  },
  {
    label: "Steel iron-ore price sensitivity (+15%)",
    endpoint: "direct solver call",
    payload: `scenario="cps", overrides={"resource_prices.iron_ore.value": 92.0}`,
    resultNote: "2070 CO2 total = 567.0113 Mt (-12.2% vs baseline) -- see Validation & Uncertainty, steel re-investigation",
  },
];

export const CODE_ANNEXURE_NOTE =
  "This project's optimisation models are organised as: steel (Pyomo + HiGHS MILP, variables indexed by route and year, objective and constraints in separate modules for the cost function and the physical/supply limits respectively); cement, aluminium, fertiliser and textile (scipy.optimize.milp, each sector's own route-cost-and-constraint builder function). Every sector's config file (YAML) carries, for every numeric parameter, an explicit provenance tag (EXTERNAL, PROJECT_PROPOSAL, EXTERNAL_PENDING, or FROZEN_EXTERNAL) and, where applicable, its original source citation and unit-conversion formula -- the same discipline that made the capex correction (Sector & Technology Assessment) and the steel sensitivity re-investigation (Validation & Uncertainty) possible to perform and cite precisely.";
