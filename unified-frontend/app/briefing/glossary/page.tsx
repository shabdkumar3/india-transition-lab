"use client";

import { useState, useMemo } from "react";
import { GraduationCap, Search } from "lucide-react";
import { BriefingShell, Section, SourceChip, T, CARD } from "../briefing-shell";

interface Term {
  term: string;
  acronym_of?: string;
  category: "policy" | "modelling" | "technology" | "general";
  definition: string;
  context?: string;
  source?: string[];
}

const TERMS: Term[] = [
  // Policy
  { term: "CCTS", acronym_of: "Carbon Credit Trading Scheme", category: "policy",
    definition: "India's domestic carbon market, notified in 2023 by the Ministry of Power. Operates as an INTENSITY-based compliance mechanism: obligated entities must meet a GHG emissions-intensity target (tCO₂e per unit of output), and those who beat the target generate tradable credits. Not a flat $/tCO₂ price.",
    context: "Steel and cement are among the Phase 1 obligated sectors. Aluminium, fertiliser, textile are NOT yet covered — a direct finding in those sector papers. Credit price range INR 400-900/tCO₂ (LSE Grantham 2025).",
    source: ["REF-024", "REF-025"] },
  { term: "CCUS", acronym_of: "Carbon Capture, Utilisation & Storage", category: "policy",
    definition: "Technology family that captures CO₂ from industrial point sources (post-combustion, pre-combustion, oxy-fuel) and either stores it geologically (CCS) or uses it as feedstock for other products (CCU). Capture rates range 56% (BF-BOF) to 90%+ (SMR with amine).",
    context: "India's National CCUS Mission has cement pilot target of 0.67 Mt/yr by 2030. All 4 'DRI' steel routes + BF-BOF are CCUS-eligible in the model.",
    source: ["REF-017"] },
  { term: "PLI", acronym_of: "Production-Linked Incentive", category: "policy",
    definition: "Government scheme that pays manufacturers a cash incentive proportional to incremental production (usually 4-6% of incremental sales for 4-5 years). Introduced to boost domestic manufacturing competitiveness.",
    context: "Modelled as a route-level cost adjustment in each sector's Lab. Steel = specialty steels; Cement = partial; Aluminium = downstream; Fertiliser = urea; Textile = under PM MITRA." },
  { term: "NGHM", acronym_of: "National Green Hydrogen Mission", category: "policy",
    definition: "MNRE 2023 mission: 5 Mt/yr green H₂ production target by 2030, 125 GW renewable capacity for electrolysis, INR 19,744 crore outlay.",
    context: "Hydrogen supply cap in the model is derived from NGHM's own projected trajectory. For steel's H₂-DRI route, SUPPLY (not price) is the binding constraint.",
    source: ["REF-026"] },
  { term: "CBAM", acronym_of: "Carbon Border Adjustment Mechanism", category: "policy",
    definition: "EU's import tariff on carbon-intensive goods (initially steel, cement, aluminium, fertiliser, electricity, hydrogen). Full implementation 2026. Charges importers the EU ETS price minus any domestic carbon price paid.",
    context: "Textile INT-03 tests a CBAM-linked carbon-price proxy (GEI/Aii's figure through 2040). Result: zero effect on India textile route choice at tested magnitudes.",
    source: ["REF-015"] },

  // Modelling
  { term: "MILP", acronym_of: "Mixed-Integer Linear Programming", category: "modelling",
    definition: "A linear optimisation problem where some decision variables must be integers (e.g. NEW power plants: you build 0 or 1 of them, not 0.37). Harder to solve than pure LP but handles 'commitment' decisions.",
    context: "Steel uses full Pyomo MILP (HiGHS solver) for new-build decisions. Cement, aluminium, fertiliser, textile use scipy LP (annual decisions are continuous)." },
  { term: "LP", acronym_of: "Linear Programming", category: "modelling",
    definition: "Optimisation of a linear objective function subject to linear constraints. Decision variables are continuous.",
    context: "Cost minimisation over 47 years for each sector. Solver: HiGHS (steel), scipy.optimize.milp (others)." },
  { term: "RUN-0", category: "modelling",
    definition: "The CALIBRATED current-policy scenario baseline — not a finding, but a DENOMINATOR. Every intervention's % effect is measured as delta from RUN-0.",
    context: "RUN-0 reproduces the model under CPS assumptions. Supervisor's rule: 'yeh baseline toh kuch nahi hai' — baseline is the yardstick, not the result." },
  { term: "CPS", acronym_of: "Current Policy Scenario", category: "modelling",
    definition: "Business-as-usual pathway: existing policies continue, no new interventions. Used as the RUN-0 baseline in each sector.",
    context: "Set by NITI Vol.4's own CPS trajectory for demand and route-mix benchmarks." },
  { term: "NZS", acronym_of: "Net Zero Scenario", category: "modelling",
    definition: "Ambitious decarbonisation pathway consistent with India's 2070 net-zero commitment. All levers active.",
    context: "NITI Vol.4 publishes NZS per sector. Each Lab lets you compare CPS vs NZS live." },
  { term: "SEC", acronym_of: "Specific Energy Consumption", category: "modelling",
    definition: "Energy required per unit of output (e.g. GJ/t clinker, kWh/t aluminium). A technology efficiency metric.",
    context: "Cement INT-02 reduces SEC uniformly. Textile INT-04 reduces thermal SEC. Steel INT-04 reduces Coal-DRI SEC (with adverse result: cheaper coal route gets more production)." },
  { term: "TRL", acronym_of: "Technology Readiness Level", category: "modelling",
    definition: "9-point scale (NASA/EU convention) measuring tech maturity. TRL 9 = fully commercial; TRL 1 = basic research.",
    context: "Routes in the Framework page tagged by TRL. H₂-DRI = TRL 7, CCUS = TRL 6, Inert anode = TRL 6, Scrap-EAF = TRL 9." },

  // Technology
  { term: "BF-BOF", category: "technology",
    definition: "Blast Furnace + Basic Oxygen Furnace route. Dominant global steel-making route. Reduces iron ore in BF with coke, then refines in BOF with oxygen injection.",
    context: "55-57% of India's steel production (MoS-CEEW 2024). ~2.2 tCO₂/t steel direct emission. CCUS retrofit possible at ~56% capture rate." },
  { term: "DRI", acronym_of: "Direct Reduced Iron", category: "technology",
    definition: "Iron ore reduced in SOLID state (not molten, unlike BF) using a gas (NG, coal, or hydrogen) as the reducing agent. Product is 'sponge iron', processed further in EAF or IF.",
    context: "India's Coal-DRI is globally unique (28% of production). H₂-DRI is the deep-decarbonisation route (~0.1 tCO₂/t with green H₂)." },
  { term: "EAF", acronym_of: "Electric Arc Furnace", category: "technology",
    definition: "Furnace that melts steel scrap (or DRI + scrap) using electric arcs. Electricity-intensive; emission depends on grid cleanliness.",
    context: "Scrap-EAF = lowest-carbon primary route in the model (~0.4 tCO₂/t). Supply-constrained by India's scrap collection rate (50-55%, well below EU/US 80-85%)." },
  { term: "LC3", category: "technology",
    definition: "Limestone Calcined Clay Cement. A novel clinker chemistry developed at IIT Madras using calcined kaolinitic clay as supplementary cementitious material. Lower clinker:cement ratio → less process CO₂.",
    context: "Cement's Coal-LC3 route. TRL 7. Pilot deployments 2024+. One of the two cement-decarbonisation options NOT dependent on CCUS." },
  { term: "SMR", acronym_of: "Steam Methane Reforming", category: "technology",
    definition: "Converts natural gas + steam into hydrogen + CO₂ at high temperature. Dominant global route for H₂ production (~75% of global H₂).",
    context: "Fertiliser's NG-SMR route produces ammonia feedstock H₂. Adding CCUS = 'blue hydrogen' / 'blue NH₃' (NG-SMR-CCS route in the model)." },
  { term: "Inert anode", category: "technology",
    definition: "Replaces the consumable carbon anode in aluminium smelting with a non-reactive metal/ceramic. Eliminates anode-related CO₂ (reducing scope-1 emissions by ~1.5 tCO₂/t Al) and PFC (perfluorocarbon) by-product emissions.",
    context: "Elysis joint venture (Rio Tinto × Alcoa) expects commercial by 2030. Aluminium's Inert-Anode route (TRL 6)." },

  // General
  { term: "NITI Vol.1 / Vol.4", category: "general",
    definition: "NITI Aayog's 2026 report series 'Scenarios Towards Viksit Bharat and Net Zero': Vol.1 = economy-wide overview, Vol.4 = sectoral insights for industry (steel, cement, aluminium, fertiliser, textile).",
    context: "Primary government source anchoring every sector's baseline and demand trajectory in this project.",
    source: ["REF-001", "REF-004"] },
  { term: "Viksit Bharat 2047", category: "general",
    definition: "Indian government's ambition to transition to a developed economy by 2047 (100th year of independence). Requires sustained ~7% real GDP growth over 25 years.",
    context: "Sets the demand-side ramp (5-10× by 2070 per sector in this model). Drives the 'dual challenge' — grow fast AND decarbonise.",
    source: ["REF-001"] },
  { term: "NDC", acronym_of: "Nationally Determined Contribution", category: "general",
    definition: "A country's climate commitment under the Paris Agreement. India's updated NDC (2022): 45% reduction in GDP emissions intensity by 2030 vs 2005 level; 50% non-fossil electricity capacity by 2030.",
    context: "The 2030 intensity target is the near-term policy driver. Sector-specific intensity trajectories in this project benchmark against it." },
  { term: "Scope 1/2/3", category: "general",
    definition: "Emission accounting boundaries. Scope 1 = direct (combustion, process). Scope 2 = indirect from purchased electricity. Scope 3 = all other indirect (supply chain, product use).",
    context: "This project measures scope 1 + 2 per route (direct process + grid electricity). Scope 3 (upstream iron ore mining, downstream steel use) not modelled." },
];

