"use client";

import Link from "next/link";
import { Lightbulb, TrendingDown, TrendingUp, Target, AlertCircle, Shuffle } from "lucide-react";
import { BriefingShell, Section, Stat, SourceChip, T, CARD, SECTOR_COLORS } from "../briefing-shell";
import {
  BarChart, Bar, Cell, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, LabelList,
} from "recharts";
import { INTERVENTIONS, type Intervention, statusCounts, TOTAL_INTERVENTIONS } from "@/lib/intervention-registry";
import { RESEARCH_QUESTION, ORIGINAL_CONTRIBUTION } from "@/lib/research-overview";

// Implementation sequencing derived from the Policy Matrix above, not a
// new empirical claim -- groups the same 6 levers by how far each
// already is from being a real, live policy instrument, per the
// provenance already documented in POLICY_MATRIX's "who"/"takeaway"
// fields (e.g. CCTS already notified Jan 2026; aluminium's scrap lever
// has literally no dedicated policy yet).
const ROADMAP_PHASES = [
  {
    phase: "Already in motion (2026)",
    items: [
      "CCTS compliance obligations for steel, cement, textile & secondary aluminium are notified (13 Jan 2026) -- the policy exists; this project's finding is that a published, credible PRICE and INTENSITY TARGET for each obligated sector still needs to follow, since an uncertain price produces a null modelled response.",
      "BEE PAT-to-CCTS transition is underway for existing covered sectors; cement's own dominant lever (efficiency) is already a cost-saving, industry-implementable action needing frictions removed, not new funding.",
      "National Green Hydrogen Mission's 5 Mt-by-2030 target is already set; this project's finding is that supply infrastructure (electrolyser capacity), not price support, is the binding constraint for steel's H₂-DRI route.",
    ],
  },
  {
    phase: "Near-term action needed (towards 2030)",
    items: [
      "Aluminium has no dedicated scrap/secondary-recycling policy equivalent to steel's 2019 Scrap Recycling Policy, despite scrap realignment being aluminium's single largest and (by this project's own calculation above) cost-negative lever -- the clearest concrete policy gap this analysis surfaces.",
      "CCUS Mission pilot-scale caps (e.g. cement's 0.67 Mt/yr) materially change modelled 2070 outcomes; the timing of scale-up beyond pilot scale is a first-order, still-undecided policy choice for cement, steel and aluminium alike.",
      "Aluminium and textile still lack a published CCTS price/intensity target even though both are now within notified coverage -- closing this gap is a precondition for the carbon-price lever to function as intended for either sector.",
    ],
  },
  {
    phase: "Structural, longer-horizon dependencies (2030s-2070)",
    items: [
      "Steel and fertiliser's green-hydrogen pathways both depend on the same national electrolyser build-out; this project's cross-sector resource-competition finding (see above) is that neither sector's own modelling currently prices in the other's demand on that shared capacity.",
      "Cement's process (calcination) emissions cannot be fully resolved by any fuel or electricity switch -- its 2070 gap to NITI's own roadmap net-zero target depends on CCUS activation and alternative-binder uptake reaching far beyond what current pilot-scale caps allow.",
      "PLI schemes exist across all 5 sectors but, per the Policy Matrix above, their alignment with the specific decarbonisation routes this project models is uneven -- revisiting PLI eligibility criteria against route-level outcomes is a longer-horizon institutional task, not a 2026-2030 one.",
    ],
  },
];

// Derived, not hardcoded: per sector, the intervention with the largest
// |effect2070| among those that actually produced a comparable number
// (excludes null/infeasible cases). This used to be a separately
// maintained array that could silently drift from the registry.
const SECTOR_ORDER: Intervention["sector"][] = ["Steel", "Textile", "Aluminium", "Cement", "Fertiliser"];
const DOMINANT_LEVER = SECTOR_ORDER.map(sector => {
  const candidates = INTERVENTIONS.filter(i => i.sector === sector && i.effect2070 !== null);
  const dominant = candidates.reduce((a, b) => Math.abs(b.effect2070!) > Math.abs(a.effect2070!) ? b : a);
  return { sector, lever: dominant.name, value: dominant.effect2070!, type: dominant.type };
});

