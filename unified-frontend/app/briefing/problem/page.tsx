"use client";

import { AlertCircle, TrendingUp, AlertTriangle, Globe, Zap, Flame } from "lucide-react";
import { BriefingShell, Section, Stat, SourceChip, T, CARD, SECTOR_COLORS } from "../briefing-shell";
import {
  AreaChart, Area, BarChart, Bar, LineChart, Line,
  XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend, Cell,
} from "recharts";
import {
  NATIONAL_FIGURES, SECTOR_TRANSITION_TABLE, SECTOR_TRANSITION_NOTE, NATIONAL_EVIDENCE_GAPS_NOTE,
  ENERGY_MIX_2070,
} from "@/lib/national-context";

const nf = (id: string) => NATIONAL_FIGURES.find(f => f.id === id)!;

// Production projections (Mt) from each sector's own paper §3.1 — real sourced figures
const PRODUCTION_RAMP = [
  { year: 2024, Steel: 144.3, Cement: 395,  Aluminium: 4.4,  Fertiliser: 17.3, Textile: 8.4  },
  { year: 2030, Steel: 255,   Cement: 550,  Aluminium: 9.0,  Fertiliser: 20.5, Textile: 14.0 },
  { year: 2050, Steel: 624,   Cement: 1550, Aluminium: 29.0, Fertiliser: 31.2, Textile: 53.0 },
  { year: 2070, Steel: 821,   Cement: 1900, Aluminium: 38.0, Fertiliser: 39.7, Textile: 61.0 },
];

// India vs world GDP growth rate (2015-2024) — NITI Vol.1 Fig 1.1
const GDP_GROWTH = [
  { country: "India",  rate: 6.3 },
  { country: "China",  rate: 5.9 },
  { country: "USA",    rate: 2.1 },
  { country: "EU",     rate: 1.0 },
  { country: "Japan",  rate: 0.4 },
];

// India's sector GVA split (2021) — NITI Vol.4 §Landscape, MoSPI 2025
const GVA_SPLIT = [
  { name: "Manufacturing",     value: 56.2 },
  { name: "Construction",      value: 27.3 },
  { name: "Utilities",         value: 10.0 },
  { name: "Mining & quarrying", value: 6.5 },
];

