"use client";

import { useState } from "react";
import { BookOpenCheck, Workflow, Cpu, Target, AlertCircle, CheckCircle2, X } from "lucide-react";
import { BriefingShell, Section, SourceChip, T, CARD, SECTOR_COLORS } from "../briefing-shell";
import {
  BarChart, Bar, PieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip,
  ResponsiveContainer, Legend,
} from "recharts";
import { statusCounts, TOTAL_INTERVENTIONS } from "@/lib/intervention-registry";

const _sc = statusCounts();

interface Step {
  n: number; title: string; short: string;
  what: string;         // what happens at this step
  why: string;          // methodological rationale
  output: string;       // concrete artefact
  example: string;      // real example from this project
}

const STEPS: Step[] = [
  {
    n: 1, title: "Sources",
    short: "2-3 primary external sources per sector, read in full.",
    what: "Pick exactly 2-3 published sources per sector: one government (NITI Aayog), one international agency (IEA / World Bank), and one academic / sector-association (CEEW, IAI, GEI). Read each in full, record scope and assumptions before any modelling.",
    why: "More than three sources turns triangulation into noise rather than signal; fewer than two leaves the comparison single-sourced and unverifiable.",
    output: "source_register.xlsx with 26 references cataloged by sector, geography, category, URL (23 externally published, 3 internal project documents).",
    example: "Steel: IEA 2020 Iron & Steel Roadmap (global anchor) + MoS-CEEW 2024 Greening Steel (India policy) + CEEW 2026 SME Clusters (techno-economic depth).",
  },
  {
    n: 2, title: "National Picture",
    short: "Build the country-level context before any sector modelling.",
    what: "Establish India's macro picture: GDP trajectory, industrial GVA share, national GHG profile, net-zero commitment, NDC targets. Do this once, up front, with data tables — no model needed.",
    why: "Without a national anchor established first, individual sector results cannot be meaningfully contextualised against the economy they sit inside.",
    output: "National context sourced to NITI Vol.1/Vol.4: ~24% industrial emissions, 27% GVA, 24% workforce.",
    example: "India's industrial sector accounted for ~24% of national GHG in 2020 (MoEFCC, 2024). GDP target: ~7% through 2047. Net zero: 2070.",
  },
  {
    n: 3, title: "Sector Baseline (RUN-0)",
    short: "Calibrated current-policy scenario per sector.",
    what: "For each sector, build a cost-minimising MILP/LP over 2024-2070, calibrated to NITI Vol.4's demand and route-mix figures. Run under 'current policy' (CPS) assumptions. This is RUN-0 — the benchmark everything else is measured against.",
    why: "RUN-0 is a denominator, not a finding — it has no independent claim to representing enacted policy. Every intervention is measured strictly as a delta from this one fixed configuration.",
    output: "5 sector MILP backends (steel = Pyomo/HiGHS, cement/alu/text/fert = scipy milp), each producing a 47-year CPS pathway.",
    example: "Steel RUN-0: 621.85 Mt CO₂ in 2030 → 1,014.69 Mt in 2050 → 645.82 Mt in 2070. CO₂ intensity: 2.44 → 1.63 → 0.79 tCO₂/t.",
  },
  {
    n: 4, title: "Gap Identification",
    short: "What the sources don't answer becomes a candidate intervention.",
    what: "Compare each sector's 2-3 source assumptions horizontally. Where they agree, no gap. Where they conflict or stay silent on a decision-critical variable, that's a gap — and a candidate research intervention.",
    why: "Restating what a published source already reports is not a contribution; the gaps between what sources assume and what the model needs are where this project's original analysis lives.",
    output: "gap_register.xlsx with 8 gaps: GAP-STL-001 (CCTS absolute vs intensity), GAP-REAL-001 (cement 2070 demand 3-way conflict), etc.",
    example: "Steel INT-01: CCTS is intensity-based, model uses absolute $/tCO₂. All 3 sources flag CCTS but none quantifies the mechanism gap. That's the gap.",
  },
  {
    n: 5, title: "Government vs Technology Split",
    short: "Classify each candidate — is it a policy lever or a tech lever?",
    what: "Each intervention is categorised: (a) government intervention (CCTS, PLI, NGHM, National CCUS Mission) or (b) technology intervention (route switching, efficiency improvement, capture retrofits). Not both.",
    why: "India's policy architecture is already two-tier (CCTS vs technology missions); that split must flow through to the modelling, or results cannot be interpreted as policy recommendations.",
    output: "25 candidate interventions tagged by lever type — see the Interventions Explorer.",
    example: "Steel INT-01 CCTS price = government. Steel INT-03 Comprehensive CCUS = technology. Scrap acceleration = mixed (policy + tech).",
  },
  {
    n: 6, title: "Model the Intervention",
    short: "One parameter changed vs RUN-0; real MILP solve, not a lookup.",
    what: "For each intervention, change exactly one parameter against RUN-0 and re-solve. Verify at route level (not just headline numbers) — the solver can satisfy demand through unexpected substitutions, so always check the composition shift.",
    why: "A model output is still a model output, not ground truth — verification against route-level detail is not optional. Many apparent 'null' results are routes already being phased out, not the lever itself being weak.",
    output: `Each sector backend has runLab() hooks returning 47-year trajectories. ${_sc.live} of ${TOTAL_INTERVENTIONS} interventions are live via Lab UI; ${_sc.paper} are documented analysis only; ${_sc.blocked} is blocked on missing cost data; ${_sc.screened} is excluded for insufficient evidence.`,
    example: "Textile INT-04 efficiency: +1.3% near term, 0% at 2070. Root cause (route check): fossil routes already at zero production by 2050. Not a weak lever — a routing artefact.",
  },
  {
    n: 7, title: "Triangulate & Report",
    short: "Results compared to the 2-3 sources' own numbers, every claim sourced.",
    what: "Cross-check model outputs against each of the 2-3 sources' own scenarios where they report comparable metrics. Flag where model agrees, disagrees, or exceeds reported ranges. Every number in the final report has a citation or 'model output under stated assumptions.'",
    why: "An unsourced number used to complete a tidy-looking result is an invented number, regardless of how plausible it looks.",
    output: "5 sector papers (Steel manuscript + 4 Decarbonisation Papers) with 119 total references, extracted verbatim into this briefing.",
    example: "Aluminium INT-04 scrap = -31.9% by 2070. CEEW 2024 MAC curve ranks scrap as cost-negative lever (-USD 25/tCO₂). Agreement: both identify scrap as #1 lever.",
  },
];