const PATTERNS = [
  {
    title: "No single technology generalises",
    detail: "Steel's dominant lever is CCUS (technology). Aluminium's is scrap (policy infrastructure). Textile's is RE-procurement (policy). Cement's is efficiency (cross-cutting). Fertiliser's is carbon-price presence (policy). Any 'silver bullet' narrative for industrial decarbonisation is wrong.",
    implication: "Sector-specific policy packages beat uniform frameworks.",
  },
  {
    title: "Terminal-year zeros often hide live levers",
    detail: "Cement INT-01 alt-fuel (null 2070 effect), Aluminium INT-03 CCUS (-0.67%), Fertiliser INT-02 feedstock (null 2070), Textile INT-04 efficiency (null 2070). In all four cases, direct route-level checks reveal the target route is already phased out by the solver's own economics — the lever hasn't failed, its window has closed.",
    implication: "Always report intermediate-year results, not just 2070. A 'null' result deserves route-level verification.",
  },
  {
    title: "Policy signals dominate where they exist",
    detail: "Fertiliser INT-05 shows carbon-price REMOVAL raises 2070 CO₂ to ~4.4× its baseline level (+341.5%). This is far larger than any single-tech lever's addition. The baseline's own (unsourced) carbon price is doing most of the heavy lifting.",
    implication: "Honest baselines matter. A model's 'business as usual' often embeds policy assumptions that would be contested if stated openly.",
  },
  {
    title: "Resource supply caps bind, not prices",
    detail: "Steel INT-02 (H₂ cost) = zero effect. Cement INT-05 (NITI's own demand) = infeasible. Textile biomass-phase-out = large route shuffle. Each exposes a capacity/supply constraint biting before economics does.",
    implication: "Modelling infrastructure build-out speed matters more than fine-tuning cost curves.",
  },
  {
    title: "Three candidates were excluded rather than estimated",
    detail: "Aluminium nuclear power (blocked on missing cost), Aluminium CCTS (screened on missing credit price), Textile heat-pump route (paper-only on derived rather than sourced electricity intensity). All three are evidenced as priorities by their sources, but implementing them would require fabricating a number no source provides.",
    implication: "Scope discipline — no parameter is filled with an invented value to complete a case — maintained end-to-end.",
  },
];

const POLICY_MATRIX = [
  { lever: "Carbon pricing (CCTS)",      who: "Ministry of Power / BEE", sectors: "Steel, cement (notified); aluminium, fertiliser, textile (not yet)", takeaway: "Make the price schedule public & credible. Even a weak price has a zero-signal null result when uncertain." },
  { lever: "Scrap/secondary expansion",  who: "MoS Steel Scrap Recycling Policy; MNRE E-waste; Al: NO dedicated policy yet", takeaway: "Steel has a 2019 policy. Aluminium's single largest lever has NO equivalent — this is a policy gap." },
  { lever: "National Green H₂ Mission",  who: "MNRE",                      sectors: "Steel, fertiliser (direct); cement, aluminium, textile (indirect via cost)", takeaway: "NGHM target = 5 Mt by 2030. Supply caps rather than prices bind steel's H₂-DRI deployment — infra beats subsidy." },
  { lever: "CCUS Mission pilots",        who: "DST / MoES",                sectors: "Cement (0.67 Mt/yr), steel (national), aluminium (captive coal)", takeaway: "Pilot-scale caps materially change model results. Timing of scale-up is a first-order policy choice." },
  { lever: "PLI schemes",                who: "DPIIT, sector-specific",    sectors: "All 5 (steel specialty, cement mod, al downstream, fert urea, textile MITRA)", takeaway: "Modelled as route-level cost adjustments. Alignment with decarbonisation routes is uneven." },
  { lever: "Energy efficiency (BEE PAT)", who: "BEE",                      sectors: "All industrial; CCTS replaces PAT from Phase 1", takeaway: "Cement's dominant lever (cost-saving, industry-can-implement). Policy = reduce frictions, not fund." },
];

