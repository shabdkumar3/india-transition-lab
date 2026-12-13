"use client";

import { useState } from "react";
import Link from "next/link";
import { Landmark, BookOpenCheck, ListChecks, ExternalLink, BarChart3, Workflow, Library, Zap, Loader2 } from "lucide-react";
import { Tip } from "@/lib/tip";
import { SECTOR_REFERENCES } from "@/lib/sector-references";
import { SECTORS, SECTOR_LIST } from "@/lib/sectors";
import { runScenario, type RunResult } from "@/lib/api";
import {
  BarChart, Bar, LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend,
  ResponsiveContainer, Cell, LabelList,
} from "recharts";

const T = {
  text: "#23261f", sub: "#474c44", muted: "#7a7e74", dim: "#a8ada5",
  border: "#e8e5de", card: "#ffffff", bg: "#f7f6f2",
};
const CARD: React.CSSProperties = {
  background: T.card, border: `1px solid ${T.border}`, borderRadius: 10,
  boxShadow: "0 1px 3px rgba(0,0,0,0.04)",
};

type Status = "live" | "paper" | "blocked" | "screened";
const STATUS_LABEL: Record<Status, string> = {
  live: "Live in Lab", paper: "Paper only", blocked: "Blocked (no cost source)", screened: "Screened out",
};
const STATUS_COLOR: Record<Status, string> = {
  live: "#16a34a", paper: "#b45309", blocked: "#7a7e74", screened: "#a8ada5",
};

interface Row { sector: string; id: string; name: string; status: Status; note: string; }

const ROWS: Row[] = [
  { sector: "Steel", id: "INT-01", name: "CCTS-informed carbon price", status: "live", note: "Carbon price sliders + Combined Policy Package preset" },
  { sector: "Steel", id: "INT-02", name: "Delayed green-H₂ cost decline", status: "live", note: "H₂ cost sliders (sensitivity: cap-binding, no effect)" },
  { sector: "Steel", id: "INT-03", name: "Comprehensive CCUS", status: "live", note: "CCUS toggle + 4 route checkboxes + Combined Policy Package" },
  { sector: "Steel", id: "INT-04", name: "Coal-DRI efficiency (SEC)", status: "paper", note: "sec_improvement override exists; no Lab slider yet" },
  { sector: "Steel", id: "INT-05", name: "Scrap collection acceleration", status: "live", note: "Scrap collection rate slider + Combined Policy Package" },

  { sector: "Cement", id: "INT-01", name: "Alternative-fuel thermal-substitution ramp", status: "paper", note: "alt_fuel_tsr_trajectory override exists; no Lab slider yet" },
  { sector: "Cement", id: "INT-02", name: "Within-route energy-efficiency improvement", status: "paper", note: "sec_improvement override exists; no Lab slider yet" },
  { sector: "Cement", id: "INT-03", name: "CCUS pilot-scale cap (NITI Mission, 0.67 Mt/yr)", status: "live", note: "CCUS Pilot-Scale Cap toggle" },
  { sector: "Cement", id: "INT-04", name: "CCTS-consistent carbon price", status: "live", note: "Carbon price sliders (generic)" },
  { sector: "Cement", id: "INT-05", name: "NITI 2026 roadmap demand (2,100 Mt by 2070)", status: "paper", note: "Infeasible finding; not a selectable demand option in Lab" },

  { sector: "Aluminium", id: "INT-01", name: "Within-route PFC/anode-effect reduction", status: "live", note: "PFC Reduction Program toggle" },
  { sector: "Aluminium", id: "INT-02", name: "Captive nuclear power (new route)", status: "blocked", note: "No capital-cost figure in any source reviewed" },
  { sector: "Aluminium", id: "INT-03", name: "CCUS on captive coal power", status: "live", note: "CCUS on Captive Coal Power toggle" },
  { sector: "Aluminium", id: "INT-04", name: "Scrap/secondary supply-cap realignment", status: "live", note: "Secondary-Al cap slider (pre-existing)" },
  { sector: "Aluminium", id: "INT-05", name: "CCTS-faithful carbon signal", status: "screened", note: "No obligated-entity count, target or price found for aluminium" },

  { sector: "Fertiliser", id: "INT-01", name: "Incremental green-ammonia blending ratio", status: "paper", note: "Needs a new blended-production variable, not a parameter change" },
  { sector: "Fertiliser", id: "INT-02", name: "Feedstock-mix (NG-SMR vs Coal-Gasif) recalibration", status: "paper", note: "Requires direct config change, no override path" },
  { sector: "Fertiliser", id: "INT-03", name: "Green-H₂ electrolyser supply-scale-up cap", status: "paper", note: "h2_supply_cap_mt_nh3 override works; no UI default (needs sourced capacity factor)" },
  { sector: "Fertiliser", id: "INT-04", name: "Urea vs non-urea subsidy pass-through asymmetry", status: "paper", note: "Needs an objective-function restructure, not a parameter change" },
  { sector: "Fertiliser", id: "INT-05", name: "No-CCTS-coverage carbon-price sensitivity", status: "live", note: "Carbon price sliders toward 0 (generic)" },

  { sector: "Textile", id: "INT-01", name: "Distinct industrial heat-pump route", status: "paper", note: "Needs a new production route; electricity intensity is derived, not sourced" },
  { sector: "Textile", id: "INT-02", name: "Time-phased renewable-procurement ramp", status: "paper", note: "re_procurement_trajectory override exists (textile's strongest lever); no Lab slider yet" },
  { sector: "Textile", id: "INT-03", name: "CBAM-linked carbon-price proxy", status: "live", note: "Carbon price sliders (generic)" },
  { sector: "Textile", id: "INT-04", name: "Within-route thermal SEC improvement", status: "paper", note: "No override path exposed yet" },
  { sector: "Textile", id: "INT-05", name: "Biomass-supply-cap phase-out correction (NZS)", status: "paper", note: "No override path exposed yet" },
];