// Government vs technology intervention split — real tagging
const INTERVENTION_SPLIT = [
  { type: "Technology lever",    count: 14, color: T.accent },
  { type: "Policy / government", count: 7,  color: "#16a34a" },
  { type: "Mixed",               count: 3,  color: "#ea580c" },
];

// Interventions per sector
const INT_BY_SECTOR = [
  { sector: "Steel",      live: 4, paper: 1, blocked: 0 },
  { sector: "Cement",     live: 2, paper: 3, blocked: 0 },
  { sector: "Aluminium",  live: 3, paper: 0, blocked: 2 },
  { sector: "Fertiliser", live: 1, paper: 4, blocked: 0 },
  { sector: "Textile",    live: 1, paper: 4, blocked: 0 },
];

export default function MethodologyDeepDivePage() {
  const [openStep, setOpenStep] = useState<number | null>(1);

  return (
    <BriefingShell
      title="Methodology"
      subtitle="This research's 7-step framework, expanded — click any step for what, why, output, and a real example."
    >
      {/* MILP formulation card */}
      <Section id="formulation" icon={<Cpu size={16} color={T.accent} />} title="The modelling core"
        subtitle="All 5 sectors share a common solver structure: minimise total system cost over 2024-2070 subject to demand, capacity, resource and policy constraints.">
        <div style={{ padding: 14, background: T.bg, borderRadius: 8, border: `1px solid ${T.border}`, fontFamily: "monospace", fontSize: 11.5, color: T.text, lineHeight: 1.7, overflowX: "auto" }}>
          <div style={{ marginBottom: 6 }}>
            <b>min</b>{"  "}<span style={{ color: T.accent }}>Σ_t Σ_r</span> [ CAPEX_r(t) · NewCap_r(t) + OPEX_r(t) · Prod_r(t) + CarbonPrice(t) · CO₂_r(t) ]
          </div>
          <div style={{ color: T.muted }}>subject to:</div>
          <div>  <b>demand:</b> Σ_r Prod_r(t) ≥ Demand(t)                    — all t</div>
          <div>  <b>capacity:</b> Prod_r(t) ≤ ExistingCap_r + ΣCumNewCap_r(t)  — all r, t</div>
          <div>  <b>resource:</b> Σ_r Res_r · Prod_r(t) ≤ Supply(t)             — scrap, H₂, NG, electricity</div>
          <div>  <b>policy:</b> ramp limits · cutoffs · PLI · NGHM · CCUS       — scenario-specific</div>
          <div>  <b>bounds:</b> NewCap_r(t), Prod_r(t) ≥ 0                        — non-negativity</div>
        </div>
        <p style={{ fontSize: 11.5, color: T.muted, lineHeight: 1.6, margin: "12px 0 0" }}>
          <b>Steel</b>: full Pyomo MILP (6 routes, integer new-build decisions, HiGHS solver). <b>Cement, aluminium, fertiliser, textile</b>: scipy <code>milp</code> annual LP with route-level cost minimisation. Both solve 2024–2070 inclusive (47 years).
        </p>
      </Section>

      {/* Interactive 7-step flow */}
      <Section id="flow" icon={<Workflow size={16} color={T.accent} />} title="The 7 steps"
        subtitle="Click to expand. Each step maps directly to a block of real work in this project.">
        <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
          {STEPS.map(step => {
            const open = openStep === step.n;
            return (
              <div key={step.n} style={{ ...CARD, padding: 0, overflow: "hidden" }}>
                <button onClick={() => setOpenStep(open ? null : step.n)}
                  style={{
                    width: "100%", padding: "12px 16px", textAlign: "left",
                    background: open ? `${T.accent}08` : T.card, border: "none", cursor: "pointer",
                    display: "flex", alignItems: "center", gap: 12,
                  }}>
                  <span style={{
                    width: 26, height: 26, borderRadius: "50%", background: T.accent, color: "#fff",
                    fontSize: 12, fontWeight: 700, display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0,
                  }}>{step.n}</span>
                  <div style={{ flex: 1 }}>
                    <div style={{ fontSize: 13, fontWeight: 700, color: T.text }}>{step.title}</div>
                    <div style={{ fontSize: 11.5, color: T.muted, marginTop: 1 }}>{step.short}</div>
                  </div>
                  <span style={{ fontSize: 16, color: T.dim, transform: open ? "rotate(90deg)" : "rotate(0)", transition: "transform 150ms" }}>›</span>
                </button>
                {open && (
                  <div style={{ padding: "0 16px 16px 54px", borderTop: `1px solid ${T.border}`, paddingTop: 12 }}>
                    <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.7, margin: "0 0 10px" }}><b>What happens:</b> {step.what}</p>
                    <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.7, margin: "0 0 10px" }}><b>Why:</b> <i>{step.why}</i></p>
                    <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.7, margin: "0 0 10px" }}><b>Output artefact:</b> {step.output}</p>
                    <div style={{ padding: "8px 12px", background: T.bg, borderLeft: `3px solid ${T.accent}`, borderRadius: 4 }}>
                      <p style={{ fontSize: 12, color: T.sub, lineHeight: 1.6, margin: 0 }}><b>Real example:</b> {step.example}</p>
                    </div>
                  </div>
                )}
              </div>
            );
          })}
        </div>
      </Section>

      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16, marginBottom: 16 }}>
        <Section icon={<Target size={16} color={T.accent} />} title="Interventions by lever type">
          <ResponsiveContainer width="100%" height={220}>
            <PieChart>
              <Pie data={INTERVENTION_SPLIT} dataKey="count" nameKey="type" cx="50%" cy="50%" outerRadius={80}
                label={(e: unknown) => `${(e as { count?: number }).count ?? ""}`}>
                {INTERVENTION_SPLIT.map((d, i) => <Cell key={i} fill={d.color} />)}
              </Pie>
              <Tooltip contentStyle={{ background: "#fff", border: `1px solid ${T.border}`, borderRadius: 6, fontSize: 12 }} />
              <Legend wrapperStyle={{ fontSize: 10.5, color: T.muted }} />
            </PieChart>
          </ResponsiveContainer>
          <p style={{ fontSize: 11, color: T.dim, marginTop: 6 }}>
            Supervisor&apos;s split: technology leverage dominates the scope; policy levers (CCTS, PLI, NGHM) are a smaller but critical slice.
          </p>
        </Section>

        <Section icon={<CheckCircle2 size={16} color={T.accent} />} title="Intervention status by sector">
          <ResponsiveContainer width="100%" height={220}>
            <BarChart data={INT_BY_SECTOR}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.06)" />
              <XAxis dataKey="sector" tick={{ fontSize: 11, fill: T.dim }} />
              <YAxis tick={{ fontSize: 11, fill: T.dim }} />
              <Tooltip contentStyle={{ background: "#fff", border: `1px solid ${T.border}`, borderRadius: 6, fontSize: 12 }} />
              <Legend wrapperStyle={{ fontSize: 10.5, color: T.muted }} />
              <Bar dataKey="live"    stackId="a" fill="#16a34a" name="Live in Lab" />
              <Bar dataKey="paper"   stackId="a" fill="#b45309" name="Paper only" />
              <Bar dataKey="blocked" stackId="a" fill="#7a7e74" name="Blocked / screened" />
            </BarChart>
          </ResponsiveContainer>
        </Section>
      </div>

      {/* What we don't invent */}
      <Section id="never-invented" icon={<X size={16} color="#dc2626" />} title="What we never invent">
        <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.7, margin: "0 0 12px" }}>
          The governing rule: a parameter is never filled with a number just because it looks plausible. Where a
          source doesn&apos;t give a figure, the project explicitly reports the gap rather than estimating around it.
        </p>
        <div style={{ display: "flex", flexDirection: "column", gap: 10 }}>
          {[
            {
              label: "Aluminium INT-02: Captive nuclear power",
              detail: "NITI's aluminium roadmap names this as the medium-term (2030-2040) decarbonisation pillar, ranked ahead of CCUS. But no capital-cost figure is given anywhere in the 96-page source. Rather than assume a per-kWh number: candidate documented as evidenced and prioritised, not run.",
              status: "BLOCKED",
            },
            {
              label: "Aluminium INT-05: CCTS-faithful carbon signal",
              detail: "Secondary aluminium (3 obligated entities) was brought under CCTS by the 13 Jan 2026 notification (PIB PRID=2217239) — so the sub-sector is no longer outside the scheme. But no government-published intensity target or credit price exists yet for it, unlike steel/cement. Rather than borrow another sector's CCTS price by analogy: candidate screened out for modelling, pending that number.",
              status: "SCREENED (DATA GAP)",
            },
            {
              label: "Textile INT-01: Distinct industrial heat-pump route",
              detail: "GEI/Aii roadmap identifies heat pumps as the first-wave electrification technology but reports only a coefficient-of-performance range, not an India-specific electricity-intensity figure. Deriving a route coefficient from the COP would be an assumption, not sourced data: candidate kept as paper-only.",
              status: "PAPER ONLY",
            },
            {
              label: "Cement INT-04: CCTS price for cement specifically",
              detail: "NITI's cement roadmap reports CCTS's percentage intensity target (3.62%) but no India-specific credit price for cement. The paper explicitly states the model borrows steel's CCTS evidence by analogy — and flags this borrowing in both the intervention description and the final results.",
              status: "FLAGGED BORROWING",
            },
          ].map((item, i) => (
            <div key={i} style={{ padding: 12, border: `1px solid ${T.border}`, borderLeft: "3px solid #dc2626", borderRadius: 6, background: "#fef7f7" }}>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 4 }}>
                <b style={{ fontSize: 12.5, color: T.text }}>{item.label}</b>
                <span style={{ fontSize: 10, fontWeight: 700, padding: "2px 7px", background: "#dc2626", color: "#fff", borderRadius: 4 }}>{item.status}</span>
              </div>
              <p style={{ fontSize: 11.5, color: T.sub, lineHeight: 1.6, margin: 0 }}>{item.detail}</p>
            </div>
          ))}
        </div>
      </Section>
    </BriefingShell>
  );
}
