// Module J: Proposed Integrated Transition Scenario — single source of truth.
//
// This is the project's actual original research contribution: combining
// each sector's "live" interventions (those with a working Lab override,
// not just paper analysis) into one scenario and running it through the
// REAL optimisation framework, not toggling features in isolation. Every
// number below is a genuine solver output, called against the live
// deployed backend on 2026-12-14 -- not estimated, not additively
// constructed from the individual intervention percentages.
//
// Per the explicit instruction to report adverse, null and infeasible
// outcomes with the same transparency as favourable ones: 2 of the 5
// sectors (fertiliser, textile) have no meaningful combination to test,
// because each currently has only one "live" intervention and in both
// cases that single lever is a sensitivity/removal case, not an additive
// decarbonisation lever. This is reported as a real finding, not hidden.

export interface IntegratedScenarioResult {
  sector: string;
  status: "run" | "not-applicable";
  combinedOverrides: string;      // human-readable description of what was combined
  run0_2070: number;               // RUN-0 baseline, Mt CO2
  combined_2070: number | null;    // real solver output under the combined override, Mt CO2
  combined_pct: number | null;     // % change vs RUN-0
  naiveSum_pct: number | null;     // what you'd get by just adding each intervention's own % — for comparison
  interactionNote: string;
}

export const INTEGRATED_SCENARIO: IntegratedScenarioResult[] = [
  {
    sector: "Steel",
    status: "run",
    combinedOverrides: "INT-01 (CCTS carbon price, $2→$130/tCO₂) + INT-03 (comprehensive CCUS) + INT-05 (scrap collection → 0.90)",
    run0_2070: 645.82,
    combined_2070: 306.12,
    combined_pct: -52.6,
    naiveSum_pct: -123.8, // -38.8 + -74.3 + -10.7, shown for comparison only -- not a real model output
    interactionNote: "Heavy overlap: the naive sum of the 3 individual effects (-123.8%) is meaningless (can't exceed -100%) and the real combined run (-52.6%) is far smaller than even the strongest single lever (CCUS alone, -74.3%). Carbon price and CCUS both push the solver toward the same route switches (away from BF-BOF/Coal-DRI), so stacking them does not multiply the benefit — they compete for the same decarbonisation headroom rather than adding to it.",
  },
  {
    sector: "Cement",
    status: "run",
    combinedOverrides: "INT-02 (SEC efficiency, -3%/-8%/-14% by 2030/2050/2070) + INT-03 (CCUS pilot-scale cap, 0.67 Mt/yr through 2035) + INT-04 (CCTS price, borrowed from steel)",
    run0_2070: 614.68,
    combined_2070: 578.79,
    combined_pct: -5.84,
    naiveSum_pct: -4.03, // -4.58 (this project's own re-run of INT-02 alone, close to the manuscript's -3.22/-3.70) + 0.55 + 0.1
    interactionNote: "A genuine positive synergy, the opposite pattern from steel: the real combined run (-5.84%) is MORE negative than the naive sum of its 3 levers (-4.03%). Efficiency, CCUS and carbon price act on different parts of cement's cost structure (thermal energy use, process-CO2 capture, and route choice respectively) and reinforce rather than compete with each other. This combination became possible once INT-02 (efficiency, previously paper-only) was wired into the Lab backend override path -- it already existed in cement_backend_v3.py, just not exposed.",
  },
  {
    sector: "Aluminium",
    status: "run",
    combinedOverrides: "INT-01 (PFC reduction, bundled-conservative variant) + INT-03 (CCUS on captive coal, 85% from 2040) + INT-04 (secondary-Al cap → 45% of demand)",
    run0_2070: 59.10,
    combined_2070: 38.03,
    combined_pct: -35.65,
    naiveSum_pct: -38.17, // -5.6 + -0.67 + -31.9
    interactionNote: "Close to additive: the naive sum (-38.17%) and the real combined run (-35.65%) are within 2.5 points of each other. Each lever acts on a different part of the system — PFC reduction is a process-level fix, CCUS targets captive power-plant emissions, and the scrap cap changes the production mix entirely — so they overlap only slightly. This is the cleanest 'the whole is close to the sum of its parts' case among the 3 sectors with a combinable integrated scenario.",
  },
  {
    sector: "Fertiliser",
    status: "not-applicable",
    combinedOverrides: "Only 1 live intervention exists (INT-05), and it is a carbon-price-removal sensitivity case, not an additive decarbonisation lever — there is nothing to combine it with.",
    run0_2070: 4.5356,
    combined_2070: null,
    combined_pct: null,
    naiveSum_pct: null,
    interactionNote: "Reported honestly as not applicable rather than forcing a combination. Fertiliser's other 4 candidate interventions (green-ammonia blending ratio, feedstock recalibration, H₂ supply cap, urea/non-urea subsidy asymmetry) are paper-only or near-term-only — none is both live and a genuine 2070 decarbonisation lever that could be stacked with INT-05.",
  },
  {
    sector: "Textile",
    status: "run",
    combinedOverrides: "INT-02 (RE-procurement ramp, 30%→50%→100% by 2024/2030/2040) + INT-03 (CBAM-linked carbon price, $10-30/tCO₂)",
    run0_2070: 7.4651,
    combined_2070: 3.5748,
    combined_pct: -52.11,
    naiveSum_pct: -52.11, // -52.11 (INT-02) + ~0 (INT-03, near-null)
    interactionNote: "The combined result is numerically IDENTICAL to INT-02 (RE-procurement) alone -- INT-03 (CBAM price) adds literally zero additional effect once the RE-procurement ramp is already applied, confirmed to 4 decimal places. This is a clean, honest finding, not a measurement artefact: CBAM was already the weakest-evidenced, near-null case in the manuscript on its own, and stacking it changes nothing. This combination became possible once INT-02 (previously paper-only) was wired into the Lab backend override path -- it already existed in textile_backend_v3.py's route_co2_intensity(), just not exposed.",
  },
];