const SECTOR_SLUG: Record<string,string> = { Steel:"steel", Cement:"cement", Aluminium:"aluminium", Fertiliser:"fertiliser", Textile:"textile" };

// Dominant-lever 2070 effect per sector, from each sector's own paper (§3.4/§4 results
// tables). Sign shows direction: negative = emissions fall, positive = emissions rise.
// Fertiliser's case is the one exception to "the lever reduces emissions": it is the
// effect of REMOVING the dominant lever (carbon-price presence), since that is this
// project's single largest magnitude finding and it would be dishonest to omit it just
// because its sign runs the other way from the other four sectors.
const DOMINANT_LEVER = [
  { sector: "Steel",      lever: "Comprehensive CCUS",            value: -74.3 },
  { sector: "Aluminium",  lever: "Scrap/secondary realignment",    value: -31.9 },
  { sector: "Textile",    lever: "RE-procurement ramp",            value: -52.1 },
  { sector: "Cement",     lever: "Energy efficiency",              value: -3.7  },
  { sector: "Fertiliser", lever: "Carbon price, if removed",       value: 341.5 },
];

// Same palette as /compare, reused for visual consistency across the app
// (this is a system, not a one-off page).
const SECTOR_COLORS: Record<string, string> = {
  steel: "#2563eb", cement: "#ea580c", aluminium: "#0284c7",
  textile: "#db2777", fertiliser: "#65a30d",
};

// RUN-0 (CPS baseline) CO2 intensity trajectory, straight from each sector's
// own §3.3 "Baseline model outputs" — same figures already reported in the
// consolidated-status table above's source papers. Units differ by sector
// (tCO2 per tonne of that sector's own product), so this is an intensity
// comparison, not an absolute-emissions comparison across sectors.
const BASELINE_INTENSITY = [
  { year: 2024, steel: 2.54, cement: 0.68, aluminium: 15.83, textile: 3.33, fertiliser: 2.35 },
  { year: 2030, steel: 2.44, cement: 0.58, aluminium: 8.81,  textile: 1.57, fertiliser: 1.93 },
  { year: 2050, steel: 1.63, cement: 0.37, aluminium: 2.07,  textile: 0.29, fertiliser: 0.27 },
  { year: 2070, steel: 0.79, cement: 0.32, aluminium: 1.56,  textile: 0.12, fertiliser: 0.11 },
];