const CATEGORIES = {
  policy: { label: "Policy & regulation", color: "#16a34a" },
  modelling: { label: "Modelling", color: "#2563eb" },
  technology: { label: "Technology", color: "#ea580c" },
  general: { label: "General", color: "#7a7e74" },
} as const;

export default function GlossaryPage() {
  const [query, setQuery] = useState("");
  const [cat, setCat] = useState<string | null>(null);

  const filtered = useMemo(() => TERMS.filter(t => {
    if (cat && t.category !== cat) return false;
    if (query) {
      const q = query.toLowerCase();
      return t.term.toLowerCase().includes(q) ||
             (t.acronym_of || "").toLowerCase().includes(q) ||
             t.definition.toLowerCase().includes(q);
    }
    return true;
  }).sort((a, b) => a.term.localeCompare(b.term)), [query, cat]);

  return (
    <BriefingShell
      title="Glossary"
      subtitle="Terms, acronyms, and context — written with the real sources behind each entry, not generic definitions."
    >
      <Section id="search" icon={<Search size={16} color={T.accent} />} title="Search & filter"
        subtitle={`${filtered.length} of ${TERMS.length} terms shown`}>
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginBottom: 10, alignItems: "center" }}>
          <input placeholder="Search a term, acronym, or definition…" value={query} onChange={e => setQuery(e.target.value)}
            style={{ padding: "7px 12px", fontSize: 12.5, border: `1px solid ${T.border}`, borderRadius: 6, flex: "1 1 220px" }} />
          <button onClick={() => setCat(null)}
            style={{ padding: "5px 12px", borderRadius: 6, fontSize: 11, fontWeight: 600, cursor: "pointer",
              border: `1px solid ${!cat ? T.accent + "55" : T.border}`, background: !cat ? T.accent + "12" : T.bg, color: !cat ? T.accent : T.muted }}>
            All
          </button>
          {Object.entries(CATEGORIES).map(([k, v]) => (
            <button key={k} onClick={() => setCat(k)}
              style={{ padding: "5px 12px", borderRadius: 6, fontSize: 11, fontWeight: 600, cursor: "pointer",
                border: `1px solid ${cat === k ? v.color + "55" : T.border}`,
                background: cat === k ? v.color + "12" : T.bg,
                color: cat === k ? v.color : T.muted }}>
              {v.label}
            </button>
          ))}
        </div>
      </Section>

      <div style={{ display: "flex", flexDirection: "column", gap: 10 }}>
        {filtered.map(t => (
          <div key={t.term} id={t.term.toLowerCase()} style={{ ...CARD, padding: 14, borderLeft: `3px solid ${CATEGORIES[t.category].color}`, scrollMarginTop: 108 }}>
            <div style={{ display: "flex", alignItems: "baseline", gap: 10, marginBottom: 6, flexWrap: "wrap" }}>
              <h3 style={{ fontSize: 15, fontWeight: 700, color: T.text, margin: 0 }}>{t.term}</h3>
              {t.acronym_of && <span style={{ fontSize: 12, color: T.muted, fontStyle: "italic" }}>{t.acronym_of}</span>}
              <span style={{ fontSize: 10, fontWeight: 700, padding: "2px 7px", borderRadius: 4,
                background: `${CATEGORIES[t.category].color}18`, color: CATEGORIES[t.category].color, marginLeft: "auto" }}>
                {CATEGORIES[t.category].label}
              </span>
            </div>
            <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.6, margin: "0 0 6px" }}>{t.definition}</p>
            {t.context && (
              <p style={{ fontSize: 11.5, color: T.muted, lineHeight: 1.6, margin: 0, paddingLeft: 10, borderLeft: `2px solid ${T.border}` }}>
                <b style={{ color: T.sub }}>In this project:</b> {t.context}
                {t.source && <span style={{ marginLeft: 6 }}>{t.source.map(r => <SourceChip key={r} id={r} />)}</span>}
              </p>
            )}
          </div>
        ))}
      </div>
    </BriefingShell>
  );
}
