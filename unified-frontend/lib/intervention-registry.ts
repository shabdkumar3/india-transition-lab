// Single source of truth for all 25 candidate interventions (5 sectors x 5 each).
// Previously duplicated with drifting detail across interventions/page.tsx,
// findings/page.tsx and sector/[id]/page.tsx -- consolidated 2026-12-14 per
// the explicit single-source-of-truth requirement. Every page that shows
// intervention data must import from here, not hold its own copy.

export type InterventionStatus = "live" | "paper" | "blocked" | "screened";
export type InterventionType = "policy" | "technology" | "mixed";

export interface Intervention {
  sector: "Steel" | "Cement" | "Aluminium" | "Fertiliser" | "Textile";
  id: string;              // INT-01..INT-05 within each sector
  name: string;
  type: InterventionType;
  status: InterventionStatus;
  mechanism: string;       // what parameter/structure changes
  evidence: string;        // sourced justification
  sources: string[];       // REF-ids into lib/briefing-data.ts SOURCES
  result: string;          // prose description of the 2070 (and near-term, where relevant) outcome
  effect2070: number | null; // the single signed % change vs RUN-0 at 2070, for charting. null = not run / not comparable (e.g. infeasible)
  effectNote?: string;     // caveat on effect2070 (e.g. "range across two variants", "near-term only")
  labHook?: string;        // sector id if runnable live via the Lab UI, else undefined
}

export const STATUS_LABEL: Record<InterventionStatus, string> = {
  live: "Implemented", paper: "Documented analysis", blocked: "Blocked (no cost source)", screened: "Excluded (no price/cost data)",
};
export const STATUS_COLOR: Record<InterventionStatus, string> = {
  live: "#16a34a", paper: "#b45309", blocked: "#7a7e74", screened: "#a8ada5",
};
export const TYPE_COLOR: Record<InterventionType, string> = {
  policy: "#16a34a", technology: "#2563eb", mixed: "#ea580c",
};