export default function ProblemPage() {
  return (
    <BriefingShell
      title="The Problem"
      subtitle="Why decarbonising India's industry is a dual challenge — demand ramp vs 2070 net-zero commitment."
    >
      {/* Opening thesis */}
      <Section id="dual" icon={<AlertCircle size={16} color={T.accent} />} title="The dual challenge">
        <p style={{ fontSize: 13.5, color: T.sub, lineHeight: 1.7, margin: "0 0 12px" }}>
          India faces two commitments that pull in opposite directions. On one side: become a developed economy
          (<b>Viksit Bharat 2047</b>) requiring sustained <b>~7% real GDP growth</b> over the next 25 years
          <SourceChip id="REF-001" label="NITI Vol.1" />, with industry currently contributing <b>27% of Gross
          Value Added</b> and <b>24% of workforce</b> <SourceChip id="REF-004" label="NITI Vol.4" />. On the
          other side: a <b>2070 net-zero commitment</b> and a <b>45% reduction in GDP emissions intensity by 2030</b>
          (from 2005 level) under the updated Nationally Determined Contribution.
        </p>
        <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.7, margin: 0 }}>
          India&apos;s industrial sector alone accounted for <b>~24% of national GHG emissions in 2020</b> (MoEFCC,
          2024). Steel, cement, aluminium, fertiliser and textile together dominate that share. These five
          sectors face a <b>3× to 10× production increase by 2070</b>, so the question is not whether to
          decarbonise — it&apos;s how to grow this fast without the emissions scaling proportionally.
        </p>
      </Section>

      {/* Hero numbers */}
      <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginBottom: 16 }}>
        <Stat label="Industrial emissions share" value="~24%" unit="of national GHG (2020)" />
        <Stat label="Industry GVA share" value="27%" unit="(2021)" />
        <Stat label="GDP growth target" value={nf("NF-01").value} unit="through 2047" />
        <Stat label="NDC target" value="−45%" unit="GDP emissions intensity by 2030" />
        <Stat label="Net zero commitment" value="2070" />
      </div>

      {/* Why these 5 sectors — the direct sourced justification */}
      <Section id="why-industry" icon={<Flame size={16} color={T.accent} />} title="Why industry, and why now"
        subtitle="The direct justification for studying these 5 sectors, read from NITI Vol.1 itself.">
        <p style={{ fontSize: 13.5, color: T.sub, lineHeight: 1.7, margin: "0 0 10px" }}>
          <b>&quot;{nf("NF-07").quote}&quot;</b>
        </p>
        <p style={{ fontSize: 12, color: T.dim, margin: 0 }}>
          — NITI Aayog Vol.1, p.{nf("NF-07").page} <SourceChip id="REF-001" label="NITI Vol.1" />
        </p>
        <p style={{ fontSize: 12.5, color: T.muted, lineHeight: 1.6, margin: "10px 0 0" }}>
          {nf("NF-07").note}
        </p>
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginTop: 12 }}>
          <Stat label="Industry's share of final energy demand, 2025" value="53%" />
          <Stat label="Industry's share, 2070" value="63-67%" color={T.accent} />
          <Stat label="Fuel consumption growth, CPS" value="&gt;3×" />
          <Stat label="Fuel consumption growth, NZS" value="&gt;2.5×" />
        </div>
      </Section>

      {/* National workforce/GVA breakdown — PLFS 2023-24 via Vol.1 */}
      <Section id="workforce" icon={<Globe size={16} color={T.accent} />} title="India's economic structure (PLFS 2023-24)"
        subtitle="Read directly from NITI Vol.1, p.6 — a more precise breakdown than the 'industry' aggregate used in the stat above.">
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginBottom: 8 }}>
          <Stat label="Agriculture" value="46% workforce" unit="14.7% of GVA" />
          <Stat label="Manufacturing" value="~18% of GVA" unit="vs China ~25%, Vietnam ~24%" />
          <Stat label="Services" value="55% of GVA" unit="30% workforce" />
        </div>
        <p style={{ fontSize: 11.5, color: T.dim, lineHeight: 1.6, margin: 0 }}>
          Note: &quot;manufacturing&quot; (~18% GVA) here is narrower than the &quot;industry&quot; aggregate
          (manufacturing + construction + utilities + mining) used in the 27% GVA / 24% workforce stat above —
          the two are not directly comparable, and the 27%/24% figure&apos;s exact source location within NITI
          Vol.4 remains unverified (see Research Gaps below).
          <SourceChip id="REF-001" label="NITI Vol.1, p.6" />
        </p>
      </Section>

      {/* Demand ramp chart */}
      <Section id="ramp" icon={<TrendingUp size={16} color={T.accent} />} title="Demand ramp 2024 → 2070"
        subtitle="Each sector's NITI Vol.4-anchored production trajectory. Cement nearly 5× by 2070, aluminium 8.6×, textile 7.3×. Hard to abate while the physical output must still rise.">
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={PRODUCTION_RAMP}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.06)" />
            <XAxis dataKey="year" tick={{ fontSize: 11, fill: T.dim }} />
            <YAxis tick={{ fontSize: 11, fill: T.dim }} label={{ value: "Mt / Mt NH₃ / Mt fibre", angle: -90, position: "insideLeft", style: { fontSize: 10, fill: T.dim } }} />
            <Tooltip contentStyle={{ background: "#fff", border: `1px solid ${T.border}`, borderRadius: 6, fontSize: 12 }} />
            <Legend wrapperStyle={{ fontSize: 11, color: T.muted }} />
            <Line type="monotone" dataKey="Steel"      stroke={SECTOR_COLORS.steel}      strokeWidth={2} dot={{ r: 3 }} />
            <Line type="monotone" dataKey="Cement"     stroke={SECTOR_COLORS.cement}     strokeWidth={2} dot={{ r: 3 }} />
            <Line type="monotone" dataKey="Aluminium"  stroke={SECTOR_COLORS.aluminium}  strokeWidth={2} dot={{ r: 3 }} />
            <Line type="monotone" dataKey="Fertiliser" stroke={SECTOR_COLORS.fertiliser} strokeWidth={2} dot={{ r: 3 }} />
            <Line type="monotone" dataKey="Textile"    stroke={SECTOR_COLORS.textile}    strokeWidth={2} dot={{ r: 3 }} />
          </LineChart>
        </ResponsiveContainer>
        <p style={{ fontSize: 11, color: T.dim, marginTop: 8 }}>
          Source: each sector paper §3.1 baseline, calibrated to NITI Aayog Vol.4
          <SourceChip id="REF-004" />.
        </p>
      </Section>

      {/* GDP context chart */}
      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16, marginBottom: 16 }}>
        <Section icon={<Globe size={16} color={T.accent} />} title="India's growth leads the pack"
          subtitle="Real GDP growth rate average, 2015–2024. India outpaces every other major economy.">
          <ResponsiveContainer width="100%" height={220}>
            <BarChart data={GDP_GROWTH} layout="vertical" margin={{ top: 4, right: 30, left: 8, bottom: 4 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.06)" horizontal={false} />
              <XAxis type="number" tick={{ fontSize: 11, fill: T.dim }} unit="%" />
              <YAxis type="category" dataKey="country" width={60} tick={{ fontSize: 12, fill: T.sub }} />
              <Tooltip contentStyle={{ background: "#fff", border: `1px solid ${T.border}`, borderRadius: 6, fontSize: 12 }} />
              <Bar dataKey="rate" fill={T.accent} radius={[0, 4, 4, 0]}>
                {GDP_GROWTH.map((_d, i) => (
                  <Cell key={i} fill={i === 0 ? "#16a34a" : T.accent} />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
          <p style={{ fontSize: 10.5, color: T.dim, marginTop: 6 }}>
            <SourceChip id="REF-001" label="NITI Vol.1 Fig 1.1" /> World Bank 2024
          </p>
        </Section>

        <Section icon={<AlertTriangle size={16} color={T.accent} />} title="What 'industrial sector' means"
          subtitle="The 27% GVA stat includes everything in the industry bucket — not just the 5 modelled sectors.">
          <ResponsiveContainer width="100%" height={220}>
            <BarChart data={GVA_SPLIT}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.06)" />
              <XAxis dataKey="name" tick={{ fontSize: 10, fill: T.dim }} angle={-20} textAnchor="end" height={60} />
              <YAxis tick={{ fontSize: 11, fill: T.dim }} unit="%" />
              <Tooltip contentStyle={{ background: "#fff", border: `1px solid ${T.border}`, borderRadius: 6, fontSize: 12 }} />
              <Bar dataKey="value" fill={T.accent} radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
          <p style={{ fontSize: 10.5, color: T.dim, marginTop: 6 }}>
            Share of industrial GVA (2021). <SourceChip id="REF-004" label="NITI Vol.4" /> MoSPI 2025
          </p>
        </Section>
      </div>

      {/* National CPS vs NZS divergence */}
      <Section id="national-transition" icon={<Zap size={16} color={T.accent} />} title="The national transition gap: CPS vs NZS"
        subtitle="How dramatically India's own national scenarios diverge by 2070 — the scale this project's 5-sector modelling sits inside.">
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginBottom: 10 }}>
          <Stat label="Final energy demand, 2070" value="1,811 Mtoe" unit="CPS" />
          <Stat label="Final energy demand, 2070" value="1,465 Mtoe" unit="NZS" color="#16a34a" />
          <Stat label="Electricity share of final energy, 2070" value="40%" unit="CPS" />
          <Stat label="Electricity share of final energy, 2070" value="60%" unit="NZS" color="#16a34a" />
        </div>
        <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.7, margin: "0 0 12px" }}>
          By 2070, CPS still runs on <b>30% coal, 16% oil, 8% gas, 32% renewables</b> in the primary energy mix.
          NZS reaches <b>3% coal, 7% oil, 4% gas, 63% renewables</b> — a near-complete reversal of the fossil/
          renewable split in the same 47-year horizon. {nf("NF-11").quote}
        </p>
        <ResponsiveContainer width="100%" height={160}>
          <BarChart data={ENERGY_MIX_2070} layout="vertical" margin={{ top: 4, right: 20, left: 8, bottom: 4 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.06)" horizontal={false} />
            <XAxis type="number" domain={[0, 100]} tick={{ fontSize: 11, fill: T.dim }} unit="%" />
            <YAxis type="category" dataKey="scenario" width={50} tick={{ fontSize: 12, fill: T.sub, fontWeight: 700 }} />
            <Tooltip contentStyle={{ background: "#fff", border: `1px solid ${T.border}`, borderRadius: 6, fontSize: 12 }} />
            <Legend wrapperStyle={{ fontSize: 11 }} />
            <Bar dataKey="coal" stackId="mix" fill="#374151" name="Coal" />
            <Bar dataKey="oil" stackId="mix" fill="#b45309" name="Oil" />
            <Bar dataKey="gas" stackId="mix" fill="#ea580c" name="Gas" />
            <Bar dataKey="renewables" stackId="mix" fill="#16a34a" name="Renewables" />
            <Bar dataKey="other" stackId="mix" fill="#cbd5e1" name="Other (nuclear, bioenergy — not separately sourced)" />
          </BarChart>
        </ResponsiveContainer>
        <p style={{ fontSize: 11, color: T.dim, margin: "8px 0 0" }}>
          <SourceChip id="REF-001" label="NITI Vol.1, Figures 4.1, 4.3, 4.5" /> — &quot;Other&quot; is the residual to
          100%; the source names nuclear and bioenergy as separate categories but this extraction did not yield
          their individual 2070 percentages, so they are shown honestly as an unlabelled residual rather than invented.
        </p>
      </Section>

      {/* 5-sector CPS vs NZS comparison table */}
      <Section id="sector-transition-table" icon={<TrendingUp size={16} color={T.accent} />} title="This project's 5 sectors: CPS vs NZS at 2070"
        subtitle="This project's own model output (not an independent NITI Vol.4 scenario result — see note below).">
        <div style={{ overflowX: "auto" }}>
          <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 12.5 }}>
            <thead>
              <tr style={{ borderBottom: `1px solid ${T.border}` }}>
                {["Sector", "2070 demand", "2070 CO₂ (CPS)", "2070 CO₂ (NZS)", "Reduction"].map(h => (
                  <th key={h} style={{ textAlign: "left", padding: "6px 10px", color: T.dim, fontWeight: 700, fontSize: 10.5, textTransform: "uppercase", letterSpacing: "0.05em" }}>{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {SECTOR_TRANSITION_TABLE.map(row => (
                <tr key={row.sector} style={{ borderBottom: `1px solid ${T.border}` }}>
                  <td style={{ padding: "7px 10px", fontWeight: 600, color: SECTOR_COLORS[row.sector.toLowerCase()] }}>{row.sector}</td>
                  <td style={{ padding: "7px 10px", color: T.sub }}>{row.demand2070}</td>
                  <td style={{ padding: "7px 10px", color: T.sub }}>{row.co2_2070_cps}</td>
                  <td style={{ padding: "7px 10px", color: T.sub }}>{row.co2_2070_nzs}</td>
                  <td style={{ padding: "7px 10px", fontWeight: 700, color: "#16a34a" }}>{row.reduction}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p style={{ fontSize: 11.5, color: T.dim, lineHeight: 1.6, margin: "10px 0 0" }}>{SECTOR_TRANSITION_NOTE}</p>
      </Section>

      {/* Research gaps — surfaced for the first time, previously only counted */}
      <Section id="research-gaps" icon={<AlertTriangle size={16} color="#b45309" />} title="Research gaps: where NITI's own volumes disagree">
        <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.7, margin: 0 }}>{NATIONAL_EVIDENCE_GAPS_NOTE}</p>
      </Section>

      {/* Honest scope note */}
      <Section id="scope" icon={<AlertCircle size={16} color="#b45309" />} title="Honest scope note">
        <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.7, margin: 0 }}>
          This project does not have a sourced figure for what share of that 24% national-industrial-emissions
          share the 5 modelled sectors specifically represent. Steel, cement, aluminium, fertiliser and textile
          are well-known emission-intensive subsectors, but that precise decomposition is not independently
          computed here — rather than invent a number, this limitation is stated openly. See{" "}
          <a href="/briefing/sources" style={{ color: T.accent }}>Sources</a> for everything that <i>is</i>{" "}
          backed by a traceable citation.
        </p>
      </Section>
    </BriefingShell>
  );
}