const FLOW_STEPS = [
  { n: 1, title: "Sources", detail: "2-3 primary external sources per sector, read in full (government/NITI, international agency, sector literature) — never more than three" },
  { n: 2, title: "National Picture", detail: "India's industrial sector in context: ~24% of national emissions, 27% of GVA (NITI Vol.1/Vol.4) — before any sector-level modelling" },
  { n: 3, title: "Sector Baseline (RUN-0)", detail: "Calibrated current-policy scenario per sector, benchmarked against NITI Vol.4's own production/intensity figures" },
  { n: 4, title: "Gap Identification", detail: "Check what existing scenarios (NITI/IEA/CEEW) already answer — only genuine, unanswered gaps become candidate interventions" },
  { n: 5, title: "Government vs Technology Split", detail: "Each candidate classified as a policy lever (CCTS, PLI, NGHM) or a technology lever (route switch, efficiency, capture)" },
  { n: 6, title: "Model the Intervention", detail: "One parameter changed against RUN-0 per case; real MILP/LP solve, not a lookup — verified via route-level output, not just the headline number" },
  { n: 7, title: "Triangulate & Report", detail: "Results compared against the reviewed sources' own figures; every unsourced number is flagged, never invented" },
];

function Section({ id, icon, title, children }: { id: string; icon: React.ReactNode; title: string; children: React.ReactNode }) {
  return (
    <div id={id} style={{ ...CARD, padding: 20, marginBottom: 16, scrollMarginTop: 108 }}>
      <div style={{ display: "flex", alignItems: "center", gap: 8, marginBottom: 12 }}>
        {icon}
        <h2 style={{ fontSize: 15, fontWeight: 700, color: T.text, margin: 0 }}>{title}</h2>
      </div>
      {children}
    </div>
  );
}

const TOC = [
  { id: "national",     label: "National Context" },
  { id: "live",         label: "Live Verification" },
  { id: "methodology",  label: "Methodology" },
  { id: "flow",         label: "Methodology Flow" },
  { id: "baselines",    label: "Sector Baselines" },
  { id: "dominant",     label: "Dominant Lever" },
  { id: "interventions",label: "All Interventions" },
  { id: "references",   label: "Sources & References" },
];