export const INTERVENTIONS: Intervention[] = [
  // ───────────────────────── Steel (5) ─────────────────────────
  { sector: "Steel", id: "INT-01", name: "CCTS-informed carbon price", type: "policy", status: "live",
    mechanism: "Linear carbon-price trajectory applied as a per-tonne CO₂ cost in the MILP objective, rising from $2/tCO₂ (2024) to $130/tCO₂ (2070). Shifts route economics against emission-intensive routes.",
    evidence: "CCTS Phase 1 compliance target for iron & steel sector notified by BEE in 2026. Credit price range: INR 400-900/tCO₂ (LSE Grantham 2025, Climate Decode).",
    sources: ["REF-024", "REF-025"],
    result: "2070 CO₂: -38.8% vs RUN-0. NG-DRI share rises to 39% by 2050 (flagged as model artefact: no NG supply cap). H₂-DRI emerges post-2050.",
    effect2070: -38.8, labHook: "steel" },
  { sector: "Steel", id: "INT-02", name: "Delayed green-H₂ cost decline", type: "technology", status: "live",
    mechanism: "H₂ price held higher for longer: $3.5/kg through 2035, declining to $1.2/kg only by 2050 (vs base $1.65/kg in 2030 under CPS).",
    evidence: "IOC auction price 2025: $4.67/kg. IEA Global Hydrogen Review 2024 flags production costs still 2-3× target.",
    sources: ["REF-013", "REF-026"],
    result: "Zero effect on route mix. The hydrogen SUPPLY CAP is binding under this model config, so a price change alone doesn't shift the solver — a genuine null result, not an artefact.",
    effect2070: 0.0, effectNote: "Genuine null result — H₂ supply cap binds, not a weak lever.", labHook: "steel" },
  { sector: "Steel", id: "INT-03", name: "Comprehensive CCUS deployment", type: "technology", status: "live",
    mechanism: "CCUS enabled across BF-BOF, NG-DRI-EAF, Coal-DRI-EAF, Coal-DRI-IF simultaneously from 2030. Capture rates: 56% (BF-BOF), 85% (DRI routes).",
    evidence: "IEA 2020 Iron & Steel Roadmap: CCUS as largest single lever. NITI National CCUS Mission. IEA CCUS in Clean Energy Transitions 2020 (REF-017).",
    sources: ["REF-005", "REF-017"],
    result: "2070 CO₂: -74.3% vs RUN-0. Cumulative capture: 690 Mt CO₂ by 2050. Upper-bound result: assumes simultaneous deployment, not staged ramp.",
    effect2070: -74.3, effectNote: "Upper bound — assumes simultaneous 4-route deployment, not a staged rollout.", labHook: "steel" },
  { sector: "Steel", id: "INT-04", name: "Coal-DRI SEC improvement", type: "technology", status: "paper",
    mechanism: "Specific energy consumption reduced: -6% by 2030, -18% by 2050, -28% by 2070.",
    evidence: "CEEW 2026 SME Clusters: energy efficiency as near-term lever in Coal-DRI MSME segment.",
    sources: ["REF-007"],
    result: "2070 CO₂: +10.3% vs RUN-0 (adverse!). Lower Coal-DRI cost -> more coal-based production -> higher absolute emissions. Efficiency without a carbon signal backfires.",
    effect2070: 10.3, effectNote: "Adverse result — reported as-is, not suppressed.", labHook: undefined },
  { sector: "Steel", id: "INT-05", name: "Scrap collection acceleration", type: "mixed", status: "live",
    mechanism: "Collection rate raised from 0.72 baseline to 0.90 by 2040. Scrap-EAF supply cap expanded accordingly.",
    evidence: "MoS-CEEW 2024: India scrap collection 50-55%, EU/US 80-85%. NITI Steel Scrap Recycling Policy 2019 as enabling framework.",
    sources: ["REF-006"],
    result: "2070 CO₂: -10.7% vs RUN-0. Scrap-EAF share rises 35.2% -> 40.2% by 2070. Confirmed cost-saving intervention.",
    effect2070: -10.7, labHook: "steel" },

  // ───────────────────────── Cement (5) ─────────────────────────
  { sector: "Cement", id: "INT-01", name: "Alt-fuel thermal-substitution ramp", type: "technology", status: "paper",
    mechanism: "TSR (thermal substitution rate) raised from fixed 30% to time-varying 40%/2030 -> 100%/2070, following NITI Table 3.1.",
    evidence: "NITI Aayog 2026 Cement Roadmap, Table 3.1 (alt-fuel ramp). MSW/RDF supply cap flagged as constraint.",
    sources: ["REF-009"],
    result: "2070 CO₂: -1.2% vs RUN-0. AltFuel-Blended displaces Coal-Blended in blended-cement sub-segment.",
    effect2070: -1.2, labHook: "cement" },
  { sector: "Cement", id: "INT-02", name: "Within-route energy-efficiency (SEC)", type: "technology", status: "live",
    mechanism: "Input assumption: thermal SEC reduced uniformly across routes by -3% at 2030, -8% at 2050, -14% at 2070 (the NITI-levers variant). This is the energy-efficiency INPUT trajectory, not the resulting emissions change — see 'result' below for the 2070 CO₂ output.",
    evidence: "NITI 2026 Cement Roadmap: 7 named energy-efficiency measures classified as 'cost-saving, industry can implement independently'.",
    sources: ["REF-009"],
    result: "Manuscript's two tested variants: -3.22% (NITI-levers, 594.84 Mt) to -3.70% (IEA 2DS-pace, 591.93 Mt) vs RUN-0 (614.68 Mt). Live-verified 2026-12-14 against the deployed backend using this exact trajectory: 586.52 Mt, -4.58% — same lever, a slightly more aggressive single-run calibration than either manuscript variant, newly wired into the Lab UI. Strongest of the 5 cement cases tested.",
    effect2070: -4.58, effectNote: "Live-verified result for this exact trajectory; manuscript's own two variants give -3.22% to -3.70% for a slightly different calibration.", labHook: "cement" },
  { sector: "Cement", id: "INT-03", name: "CCUS pilot-scale cap", type: "policy", status: "live",
    mechanism: "CCUS-Blended production capped at NITI National CCUS Mission's stated 0.67 Mt/yr pilot scale through 2035.",
    evidence: "NITI National CCUS Mission (cement pilot: 0.67 Mt/yr, 5-10yr prerequisite infrastructure per §5.3.1).",
    sources: ["REF-009"],
    result: "2070 CO₂: 618.07 Mt, +0.55% vs RUN-0 (614.68 Mt). Pilot-stage cap delays CCUS ramp; by 2070 the model's ordinary ramp rule has mostly caught up regardless.",
    effect2070: 0.55, labHook: "cement" },
  { sector: "Cement", id: "INT-04", name: "CCTS-consistent carbon price (borrowed)", type: "policy", status: "live",
    mechanism: "Carbon price applied as a $/tCO₂ adder. Trajectory borrowed from steel's CCTS evidence (no cement-specific credit price sourced).",
    evidence: "NITI 2026 Cement Roadmap reports CCTS percentage target (3.62%) but no credit price. Steel's INR 400-900/tCO₂ range used by analogy — flagged explicitly.",
    sources: ["REF-009", "REF-024"],
    result: "Weak effect (<1% CO₂ shift). Signal too small to flip route economics at tested magnitudes.",
    effect2070: 0.1, effectNote: "Weak/near-null — borrowed price signal, not cement-specific.", labHook: "cement" },
  { sector: "Cement", id: "INT-05", name: "NITI 2026 roadmap demand (infeasibility)", type: "policy", status: "paper",
    mechanism: "Demand trajectory switched from model's 1,900 Mt (2070) to NITI Cement Roadmap's 2,100 Mt. Capacity ramps held fixed.",
    evidence: "NITI 2026 Cement Roadmap CMA-sourced production (2,100 Mt by 2070). Flagged as 'not directly comparable' to NITI's own macro scenarios.",
    sources: ["REF-009"],
    result: "INFEASIBLE by 46.9 Mt at 2070. Capacity ramps calibrated for lower demand cannot absorb the higher trajectory. Real finding, not a bug.",
    effect2070: null, effectNote: "Infeasible — no 2070 figure exists for this case.", labHook: undefined },

  // ───────────────────────── Aluminium (5) ─────────────────────────
  { sector: "Aluminium", id: "INT-01", name: "Within-route PFC reduction", type: "technology", status: "live",
    mechanism: "PFC/anode-effect emissions reduced via automated pot control: year-interpolated multiplier on PFC_tCO2e_per_t_al.",
    evidence: "IAI 2021 1.5°C Scenario: bundled direct-process intensity reduction. NITI 2026 Al Roadmap: automated pot-feeding control named as distinct lever.",
    sources: ["REF-011", "REF-012"],
    result: "2070 CO₂: -3.9% to -5.6% vs RUN-0, depending on variant. Isolates a within-route lever cleanly.",
    effect2070: -5.6, effectNote: "Range -3.9% to -5.6% across two variants; -5.6% (stronger variant) charted.", labHook: "aluminium" },
  { sector: "Aluminium", id: "INT-02", name: "Captive nuclear power", type: "technology", status: "blocked",
    mechanism: "N/A — would require a new primary-aluminium route with captive nuclear generation. No implementation.",
    evidence: "NITI 2026 Al Roadmap: captive nuclear = 2nd-ranked medium-term pillar, backed by 2025 SHANTI Act + Bharat SMR. BUT no capital-cost figure anywhere in 96-page source.",
    sources: ["REF-012"],
    result: "Not run. Candidate documented as evidenced but blocked on missing cost source. Needs DAE/NPCIL cost disclosure.",
    effect2070: null, effectNote: "Not run — no capital-cost figure exists to parameterise the route.", labHook: undefined },
  { sector: "Aluminium", id: "INT-03", name: "CCUS on captive coal power", type: "technology", status: "live",
    mechanism: "Capture fraction + entry year applied to CoalPP-Primary route's electricity-CO₂ term. Default: 85% capture from 2040.",
    evidence: "NITI 2026 Al Roadmap: CCUS on captive coal as long-term pillar. CEEW 2024 Al: India-specific CCUS cost data (CCS vs CCU).",
    sources: ["REF-010", "REF-012"],
    result: "2070 CO₂: -0.67% vs RUN-0 (small). Verified via route-level check: CoalPP-Primary already phases out by 2070, so capture has limited window.",
    effect2070: -0.67, labHook: "aluminium" },
  { sector: "Aluminium", id: "INT-04", name: "Scrap/secondary supply-cap realignment", type: "policy", status: "live",
    mechanism: "Secondary-Al supply cap raised from 9.5 Mt (RUN-0) to 18.5 Mt by 2070, matching NITI's national secondary-share trajectory (50% by 2070).",
    evidence: "NITI 2026 Al Roadmap: 18% secondary share today -> 50% target. CEEW 2024 MAC curve ranks scrap as most cost-negative lever.",
    sources: ["REF-010", "REF-012"],
    result: "2070 CO₂: -31.9% vs RUN-0. Strongest lever tested across all 5 cases. Dominates by order of magnitude.",
    effect2070: -31.9, labHook: "aluminium" },
  { sector: "Aluminium", id: "INT-05", name: "CCTS-faithful carbon signal", type: "policy", status: "screened",
    mechanism: "N/A — would apply a $/tCO₂ carbon price calibrated to CCTS. No implementation.",
    evidence: "Secondary aluminium (3 obligated entities) was brought under CCTS compliance by the 13 Jan 2026 notification (PIB PRID=2217239), alongside textiles, petroleum refineries and petrochemicals. Primary aluminium is not in this notification. But neither that notification nor NITI's aluminium roadmap (where 'CCTS' appears only twice, in the abbreviations list and one passing sentence) publishes a facility-level intensity target or credit price for the sector — only the obligated-entity count.",
    sources: ["REF-012"],
    result: "Screened out for modelling, not for policy status. Secondary aluminium is now a notified CCTS sub-sector, but no government-published intensity target or price exists yet to calibrate a faithful carbon-price signal to — unlike steel/cement, which have both. Borrowing another sector's price by analogy was rejected as a second-order substitution; the data gap is reported as a finding, not silently filled.",
    effect2070: null, effectNote: "Not run — no notified intensity target or price exists to calibrate to.", labHook: undefined },

  // ───────────────────────── Fertiliser (5) ─────────────────────────
  { sector: "Fertiliser", id: "INT-01", name: "Green-ammonia blending ratio", type: "policy", status: "paper",
    mechanism: "Incremental blend % of green NH₃ into existing grey NH₃ production. Would require a new blended-production variable within an existing route.",
    evidence: "CEEW 2024 Green NH₃ Feasibility: central analytical framework. Cost grid across 5/10/25/50/100% blends. Explicit policy structure.",
    sources: ["REF-014"],
    result: "Not implemented. Represents a model structural change (new variable within route), not a parameter override.",
    effect2070: null, effectNote: "Not run — requires a model-structure change, not a parameter override.", labHook: undefined },
  { sector: "Fertiliser", id: "INT-02", name: "NG-SMR vs Coal-Gasif feedstock recalibration", type: "technology", status: "paper",
    mechanism: "Baseline capacity share re-allocated: 34% Coal-Gasif (RUN-0) reduced toward both sources' 'essentially all gas' characterisation.",
    evidence: "IEA 2021 Ammonia Roadmap: India 90%+ NG-based. CEEW 2024: 'all ammonia produced in India currently is grey ammonia from NG reforming' (no coal mentioned).",
    sources: ["REF-013", "REF-014"],
    result: "Near-term CO₂ reduction (-14.6% at 2024; -11.3% at 2030). Zero effect by 2070 (legacy capacity retired). Shows the model's 2024 calibration diverges from both sources.",
    effect2070: 0.0, effectNote: "Near-term only: -14.6% (2024), -11.3% (2030); 0% by 2070 as legacy capacity retires.", labHook: undefined },
  { sector: "Fertiliser", id: "INT-03", name: "Green-H₂ electrolyser supply cap", type: "policy", status: "paper",
    mechanism: "Cumulative Green-H2 capacity capped at IEA's India electrolyser trajectory (25-30 GW by 2050 -> Mt NH₃/yr).",
    evidence: "IEA SDS: India accounts for 25% of global electrolysis-based ammonia capacity by 2050. CEEW: electrolyser cost as most prominent factor.",
    sources: ["REF-013", "REF-014"],
    result: "2070 CO₂: +161% to +194% vs RUN-0 (large). Baseline's unconstrained Green-H₂ ramp is optimistic. Cap exposes it.",
    effect2070: 177.5, effectNote: "Range +161% to +194% across two capacity-factor assumptions; midpoint charted.", labHook: undefined },
  { sector: "Fertiliser", id: "INT-04", name: "Urea vs non-urea subsidy asymmetry", type: "policy", status: "paper",
    mechanism: "Urea subsidy pass-through differs from NBS (non-urea). Would require restructuring which cost terms enter the objective function for urea-destined vs non-urea-destined output.",
    evidence: "CEEW 2024: Urea = cost-plus reimbursement (gov absorbs cost increase); NBS = fixed per-nutrient (passed to farmer). INR 2,51,340 crore/yr subsidy outlay.",
    sources: ["REF-014"],
    result: "Not implemented. Requires LP objective restructure, not a parameter change.",
    effect2070: null, effectNote: "Not run — requires objective-function restructure.", labHook: undefined },
  { sector: "Fertiliser", id: "INT-05", name: "No-CCTS-coverage carbon-price sensitivity", type: "policy", status: "live",
    mechanism: "Carbon price set to zero, all other model config held constant. Tests how much of the baseline's CPS trajectory is driven purely by the (uncited) internal carbon price.",
    evidence: "No India-specific CCTS figure for fertiliser in IEA or CEEW. CEEW recommends inclusion as forward-looking policy.",
    sources: ["REF-014"],
    result: "2070 CO₂ rises to ~4.4× RUN-0 (+341.5%) if the carbon price is removed — the largest magnitude in the whole project. Reveals how carbon-price-dependent the baseline trajectory is.",
    effect2070: 341.5, effectNote: "This is a removal/sensitivity case, not an additive lever — a positive % here means emissions rise when the (unsourced) baseline carbon price is taken away.", labHook: "fertiliser" },

  // ───────────────────────── Textile (5) ─────────────────────────
  { sector: "Textile", id: "INT-01", name: "Distinct industrial heat-pump route", type: "technology", status: "paper",
    mechanism: "Would add a new production route with lower electricity intensity (~2,500-3,100 kWh/t vs 6,500 for resistance) reflecting heat-pump COP of 2.1-7.3.",
    evidence: "GEI/Aii 2025 Textile Roadmap: heat pumps = first-wave electrification tech for India. 5-year earlier cost-parity than resistance boilers.",
    sources: ["REF-015"],
    result: "Not implemented. Electricity intensity would be DERIVED from COP, not read directly from vendor data. Flagged as highest-value next step.",
    effect2070: null, effectNote: "Not run — electricity intensity would need to be derived from COP, not sourced directly.", labHook: undefined },
  { sector: "Textile", id: "INT-02", name: "RE-procurement ramp", type: "policy", status: "live",
    mechanism: "RE-Electrified route's blend % reduced from flat 80% to time-phased (30%/2024 -> 50%/2030 -> 100%/2040), matching GEI corporate-PPA ramp.",
    evidence: "GEI/Aii 2025: India ranks 13th on EY corporate-PPA index (best of the 5 countries studied). 34 GW corporate-contracted RE already.",
    sources: ["REF-015"],
    result: "2070 CO₂: -52.11% (textile's STRONGEST lever), live-verified 2026-12-14 against the deployed backend (3.5748 Mt vs RUN-0's 7.4651 Mt) and newly wired into the Lab UI. Both the Baseline-pathway and Ambitious-pathway variants converge to an identical 2070 result because both reach 100% renewable procurement by 2040. They diverge sharply in the near term only: the Baseline-pathway variant raises 2030 emissions +42.1% (its realistic, phased ramp is weaker than the model's existing flat assumption at that date), while the Ambitious-pathway variant cuts 2030 emissions -33.3% (it reaches full procurement a decade earlier).",
    effect2070: -52.11, effectNote: "Identical across both variants at 2070; they diverge only at 2030 (+42.1% vs -33.3%).", labHook: "textile" },
  { sector: "Textile", id: "INT-03", name: "CBAM-linked carbon-price proxy", type: "policy", status: "live",
    mechanism: "Carbon price applied at $10-30/tCO₂ (2030-2040), explicitly framed as CBAM export cost, not domestic carbon price.",
    evidence: "GEI/Aii carbon-price assumption applied uniformly across 5 countries. CBAM 'likely to include textiles post-2030' (source's own words). Note: this models the EU's export-facing CBAM, a different mechanism from India's domestic CCTS — textiles (173 obligated entities, the largest sub-sector by count) were separately brought under CCTS compliance by the 13 Jan 2026 notification (PIB PRID=2217239). No government-published facility-level intensity target or credit price for textile is available yet to build a CCTS-specific case, unlike CBAM's published export-cost figure.",
    sources: ["REF-015"],
    result: "Near-null (<1% CO₂ shift). Price too weak at tested levels. Weakest-evidenced case in the paper.",
    effect2070: 0.0, effectNote: "Near-null — weakest-evidenced case.", labHook: "textile" },
  { sector: "Textile", id: "INT-04", name: "Within-route thermal SEC improvement", type: "technology", status: "paper",
    mechanism: "SEC reduced across Coal-Conventional + Gas-Transition routes. -5%/2030 variant + -8%/2030 variant.",
    evidence: "Standard heat-system efficiency measures. NITI textile scenario assumes similar magnitude as corroboration.",
    sources: ["REF-015", "REF-016"],
    result: "2030: -1.3% to -1.8% CO₂. 2050 & 2070: 0% (both fossil routes have phased out by then). Cross-sector pattern: terminal-year null doesn't mean lever is weak.",
    effect2070: 0.0, effectNote: "Near-term only: -1.3% to -1.8% at 2030; 0% by 2050/2070 (fossil routes already phased out).", labHook: undefined },
  { sector: "Textile", id: "INT-05", name: "Biomass supply-cap phase-out correction (NZS)", type: "policy", status: "paper",
    mechanism: "Current NZS biomass cap rises 800 -> 1,000 GJ/yr. Corrected to hold through 2030 then phase to near-zero by 2070, matching GEI's own phase-out recommendation.",
    evidence: "GEI/Aii: biomass is near-term bridge, NOT long-term solution. Explicit instruction to phase out post-2030 as electrification matures.",
    sources: ["REF-015"],
    result: "2070 CO₂: +1% (almost unchanged). Biomass displaced by Green-H2 steam. 2070 route mix reshuffles dramatically. 2030 CO₂: +13.7%.",
    effect2070: 1.0, effectNote: "2030 effect is larger (+13.7%); 2070 route mix reshuffles to Green-H2 steam with little net CO₂ change.", labHook: undefined },
];

export const SECTOR_LEVER_COUNT = 5;
export const TOTAL_INTERVENTIONS = INTERVENTIONS.length; // 25

export function interventionsFor(sector: Intervention["sector"]): Intervention[] {
  return INTERVENTIONS.filter(i => i.sector === sector);
}

export function statusCounts(): Record<InterventionStatus, number> {
  const counts: Record<InterventionStatus, number> = { live: 0, paper: 0, blocked: 0, screened: 0 };
  for (const i of INTERVENTIONS) counts[i.status]++;
  return counts;
}