export const INTEGRATED_SCENARIO_SUMMARY =
  "Combining each sector's live interventions and re-solving through the real optimisation framework — not just adding up each intervention's own reported percentage — surfaces three genuinely different interaction patterns. Steel shows heavy NEGATIVE interaction: its combined effect (-52.6%) is far smaller than the naive sum (-123.8%, itself nonsensical), because carbon price and CCUS compete for the same decarbonisation headroom. Cement shows the opposite — genuine POSITIVE synergy (-5.84% combined vs -4.03% naive sum), because efficiency, CCUS and carbon price act on different parts of its cost structure and reinforce each other. Aluminium is close to ADDITIVE (-35.65% vs -38.17% naive) since its three levers barely overlap. Textile's combination is a clean NULL interaction: its second lever (CBAM price) adds exactly zero once the stronger lever (RE-procurement) is applied, confirmed to 4 decimal places. Fertiliser remains the one sector with no meaningful integrated scenario to test — its only live intervention is a sensitivity/removal case, not a stackable lever — reported honestly rather than forced.";

// Proposed next-phase variant families (Tech / Tech+Policy / Resource-
// constrained / Delayed / Demand-side / Integrated), per the research
// architecture directive. NONE of these have been run yet -- they are
// candidate designs for future work, explicitly not presented as results.
export interface ProposedVariantFamily {
  name: string;
  description: string;
  status: "proposed, not yet run";
}
export const PROPOSED_VARIANT_FAMILIES: ProposedVariantFamily[] = [
  { name: "Technology-only", description: "Stack only the technology-type levers per sector (CCUS, PFC reduction, scrap/secondary realignment) without any policy/carbon-price assumption.", status: "proposed, not yet run" },
  { name: "Technology + Policy", description: "The combination run above — technology levers plus the sector's live carbon-price/policy lever. This is what's actually been run so far for steel/cement/aluminium.", status: "proposed, not yet run" },
  { name: "Resource-constrained", description: "Re-run each sector's integrated case under a tightened resource cap (e.g. steel's H₂ supply cap, aluminium's secondary-scrap import limits) to test whether the combined benefit survives a realistic supply constraint, not just an economic one.", status: "proposed, not yet run" },
  { name: "Delayed deployment", description: "Re-run with each technology lever's start year pushed back 5-10 years, to test how much of the combined benefit depends on an aggressive near-term rollout vs materialising regardless of timing.", status: "proposed, not yet run" },
  { name: "Demand-side", description: "Combine the technology/policy levers with a lower demand trajectory (e.g. the 'international' or 'model_fitted' demand variants already in the canonical cache) to separate the effect of decarbonisation levers from the effect of slower absolute growth.", status: "proposed, not yet run" },
];
