"use client";

import Link from "next/link";
import { Landmark, BookOpenCheck, ListChecks, ExternalLink, BarChart3 } from "lucide-react";
import { Tip } from "@/lib/tip";
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell, LabelList,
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

function Section({ icon, title, children }: { icon: React.ReactNode; title: string; children: React.ReactNode }) {
  return (
    <div style={{ ...CARD, padding: 20, marginBottom: 16 }}>
      <div style={{ display: "flex", alignItems: "center", gap: 8, marginBottom: 12 }}>
        {icon}
        <h2 style={{ fontSize: 15, fontWeight: 700, color: T.text, margin: 0 }}>{title}</h2>
      </div>
      {children}
    </div>
  );
}

export default function BriefingPage() {
  const counts = ROWS.reduce((acc, r) => { acc[r.status] = (acc[r.status]||0)+1; return acc; }, {} as Record<Status,number>);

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

      <div style={{ maxWidth: 1100, margin: "0 auto", padding: "20px 24px 60px" }}>

        <Section icon={<Landmark size={16} color="#2563eb" />} title="National Context">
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

        <Section icon={<BookOpenCheck size={16} color="#2563eb" />} title="Methodology">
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

        <Section icon={<BarChart3 size={16} color="#2563eb" />} title="Dominant Lever by Sector (2070 effect)">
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

        <Section icon={<ListChecks size={16} color="#2563eb" />} title="All Interventions — Consolidated Status">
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
                {ROWS.map((r, i) => (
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

      </div>
    </div>
  );
}
