// Research Overview (Chapter 1) — single source of truth for the
// project's title, research question, objectives, scope and original
// contribution. Centrally configurable, per the explicit instruction
// that the title and subtitle "keep both centrally configurable" —
// changing them here changes every page that imports from this file.

export const RESEARCH_TITLE = "India's Industrial Transition towards Net Zero 2070";
export const RESEARCH_SUBTITLE = "An Integrated Assessment of Technology Pathways, Policy Interventions, Resource Constraints and Financial Implications";

export const RESEARCH_QUESTION =
  "How do India's published industrial decarbonisation pathways change when additional policy, technology, financing and resource constraints are explicitly modelled, and what are the implications for emissions, investment and implementation feasibility?";

export const RESEARCH_OBJECTIVES: string[] = [
  "Establish India's national economic and industrial-emissions context, and the specific justification, traced to a primary source, for why steel, cement, aluminium, fertiliser and textile are the right 5 sectors to model in depth.",
  "Independently triangulate each sector's demand, technology and emissions assumptions against 2-3 primary published sources (one government, one international, one industry/academic), and report where those sources converge, diverge, or leave a gap this research can test.",
  "Build and run sector-specific cost-minimising optimisation models (MILP for steel, LP/MILP for cement, aluminium, fertiliser and textile) that reproduce each sector's current-policy (CPS) and net-zero (NZS) trajectories under stated, sourced assumptions.",
  "Identify and test individual candidate interventions (25 across the 5 sectors) that the reviewed literature names as decarbonisation levers but does not itself model inside a route-choice optimisation framework — the specific, repeatable gap this research closes.",
  "Combine interventions into an original, integrated scenario per sector where methodologically defensible, and characterise how the combined effect differs from the sum of individual effects (interaction, synergy or null interaction) — the project's primary original contribution.",
  "Quantify the financial implications of the modelled pathways, and validate the models against historical production data, published roadmap benchmarks and internal mathematical consistency checks, reporting every limitation found rather than only favourable results.",
];

export const RESEARCH_SCOPE_IN: string[] = [
  "5 industrial sub-sectors: steel, cement, aluminium, nitrogenous fertiliser (ammonia/urea), and textile (fibre processing).",
  "India only, 2024-2070, at a national (not state or plant) level of resolution.",
  "Direct process and energy-combustion CO2 emissions from each sector's own production routes (Scope 1), plus the electricity-sector emissions embedded in each route's power consumption (an indirect, Scope-2-like term, computed via the grid-emission-intensity trajectory each model uses).",
  "Two primary scenarios per sector (CPS and NZS) plus an original integrated scenario combining live interventions, where a combinable set of live interventions exists.",
];

export const RESEARCH_SCOPE_OUT: string[] = [
  "Other energy-intensive industrial sub-sectors (chemicals, petrochemicals, pulp and paper, glass, non-ferrous metals other than aluminium, etc.) — not modelled, and excluded explicitly from any claim about 'industry' as a whole.",
  "Non-CO2 greenhouse gases are not separately itemised in most of this project's own model output; where a cited external source reports MtCO2e (CO2-equivalent, including other GHGs), this is noted explicitly rather than treated as directly comparable to this project's own CO2-only figures.",
  "Upstream (Scope 3) emissions — e.g. iron ore mining, imported coal extraction, embodied emissions in imported equipment — are out of scope for all 5 sectors.",
  "Sub-national analysis (state-level policy variation, specific plant locations or clusters) is out of scope; demand and policy parameters are modelled at the national level only.",
  "A dedicated, separate presentation-mode interface was deliberately deferred, per an explicit instruction, and is not part of this research platform's current scope.",
];

export const ORIGINAL_CONTRIBUTION =
  "This project's original contribution is not the national decarbonisation question itself, which NITI Aayog, CEEW, IEA and the sector-specific industry bodies have already addressed at a qualitative-lever or aggregate-scenario level. The contribution is the route-choice optimisation layer underneath that question: for each of the 5 sectors, this research builds a cost-minimising model that must choose, year by year, among the actual competing production technologies (not just report an aggregate emissions-reduction percentage), and then (a) tests individually the specific intervention combinations the reviewed literature names as levers but does not itself model this way, and (b) combines those interventions into an original integrated scenario and reports how the combined effect differs from a naive sum of individual effects — a genuine interaction/synergy/null-interaction finding per sector, not assumed to be additive. Three concrete, reportable examples of this contribution appearing in this research: steel's combined scenario shows a materially smaller effect than its three levers' own percentages would suggest (heavy negative interaction, because carbon price and CCUS compete for the same decarbonisation headroom); cement's combined scenario shows the opposite, a genuine positive synergy; and re-investigating an existing single-variable robustness claim for steel's model found it did not survive scrutiny for 3 of 5 variables re-tested, a correction this research reports explicitly rather than silently inheriting.";
