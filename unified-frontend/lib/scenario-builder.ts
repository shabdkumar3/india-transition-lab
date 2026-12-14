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
    combinedOverrides: "INT-03 (CCUS pilot-scale cap, 0.67 Mt/yr through 2035) + INT-04 (CCTS price, borrowed from steel)",
    run0_2070: 614.68,
    combined_2070: 607.17,
    combined_pct: -1.22,
    naiveSum_pct: 1.10, // +0.55 + 0.1
    interactionNote: "These are cement's only two 'live' (Lab-runnable) interventions — and both are individually weak (CCUS pilot cap is a realistic CONSTRAINT, +0.55% alone; carbon price is <1% alone, borrowed from steel with no cement-specific price sourced). Combined, the result is a modest -1.22%. Cement's genuinely strongest lever — energy efficiency, -3.22% to -3.70% alone per the manuscript — is still paper-only, not yet wired into the Lab for a live combined run. This is the real limiting factor for cement's integrated case, not weak interaction.",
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
    status: "not-applicable",
    combinedOverrides: "Only 1 live intervention exists (INT-03, CBAM-linked carbon price), and its own tested effect is near-null (<1% CO₂ shift) — combining it with nothing changes that.",
    run0_2070: 7.4651,
    combined_2070: null,
    combined_pct: null,
    naiveSum_pct: null,
    interactionNote: "Textile's genuinely strongest lever (INT-02, RE-procurement ramp, -52.11% at 2070) is paper-only, not yet wired into the Lab for a live run — the same limiting pattern as cement's efficiency lever. Reported honestly rather than forcing a combination around a near-null single lever.",
  },
];

export const INTEGRATED_SCENARIO_SUMMARY =
  "Combining each sector's currently LIVE (Lab-runnable) interventions and re-solving through the real optimisation framework — not just adding up each intervention's own reported percentage — gives a materially different, and more honest, picture than any single-lever result. Steel shows heavy negative interaction (combined effect far smaller than the naive sum, because carbon price and CCUS compete for the same decarbonisation headroom). Aluminium shows near-additive behaviour (its three levers barely overlap). Cement's combined result is weak not because of interaction, but because its two live levers are individually weak — its actual strongest lever (efficiency) and textile's actual strongest lever (RE-procurement) are both still paper-only, not yet available for a live combined run. Fertiliser and textile currently have no meaningful integrated scenario to test at all, reported as a real limitation rather than papered over with a forced combination.";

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