export default function FindingsPage() {
  return (
    <BriefingShell
      title="Findings & Policy Implications"
      subtitle="Dominant lever per sector + cross-cutting patterns + policy recommendations by lever type."
    >
      <Section id="dominant" icon={<Target size={16} color={T.accent} />} title="Dominant lever by sector"
        subtitle="Each sector's single strongest result from its own paper. Fertiliser's bar shows the effect of REMOVING the lever (carbon price) — included because it's the largest single-magnitude finding in the whole project.">
        <ResponsiveContainer width="100%" height={260}>
          <BarChart data={DOMINANT_LEVER} layout="vertical" margin={{ top: 4, right: 50, left: 8, bottom: 4 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.06)" horizontal={false} />
            <XAxis type="number" tick={{ fontSize: 11, fill: T.dim }} unit="%" />
            <YAxis type="category" dataKey="sector" width={90} tick={{ fontSize: 12, fill: T.sub }} />
            <Tooltip contentStyle={{ background: "#fff", border: `1px solid ${T.border}`, borderRadius: 6, fontSize: 12 }}
              formatter={(val: unknown, _n: unknown, item) => {
                const lever = (item?.payload as { lever?: string } | undefined)?.lever ?? "";
                return [`${val}%`, lever];
              }} />
            <Bar dataKey="value" radius={[0, 4, 4, 0]}>
              {DOMINANT_LEVER.map((d, i) => (
                <Cell key={i} fill={d.value < 0 ? "#16a34a" : "#dc2626"} />
              ))}
              <LabelList dataKey="value" position="right" formatter={(v: unknown) => `${Number(v) > 0 ? "+" : ""}${v}%`} style={{ fontSize: 11, fill: T.muted }} />
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </Section>

      <Section id="patterns" icon={<Lightbulb size={16} color={T.accent} />} title="Cross-cutting patterns"
        subtitle="Five findings that emerged across 2+ sectors — each one with its real policy implication.">
        <div style={{ display: "flex", flexDirection: "column", gap: 10 }}>
          {PATTERNS.map((p, i) => (
            <div key={i} style={{ ...CARD, padding: 14, borderLeft: `3px solid ${T.accent}` }}>
              <h3 style={{ fontSize: 13.5, fontWeight: 700, color: T.text, margin: "0 0 6px" }}>{p.title}</h3>
              <p style={{ fontSize: 12, color: T.sub, lineHeight: 1.6, margin: "0 0 8px" }}>{p.detail}</p>
              <div style={{ padding: "7px 10px", background: T.bg, borderRadius: 4, fontSize: 11.5, color: T.muted }}>
                <b style={{ color: T.sub }}>Implication:</b> {p.implication}
              </div>
            </div>
          ))}
        </div>
      </Section>

      <Section id="resource-competition" icon={<Shuffle size={16} color={T.accent} />} title="Cross-sector resource competition: green hydrogen"
        subtitle="Steel and fertiliser both draw on the same national green-hydrogen supply story. Does one sector's demand compete with the other's?">
        <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.7, margin: "0 0 10px" }}>
          Both sectors model a green-hydrogen-based route against a national supply story explicitly tied to the
          National Green Hydrogen Mission (NGHM): steel&apos;s H₂-DRI-EAF route ramps toward a baseline hydrogen
          supply of 14 Mt/yr by 2070 (this project&apos;s own estimate of steel&apos;s share of the national
          mission target, not a confirmed government sectoral allocation), while fertiliser&apos;s Green-H₂ route
          is bounded by the IEA Sustainable Development Scenario&apos;s estimate that India could account for 25%
          of global electrolysis-based ammonia capacity by 2050 (25-30 GW of electrolyser capacity).
        </p>
        <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.7, margin: "0 0 10px" }}>
          Steel&apos;s hydrogen demand is independently verified to be supply-capped rather than price-sensitive in
          this project&apos;s own model (see Validation &amp; Uncertainty: a ±50%+ hydrogen price change produces
          zero change in steel&apos;s 2070 outcome), which is consistent with a genuinely binding national supply
          constraint rather than a modelling artefact. If steel&apos;s and fertiliser&apos;s hydrogen demand both
          draw on the same finite near-term electrolyser build-out, the two sectors are, in principle, competing
          for the same scarce early-stage supply.
        </p>
        <p style={{ fontSize: 12.5, color: "#b45309", lineHeight: 1.7, margin: 0 }}>
          <b>What cannot currently be established:</b> a quantified comparison (e.g. &quot;combined 2030 demand
          exceeds the NGHM&apos;s target by X Mt&quot;) requires converting fertiliser&apos;s electrolyser-capacity
          figure (GW) into an annual hydrogen mass figure (Mt/yr), which needs an assumed capacity factor — an
          assumption this project has explicitly declined to invent, for the same reason the Financial Assessment
          and other chapters decline to fill unsourced parameters. Until an India-specific electrolyser capacity-
          factor figure is sourced, this remains a qualitative finding (the two sectors plausibly compete for the
          same early-stage supply) rather than a quantified one.
        </p>
      </Section>

      <Section id="policy-matrix" icon={<Target size={16} color={T.accent} />} title="Policy implications matrix"
        subtitle="Which lever maps to which ministry / mission, and what the modelling tells each one.">
        <div style={{ overflowX: "auto" }}>
          <table style={{ width: "100%", fontSize: 12, borderCollapse: "collapse" }}>
            <thead>
              <tr style={{ background: T.bg, borderBottom: `2px solid ${T.border}` }}>
                <th style={{ padding: 10, textAlign: "left", fontSize: 10, letterSpacing: "0.1em", textTransform: "uppercase", color: T.dim, fontWeight: 700 }}>Lever</th>
                <th style={{ padding: 10, textAlign: "left", fontSize: 10, letterSpacing: "0.1em", textTransform: "uppercase", color: T.dim, fontWeight: 700 }}>Lead ministry / body</th>
                <th style={{ padding: 10, textAlign: "left", fontSize: 10, letterSpacing: "0.1em", textTransform: "uppercase", color: T.dim, fontWeight: 700 }}>Modelling takeaway</th>
              </tr>
            </thead>
            <tbody>
              {POLICY_MATRIX.map((r, i) => (
                <tr key={i} style={{ borderBottom: `1px solid ${T.border}` }}>
                  <td style={{ padding: 10, color: T.text, fontWeight: 600, verticalAlign: "top", minWidth: 180 }}>{r.lever}</td>
                  <td style={{ padding: 10, color: T.muted, verticalAlign: "top", minWidth: 180 }}>{r.who}<br/><span style={{ fontSize: 11 }}>{r.sectors}</span></td>
                  <td style={{ padding: 10, color: T.sub, verticalAlign: "top", lineHeight: 1.5 }}>{r.takeaway}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Section>

      <Section id="roadmap" icon={<Target size={16} color={T.accent} />} title="Implementation sequencing"
        subtitle="The same 6 levers from the Policy Matrix above, grouped by how far each already is from being a real, live policy instrument — a sequencing read off the existing analysis, not a new empirical claim.">
        <div style={{ display: "flex", flexDirection: "column", gap: 14 }}>
          {ROADMAP_PHASES.map((p, i) => (
            <div key={p.phase} style={{ ...CARD, padding: 14, borderLeft: `3px solid ${["#16a34a", "#b45309", T.accent][i]}` }}>
              <h4 style={{ fontSize: 13, fontWeight: 700, color: T.text, margin: "0 0 8px" }}>{p.phase}</h4>
              <ul style={{ fontSize: 12, color: T.sub, lineHeight: 1.7, paddingLeft: 18, margin: 0 }}>
                {p.items.map((it, j) => <li key={j} style={{ marginBottom: 4 }}>{it}</li>)}
              </ul>
            </div>
          ))}
        </div>
      </Section>

      <Section id="limits" icon={<AlertCircle size={16} color="#b45309" />} title="What this does NOT claim">
        <ul style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.8, paddingLeft: 20, margin: 0 }}>
          <li><b>Not a forecast.</b> Results are conditional on each scenario's stated assumptions and NITI Vol.4 demand.</li>
          <li><b>Not a ranking.</b> The &apos;dominant lever&apos; chart compares each sector to itself, not across sectors.</li>
          <li><b>Individual, not exhaustive.</b> Each intervention here changes ONE parameter against RUN-0; the Proposed Integrated Transition Scenario (see Interventions &amp; Scenario Builder) tests combined policy packages for 4 of the 5 sectors, with interaction effects reported explicitly.</li>
          <li><b>Not an endorsement.</b> Nuclear, CBAM, blue hydrogen etc. appear where sources document them — this project doesn&apos;t vote for or against any.</li>
          <li><b>Not uniformly executed.</b> {statusCounts().live} of {TOTAL_INTERVENTIONS} candidate interventions have been run through the live model; the remainder are documented analytically from the source evidence. See <Link href="/briefing/interventions" style={{ color: T.accent }}>Interventions Explorer</Link> for each candidate&apos;s status.</li>
        </ul>
      </Section>

      <Section id="conclusions" icon={<Lightbulb size={16} color={T.accent} />} title="Conclusions">
        <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.75, margin: "0 0 10px" }}>
          This project set out to answer: <i>&quot;{RESEARCH_QUESTION}&quot;</i>
        </p>
        <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.75, margin: "0 0 10px" }}>
          The modelling across 5 sectors, 25 candidate interventions and one proposed integrated scenario does not
          support a single dominant lever or a uniform policy prescription. Instead, three findings carry across
          sectors and are defensible against the evidence assembled here: {ORIGINAL_CONTRIBUTION}
        </p>
        <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.75, margin: 0 }}>
          None of this is a forecast of what India&apos;s industrial sector will do by 2070 — it is a conditional,
          auditable account of what this project&apos;s own models say would happen under stated assumptions, checked
          against historical production data, two independently published roadmaps, and a documented sensitivity
          exercise (see <Link href="/briefing/validation" style={{ color: T.accent }}>Validation &amp; Uncertainty</Link>).
          Where the evidence runs out — aluminium&apos;s net-zero roadmap target, a full cross-sector hydrogen
          capacity-balance, discounted marginal abatement cost curves — this project says so explicitly rather than
          filling the gap with an invented number.
        </p>
      </Section>
    </BriefingShell>
  );
}