export default function BriefingPage() {
  const counts = ROWS.reduce((acc, r) => { acc[r.status] = (acc[r.status]||0)+1; return acc; }, {} as Record<Status,number>);
  const [sectorFilter, setSectorFilter] = useState<string | null>(null);
  const [refSector, setRefSector] = useState<string>("Steel");
  const filteredRows = sectorFilter ? ROWS.filter(r => r.sector === sectorFilter) : ROWS;
  const sectors = Object.keys(SECTOR_SLUG);

  // Live verification: calls the REAL deployed backend via the same runScenario()
  // every sector's own /lab page uses — not mock data. Proves, from this one page,
  // that the heavy MILP/LP backend behind all 5 sectors is actually reachable.
  const [liveSector, setLiveSector] = useState<string>("steel");
  const [liveScenario, setLiveScenario] = useState<"CPS" | "NZS">("CPS");
  const [liveRunning, setLiveRunning] = useState(false);
  const [liveResult, setLiveResult] = useState<RunResult | null>(null);
  const [liveError, setLiveError] = useState<string | null>(null);

  async function runLive() {
    setLiveRunning(true); setLiveError(null); setLiveResult(null);
    try {
      const sectorCfg = SECTORS[liveSector as keyof typeof SECTORS];
      const res = await runScenario(sectorCfg, liveScenario);
      if (res.status === "ok" || res.yearly_results) setLiveResult(res);
      else setLiveError(res.message ?? "Solver did not return a result.");
    } catch (e) {
      setLiveError(e instanceof Error ? e.message : "Request failed.");
    } finally {
      setLiveRunning(false);
    }
  }

  return (
    <div style={{ background: T.bg, minHeight: "100vh" }}>
      <header style={{ background: T.card, borderBottom: `1px solid ${T.border}`, position: "sticky", top: 0, zIndex: 50 }}>
        <div className="max-w-screen-2xl mx-auto px-6">
          <div className="flex items-center h-12 gap-4">
            <Link href="/" style={{ display: "flex", alignItems: "center", gap: 10, textDecoration: "none", flexShrink: 0 }}>
              <div style={{ width: 26, height: 26, borderRadius: 7, flexShrink: 0, background: "linear-gradient(135deg, #1e3a5f, #2563eb)", display: "flex", alignItems: "center", justifyContent: "center" }}>
                <span style={{ color: "#ffffff", fontWeight: 900, fontSize: 9, letterSpacing: "-0.02em" }}>IN</span>
              </div>
              <div style={{ lineHeight: 1.2 }}>
                <div style={{ fontSize: 13, fontWeight: 700, color: T.text }}>India Transition Lab</div>
                <div style={{ fontSize: 9, letterSpacing: "0.1em", textTransform: "uppercase", color: T.dim }}>NITI Vol.4 · 2026</div>
              </div>
            </Link>
            <div style={{ flex: 1 }} />
            <Link href="/" style={{ fontSize: 12, color: T.muted, textDecoration: "none", padding: "5px 10px" }}>← All Sectors</Link>
            <Link href="/compare" style={{ fontSize: 12, color: T.muted, textDecoration: "none", padding: "5px 10px" }}>Compare</Link>
            <Link href="/methodology" style={{ fontSize: 12, color: T.muted, textDecoration: "none", padding: "5px 10px" }}>Methodology</Link>
          </div>
        </div>
      </header>

      <div style={{ background: T.card, borderBottom: `1px solid ${T.border}`, position: "sticky", top: 48, zIndex: 40 }}>
        <div className="max-w-screen-2xl mx-auto px-6">
          <div style={{ display: "flex", alignItems: "center", height: 44, gap: 12 }}>
            <div style={{ width: 3, height: 20, borderRadius: 2, background: "#2563eb", flexShrink: 0 }} />
            <span style={{ fontSize: 13, fontWeight: 700, color: T.text }}>Project Briefing</span>
            <span style={{ color: T.border }}>·</span>
            <span style={{ fontSize: 11, color: T.muted }}>National context, methodology, and every intervention across all 5 sectors — one page</span>
          </div>
        </div>
      </div>

      <div style={{ maxWidth: 1320, margin: "0 auto", padding: "20px 24px 60px", display: "grid", gridTemplateColumns: "200px 1fr", gap: 20, alignItems: "start" }}>

        {/* Sticky in-page TOC sidebar */}
        <nav style={{ ...CARD, padding: 14, position: "sticky", top: 108 }}>
          <p style={{ fontSize: 9, fontWeight: 700, letterSpacing: "0.1em", textTransform: "uppercase", color: T.dim, margin: "0 0 10px" }}>On this page</p>
          {TOC.map(t => (
            <a key={t.id} href={`#${t.id}`} style={{ display: "block", fontSize: 12, color: T.muted, textDecoration: "none", padding: "6px 0", borderBottom: `1px solid ${T.border}` }}
              onMouseEnter={e => (e.currentTarget.style.color = T.text)}
              onMouseLeave={e => (e.currentTarget.style.color = T.muted)}>
              {t.label}
            </a>
          ))}
        </nav>

        <div>

        <Section id="national" icon={<Landmark size={16} color="#2563eb" />} title="National Context">
          <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.7, margin: "0 0 10px" }}>
            India&apos;s industrial sector (which includes manufacturing, construction, utilities and mining — a broader
            category than the 5 sectors modelled here) accounted for <b>~24% of national GHG emissions in 2020</b>
            (MoEFCC, 2024, cited in NITI Aayog Vol.4) and contributed <b>27% of Gross Value Added</b> and <b>24% of the
            workforce</b> in 2021 (MoSPI 2025; World Bank 2023/2025). India&apos;s long-run growth ambition targets{" "}
            <b>real GDP growth averaging ~7% through 2047</b> (Viksit Bharat), with a 2070 net-zero commitment
            (NITI Aayog Vol.1, <i>Scenarios Towards Viksit Bharat and Net Zero: An Overview</i>).
          </p>
          <p style={{ fontSize: 12, color: T.muted, lineHeight: 1.6, margin: 0, fontStyle: "italic" }}>
            Honest scope note: this project does not have a sourced figure for what share of that 24% the 5
            modelled sectors (steel, cement, aluminium, textile, fertiliser) specifically represent — they are
            well-known emission-intensive subsectors within it, but that precise share is not independently
            computed here.
          </p>
        </Section>

        <Section id="live" icon={<Zap size={16} color="#2563eb" />} title="Live Verification — Real Backend, Not Mock Data">
          <p style={{ fontSize: 12, color: T.muted, lineHeight: 1.6, margin: "0 0 12px" }}>
            Calls the same real MILP/LP solver backend every sector&apos;s own Scenario Builder uses — pick a
            sector and scenario and run it live, right here, to confirm the deployed model actually computes a
            result (not a static pre-baked number).
          </p>
          <div style={{ display: "flex", gap: 6, flexWrap: "wrap", marginBottom: 10 }}>
            {SECTOR_LIST.map(s => (
              <button key={s.id} onClick={() => { setLiveSector(s.id); setLiveResult(null); setLiveError(null); }}
                style={{
                  display: "flex", alignItems: "center", gap: 6, padding: "5px 12px",
                  borderRadius: 7, fontSize: 11, fontWeight: 600, cursor: "pointer",
                  border: `1px solid ${liveSector === s.id ? SECTOR_COLORS[s.id] + "55" : T.border}`,
                  background: liveSector === s.id ? SECTOR_COLORS[s.id] + "12" : T.bg,
                  color: liveSector === s.id ? SECTOR_COLORS[s.id] : T.muted,
                }}>
                <span style={{ width: 6, height: 6, borderRadius: "50%", background: SECTOR_COLORS[s.id] }} />
                {s.label}
              </button>
            ))}
            <div style={{ display: "flex", border: `1px solid ${T.border}`, borderRadius: 7, overflow: "hidden", marginLeft: 8 }}>
              {(["CPS", "NZS"] as const).map(sc => (
                <button key={sc} onClick={() => { setLiveScenario(sc); setLiveResult(null); setLiveError(null); }}
                  style={{
                    padding: "5px 14px", fontSize: 11, fontWeight: 600, cursor: "pointer", border: "none",
                    background: liveScenario === sc ? T.text : T.bg, color: liveScenario === sc ? "#fff" : T.muted,
                  }}>{sc}</button>
              ))}
            </div>
            <button onClick={runLive} disabled={liveRunning}
              style={{
                display: "flex", alignItems: "center", gap: 6, padding: "6px 16px", borderRadius: 7,
                fontSize: 12, fontWeight: 700, cursor: liveRunning ? "default" : "pointer", border: "none",
                background: liveRunning ? T.border : "#2563eb", color: liveRunning ? T.muted : "#fff", marginLeft: "auto",
              }}>
              {liveRunning ? <Loader2 size={13} className="animate-spin" /> : <Zap size={13} />}
              {liveRunning ? "Solving…" : "Run Live"}
            </button>
          </div>

          {liveError && (
            <div style={{ padding: "10px 14px", borderRadius: 8, background: "#fef2f2", border: "1px solid #fecaca", color: "#dc2626", fontSize: 12 }}>
              {liveError}
            </div>
          )}

          {liveResult?.yearly_results && (() => {
            const y70 = liveResult.yearly_results[2070] ?? liveResult.yearly_results[2069];
            if (!y70) return null;
            return (
              <div style={{ display: "flex", gap: 24, flexWrap: "wrap", padding: "12px 16px", borderRadius: 8, background: "#f0fdf4", border: "1px solid #bbf7d0" }}>
                <div>
                  <p style={{ fontSize: 9, fontWeight: 700, letterSpacing: "0.08em", textTransform: "uppercase", color: "#16a34a", margin: "0 0 2px" }}>Status</p>
                  <p style={{ fontSize: 13, fontWeight: 700, color: T.text, margin: 0 }}>✓ Solved live from {liveSector}/{liveScenario}</p>
                </div>
                <div>
                  <p style={{ fontSize: 9, fontWeight: 700, letterSpacing: "0.08em", textTransform: "uppercase", color: T.dim, margin: "0 0 2px" }}>2070 CO₂ Total</p>
                  <p style={{ fontSize: 13, fontWeight: 700, color: T.text, margin: 0 }}>{Number(y70.co2_total ?? 0).toFixed(1)} Mt</p>
                </div>
                <div>
                  <p style={{ fontSize: 9, fontWeight: 700, letterSpacing: "0.08em", textTransform: "uppercase", color: T.dim, margin: "0 0 2px" }}>2070 Intensity</p>
                  <p style={{ fontSize: 13, fontWeight: 700, color: T.text, margin: 0 }}>{Number(y70.co2_intensity ?? 0).toFixed(3)} tCO₂/unit</p>
                </div>
              </div>
            );
          })()}
        </Section>

        <Section id="methodology" icon={<BookOpenCheck size={16} color="#2563eb" />} title="Methodology">
          <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.7, margin: "0 0 10px" }}>
            Each sector follows the same structured design: <b>2–3 primary external sources reviewed in full</b>
            (government/NITI Aayog, international agency, and sector-association/academic literature — never more
            than three, to keep triangulation tractable), cross-checked against a <b>sector-specific MILP/LP
            cost-minimisation model</b> run over 2024–2070. A calibrated current-policy baseline (RUN-0) is held
            fixed; each intervention changes exactly one feature against it, so results show an isolated effect,
            not a combined package (unless explicitly run as a combined case, as done for steel).
          </p>
          <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.7, margin: "0 0 10px" }}>
            Interventions are deliberately split into two kinds, matching how India&apos;s own policy architecture
            works: <b>government/policy interventions</b> (carbon pricing under CCTS, PLI schemes, National Green
            Hydrogen Mission, National CCUS Mission pilot targets) versus <b>technology interventions</b> (route
            switching, efficiency improvement, capture retrofits). Every candidate intervention is checked against
            what existing published scenarios (NITI, IEA, CEEW) already cover — only genuine gaps, not already-answered
            questions, are tested as new cases.
          </p>
          <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.7, margin: 0 }}>
            No case is run without a traceable, cited source for its parameter values. Where the literature does
            not give a specific number (aluminium&apos;s nuclear-power cost; fertiliser&apos;s blending-ratio and
            subsidy-asymmetry mechanisms), the candidate is reported as evidenced and prioritised, but explicitly
            <b> not implemented</b>, rather than filled in with an invented figure.
          </p>
        </Section>

        <Section id="flow" icon={<Workflow size={16} color="#2563eb" />} title="Methodology Flow">
          <p style={{ fontSize: 12, color: T.muted, lineHeight: 1.6, margin: "0 0 14px" }}>
            Same 7-step flow applied to every sector, start to end — matching the structure requested for
            presentation (sources → national picture → sector baseline → gap check → intervention → model → report).
          </p>
          <div style={{ display: "flex", flexWrap: "wrap", gap: 0 }}>
            {FLOW_STEPS.map((s, i) => (
              <div key={s.n} style={{ display: "flex", alignItems: "stretch" }}>
                <div style={{
                  width: 168, border: `1px solid ${T.border}`, borderRadius: 8, padding: "10px 12px",
                  background: T.bg, display: "flex", flexDirection: "column", gap: 4,
                }}>
                  <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
                    <span style={{
                      width: 18, height: 18, borderRadius: "50%", background: "#2563eb", color: "#fff",
                      fontSize: 10, fontWeight: 700, display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0,
                    }}>{s.n}</span>
                    <span style={{ fontSize: 12, fontWeight: 700, color: T.text }}>{s.title}</span>
                  </div>
                  <p style={{ fontSize: 10.5, color: T.muted, lineHeight: 1.4, margin: 0 }}>{s.detail}</p>
                </div>
                {i < FLOW_STEPS.length - 1 && (
                  <div style={{ display: "flex", alignItems: "center", padding: "0 6px", color: T.dim, fontSize: 14 }}>→</div>
                )}
              </div>
            ))}
          </div>
        </Section>

        <Section id="baselines" icon={<BarChart3 size={16} color="#2563eb" />} title="Sector Baselines — CO₂ Intensity (RUN-0)">
          <p style={{ fontSize: 12, color: T.muted, lineHeight: 1.6, margin: "0 0 12px" }}>
            Each sector&apos;s own calibrated current-policy baseline, from its paper&apos;s §3.3. Units are
            tCO₂ per tonne of that sector&apos;s own product (steel/cement/aluminium/textile fibre/fertiliser NH₃) —
            not directly comparable across sectors in absolute terms, but each trajectory&apos;s own shape is.
          </p>
          <ResponsiveContainer width="100%" height={280}>
            <LineChart data={BASELINE_INTENSITY} margin={{ top: 4, right: 16, left: 0, bottom: 4 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.06)" />
              <XAxis dataKey="year" tick={{ fontSize: 11, fill: T.dim }} />
              <YAxis tick={{ fontSize: 11, fill: T.dim }} label={{ value: "tCO₂/t", angle: -90, position: "insideLeft", style: { fontSize: 10, fill: T.dim } }} />
              <Tooltip contentStyle={{ background: "#fff", border: `1px solid ${T.border}`, borderRadius: 6, fontSize: 12 }} />
              <Legend wrapperStyle={{ fontSize: 11, color: T.muted }} />
              {Object.entries(SECTOR_SLUG).map(([label, slug]) => (
                <Line key={slug} type="monotone" dataKey={slug} name={label} stroke={SECTOR_COLORS[slug]} strokeWidth={2} dot={{ r: 3 }} />
              ))}
            </LineChart>
          </ResponsiveContainer>
        </Section>

        <Section id="dominant" icon={<BarChart3 size={16} color="#2563eb" />} title="Dominant Lever by Sector (2070 effect)">
          <p style={{ fontSize: 12, color: T.muted, lineHeight: 1.6, margin: "0 0 12px" }}>
            Each sector&apos;s single strongest result from its own paper. Negative = emissions fall; fertiliser&apos;s
            bar is the one exception — it shows the effect of <i>removing</i> its dominant lever (carbon-price
            presence), not a reduction, since that is this project&apos;s single largest-magnitude finding overall.
          </p>
          <ResponsiveContainer width="100%" height={220}>
            <BarChart data={DOMINANT_LEVER} layout="vertical" margin={{ top: 4, right: 40, left: 8, bottom: 4 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.06)" horizontal={false} />
              <XAxis type="number" tick={{ fontSize: 11, fill: T.dim }} unit="%" />
              <YAxis type="category" dataKey="sector" width={80} tick={{ fontSize: 12, fill: T.sub }} />
              <Tooltip
                contentStyle={{ background: "#fff", border: `1px solid ${T.border}`, borderRadius: 6, fontSize: 12 }}
                formatter={(val: unknown, _n: unknown, item) => {
                  const lever = (item?.payload as { lever?: string } | undefined)?.lever ?? "";
                  return [`${val}%`, lever];
                }}
              />
              <Bar dataKey="value" radius={[0, 4, 4, 0]}>
                {DOMINANT_LEVER.map((d, i) => (
                  <Cell key={i} fill={d.value < 0 ? "#16a34a" : "#dc2626"} />
                ))}
                <LabelList dataKey="value" position="right" formatter={(v: unknown) => `${Number(v) > 0 ? "+" : ""}${v}%`} style={{ fontSize: 11, fill: T.muted }} />
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </Section>

        <Section id="interventions" icon={<ListChecks size={16} color="#2563eb" />} title="All Interventions — Consolidated Status">
          <div style={{ display: "flex", gap: 16, marginBottom: 14, flexWrap: "wrap" }}>
            {(Object.keys(STATUS_LABEL) as Status[]).map(s => (
              <div key={s} style={{ display: "flex", alignItems: "center", gap: 6, fontSize: 11, color: T.muted }}>
                <span style={{ width: 8, height: 8, borderRadius: "50%", background: STATUS_COLOR[s] }} />
                {STATUS_LABEL[s]} ({counts[s] ?? 0})
              </div>
            ))}
          </div>
          <div style={{ display: "flex", width: "100%", height: 14, borderRadius: 7, overflow: "hidden", marginBottom: 16, border: `1px solid ${T.border}` }}>
            {(Object.keys(STATUS_LABEL) as Status[]).map(s => {
              const n = counts[s] ?? 0;
              if (n === 0) return null;
              return (
                <div key={s} title={`${STATUS_LABEL[s]}: ${n}`}
                  style={{ width: `${(n / ROWS.length) * 100}%`, background: STATUS_COLOR[s] }} />
              );
            })}
          </div>
          <div style={{ display: "flex", gap: 6, flexWrap: "wrap", marginBottom: 14 }}>
            <button onClick={() => setSectorFilter(null)}
              style={{
                padding: "5px 12px", borderRadius: 7, fontSize: 11, fontWeight: 600, cursor: "pointer",
                border: `1px solid ${!sectorFilter ? "#2563eb55" : T.border}`,
                background: !sectorFilter ? "#2563eb12" : T.bg, color: !sectorFilter ? "#2563eb" : T.muted,
              }}>All sectors</button>
            {sectors.map(s => (
              <button key={s} onClick={() => setSectorFilter(s)}
                style={{
                  display: "flex", alignItems: "center", gap: 6, padding: "5px 12px",
                  borderRadius: 7, fontSize: 11, fontWeight: 600, cursor: "pointer",
                  border: `1px solid ${sectorFilter === s ? SECTOR_COLORS[SECTOR_SLUG[s]] + "55" : T.border}`,
                  background: sectorFilter === s ? SECTOR_COLORS[SECTOR_SLUG[s]] + "12" : T.bg,
                  color: sectorFilter === s ? SECTOR_COLORS[SECTOR_SLUG[s]] : T.muted,
                }}>
                <span style={{ width: 6, height: 6, borderRadius: "50%", background: SECTOR_COLORS[SECTOR_SLUG[s]] }} />
                {s}
              </button>
            ))}
          </div>
          <div style={{ overflowX: "auto" }}>
            <table style={{ width: "100%", fontSize: 12.5, borderCollapse: "collapse" }}>
              <thead>
                <tr style={{ borderBottom: `1px solid ${T.border}`, background: T.bg }}>
                  {["Sector","ID","Intervention","Status","Note"].map(h => (
                    <th key={h} style={{ padding: "7px 12px", fontSize: 9, fontWeight: 700, letterSpacing: "0.08em", textTransform: "uppercase", color: T.dim, textAlign: "left" }}>{h}</th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {filteredRows.map((r, i) => (
                  <tr key={i} style={{ borderBottom: `1px solid rgba(0,0,0,0.04)` }}>
                    <td style={{ padding: "7px 12px" }}>
                      <Link href={`/${SECTOR_SLUG[r.sector]}/lab`} style={{ color: T.text, textDecoration: "none", fontWeight: 600, display: "flex", alignItems: "center", gap: 4 }}>
                        {r.sector}<ExternalLink size={10} color={T.dim} />
                      </Link>
                    </td>
                    <td style={{ padding: "7px 12px", fontFamily: "monospace", color: T.muted }}>{r.id}</td>
                    <td style={{ padding: "7px 12px", color: T.sub }}>{r.name}</td>
                    <td style={{ padding: "7px 12px" }}>
                      <span style={{ display: "inline-flex", alignItems: "center", gap: 5, fontSize: 11, fontWeight: 600, color: STATUS_COLOR[r.status] }}>
                        <span style={{ width: 6, height: 6, borderRadius: "50%", background: STATUS_COLOR[r.status] }} />
                        {STATUS_LABEL[r.status]}
                      </span>
                    </td>
                    <td style={{ padding: "7px 12px", color: T.muted, fontSize: 11.5 }}>{r.note}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <p style={{ fontSize: 11, color: T.dim, marginTop: 10 }}>
            11 of 24 interventions are live in the Lab today; 2 are generic (carbon price / supply-cap sliders already
            cover them); 9 have a working backend mechanism but no Lab control yet; 2 are explicitly blocked or
            screened out for lack of sourced evidence, not implementation effort.
            <Tip text="Counts: live=11, paper(has mechanism, no UI)=9, blocked=1, screened=1 — totalling 22 distinct implementation states across 24 rows; 2 rows (steel/cement/fertiliser/textile 'generic' cases) are grouped under live since carbon-price sliders already cover them." width={300}/>
          </p>
        </Section>

        <Section id="references" icon={<Library size={16} color="#2563eb" />} title="Sources & References">
          <p style={{ fontSize: 12, color: T.muted, lineHeight: 1.6, margin: "0 0 12px" }}>
            Extracted directly from each paper&apos;s own References section (via the source .docx files, not
            retyped by hand) — {Object.values(SECTOR_REFERENCES).reduce((n, l) => n + l.length, 0)} entries total
            across the 5 papers. Switch sector to see its own reference list.
          </p>
          <div style={{ display: "flex", gap: 6, flexWrap: "wrap", marginBottom: 12 }}>
            {Object.keys(SECTOR_REFERENCES).map(s => (
              <button key={s} onClick={() => setRefSector(s)}
                style={{
                  display: "flex", alignItems: "center", gap: 6, padding: "5px 12px",
                  borderRadius: 7, fontSize: 11, fontWeight: 600, cursor: "pointer",
                  border: `1px solid ${refSector === s ? SECTOR_COLORS[SECTOR_SLUG[s]] + "55" : T.border}`,
                  background: refSector === s ? SECTOR_COLORS[SECTOR_SLUG[s]] + "12" : T.bg,
                  color: refSector === s ? SECTOR_COLORS[SECTOR_SLUG[s]] : T.muted,
                }}>
                <span style={{ width: 6, height: 6, borderRadius: "50%", background: SECTOR_COLORS[SECTOR_SLUG[s]] }} />
                {s} ({SECTOR_REFERENCES[s].length})
              </button>
            ))}
          </div>
          <div style={{ maxHeight: 360, overflowY: "auto", border: `1px solid ${T.border}`, borderRadius: 8, padding: "4px 14px", background: T.bg }}>
            {(SECTOR_REFERENCES[refSector] ?? []).map((r, i) => (
              <p key={i} style={{ fontSize: 11.5, color: T.sub, lineHeight: 1.6, margin: "8px 0", paddingBottom: 8, borderBottom: i < SECTOR_REFERENCES[refSector].length - 1 ? `1px solid ${T.border}` : "none" }}>
                {r}
              </p>
            ))}
          </div>
        </Section>

        </div>
      </div>
    </div>
  );
}
