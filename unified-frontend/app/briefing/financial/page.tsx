"use client";

import { Landmark, TrendingUp, AlertTriangle, Globe } from "lucide-react";
import { BriefingShell, Section, Stat, SourceChip, T, CARD, SECTOR_COLORS } from "../briefing-shell";
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend, Cell,
} from "recharts";
import {
  NATIONAL_INVESTMENT_BY_SECTOR, NATIONAL_FINANCING_NOTES,
  SECTOR_INVESTMENT, SECTOR_INVESTMENT_TOTAL_CPS_TN, SECTOR_INVESTMENT_TOTAL_NZS_TN,
  TOP_DOWN_VS_BOTTOM_UP_NOTE, IMPLIED_COST_PER_TONNE, IMPLIED_COST_METHOD_NOTE,
} from "@/lib/financial-data";

export default function FinancialPage() {
  const chartData = NATIONAL_INVESTMENT_BY_SECTOR.map(f => ({
    name: f.label, CPS: f.cps_usd_trillion, NZS: f.nzs_usd_trillion,
  }));
  const sectorChartData = SECTOR_INVESTMENT.map(s => ({
    name: s.sector, CPS: +(s.cps_usd_million / 1000).toFixed(1), NZS: +(s.nzs_usd_million / 1000).toFixed(1),
  }));

  return (
    <BriefingShell
      title="Financial Assessment"
      subtitle="What India's net-zero industrial transition costs — at the national level and for the 5 sectors this project models."
    >
      <Section id="overview" icon={<Landmark size={16} color={T.accent} />} title="The scale of the financing question">
        <p style={{ fontSize: 13.5, color: T.sub, lineHeight: 1.7, margin: "0 0 10px" }}>
          {NATIONAL_FINANCING_NOTES.globalContext}
        </p>
        <p style={{ fontSize: 13.5, color: T.sub, lineHeight: 1.7, margin: 0 }}>
          {NATIONAL_FINANCING_NOTES.indiaGapEstimate1}
        </p>
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginTop: 12 }}>
          <Stat label="Current annual climate-finance flows (2024)" value="USD 135bn" />
          <Stat label="...of which clean energy" value="USD 70-80bn" />
          <Stat label="Required annual flows (one estimate)" value="USD 300-450bn" color={T.accent} />
        </div>
        <p style={{ fontSize: 10.5, color: T.dim, marginTop: 8 }}>
          <SourceChip id="REF-001" label="NITI Vol.1, Ch.6, p.114" />
        </p>
      </Section>

      <Section id="national-sector" icon={<Globe size={16} color={T.accent} />} title="National investment requirement by sector"
        subtitle="NITI Aayog's own top-down estimate: cumulative investment needed for Net Zero by 2070, CPS vs NZS (USD trillion).">
        <ResponsiveContainer width="100%" height={260}>
          <BarChart data={chartData.filter(d => d.name !== "Total (all 3 sectors)")} margin={{ top: 4, right: 20, left: 8, bottom: 4 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.06)" />
            <XAxis dataKey="name" tick={{ fontSize: 11, fill: T.dim }} />
            <YAxis tick={{ fontSize: 11, fill: T.dim }} label={{ value: "USD trillion (cumulative to 2070)", angle: -90, position: "insideLeft", style: { fontSize: 10, fill: T.dim } }} />
            <Tooltip contentStyle={{ background: "#fff", border: `1px solid ${T.border}`, borderRadius: 6, fontSize: 12 }} />
            <Legend wrapperStyle={{ fontSize: 11 }} />
            <Bar dataKey="CPS" fill="#a8ada5" radius={[4, 4, 0, 0]} />
            <Bar dataKey="NZS" fill={T.accent} radius={[4, 4, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginTop: 10 }}>
          <Stat label="Industry (incl. captive) — CPS" value="USD 3.42tn" />
          <Stat label="Industry (incl. captive) — NZS" value="USD 6.11tn" color={T.accent} />
          <Stat label="Industry incremental need" value="USD 2.69tn" color="#dc2626" />
        </div>
        <p style={{ fontSize: 11.5, color: T.muted, lineHeight: 1.6, marginTop: 10 }}>
          {NATIONAL_INVESTMENT_BY_SECTOR[2].quote}
        </p>
        <p style={{ fontSize: 11, color: T.dim, marginTop: 6 }}>{NATIONAL_FINANCING_NOTES.crossStudyCaveat}</p>
        <p style={{ fontSize: 10.5, color: T.dim, marginTop: 6 }}>
          <SourceChip id="REF-001" label="NITI Vol.1, Figure 6.2, p.116" />
        </p>
      </Section>

      <Section id="mobilisation" icon={<AlertTriangle size={16} color="#b45309" />} title="Can India actually mobilise this?">
        <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.7, margin: 0 }}>
          {NATIONAL_FINANCING_NOTES.mobilisationEstimate}
        </p>
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginTop: 12 }}>
          <Stat label="Total NZS investment needed by 2070" value="USD 22.7tn" />
          <Stat label="Credibly mobilisable (favourable scenario)" value="USD 16.2tn" color="#16a34a" />
          <Stat label="Residual financing gap" value="≈USD 6.5tn" color="#dc2626" />
        </div>
      </Section>

      <Section id="sector-investment" icon={<TrendingUp size={16} color={T.accent} />} title="This project's 5 sectors: model-computed investment"
        subtitle="Cumulative 2024-2070 investment implied by each sector's own live MILP/LP solve, summed year by year (USD billion).">
        <ResponsiveContainer width="100%" height={260}>
          <BarChart data={sectorChartData} margin={{ top: 4, right: 20, left: 8, bottom: 4 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.06)" />
            <XAxis dataKey="name" tick={{ fontSize: 11, fill: T.dim }} />
            <YAxis tick={{ fontSize: 11, fill: T.dim }} label={{ value: "USD billion", angle: -90, position: "insideLeft", style: { fontSize: 10, fill: T.dim } }} />
            <Tooltip contentStyle={{ background: "#fff", border: `1px solid ${T.border}`, borderRadius: 6, fontSize: 12 }} />
            <Legend wrapperStyle={{ fontSize: 11 }} />
            <Bar dataKey="CPS" radius={[4, 4, 0, 0]}>
              {sectorChartData.map((d, i) => <Cell key={i} fill="#a8ada5" />)}
            </Bar>
            <Bar dataKey="NZS" radius={[4, 4, 0, 0]}>
              {sectorChartData.map((d, i) => <Cell key={i} fill={SECTOR_COLORS[d.name.toLowerCase()] ?? T.accent} />)}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginTop: 10 }}>
          <Stat label="5-sector total — CPS" value={`USD ${SECTOR_INVESTMENT_TOTAL_CPS_TN.toFixed(2)}tn`} />
          <Stat label="5-sector total — NZS" value={`USD ${SECTOR_INVESTMENT_TOTAL_NZS_TN.toFixed(2)}tn`} color={T.accent} />
        </div>
        <p style={{ fontSize: 11, color: T.dim, marginTop: 10, lineHeight: 1.6 }}>
          Computed by summing each sector&apos;s live model output (<code>total_investment</code> or <code>investment_by_route</code>)
          across every year 2024-2070 under the canonical &quot;niti&quot;-demand run. This is this project&apos;s own model
          output using the capex figures shown on the Technology Framework page — not an independent published estimate.
        </p>
      </Section>

      <Section id="reconciliation" icon={<AlertTriangle size={16} color="#b45309" />} title="Top-down vs bottom-up: an honest reconciliation">
        <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.7, margin: 0 }}>{TOP_DOWN_VS_BOTTOM_UP_NOTE}</p>
      </Section>

      <Section id="implied-cost" icon={<TrendingUp size={16} color={T.accent} />} title="Implied cost per tonne abated"
        subtitle="Computed directly from the live model: the cumulative whole-system cost change an intervention causes, divided by the cumulative CO₂ it avoids.">
        <p style={{ fontSize: 12, color: "#b45309", lineHeight: 1.6, margin: "0 0 12px" }}>{IMPLIED_COST_METHOD_NOTE}</p>
        <div style={{ overflowX: "auto" }}>
          <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 12 }}>
            <thead>
              <tr style={{ borderBottom: `1px solid ${T.border}` }}>
                {["Sector", "Intervention", "Δ Total cost (USD M)", "Δ CO₂ (cumulative Mt)", "Implied USD/t"].map(h => (
                  <th key={h} style={{ textAlign: "left", padding: "6px 8px", color: T.dim, fontWeight: 700, fontSize: 10, textTransform: "uppercase" }}>{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {IMPLIED_COST_PER_TONNE.map(c => (
                <tr key={c.sector} style={{ borderBottom: `1px solid ${T.border}` }}>
                  <td style={{ padding: "7px 8px", fontWeight: 600, color: SECTOR_COLORS[c.sector.toLowerCase()] }}>{c.sector}</td>
                  <td style={{ padding: "7px 8px", color: T.sub }}>{c.intervention}</td>
                  <td style={{ padding: "7px 8px", color: T.muted }}>{c.deltaCostUSDMillion.toLocaleString()}</td>
                  <td style={{ padding: "7px 8px", color: T.muted }}>{c.deltaCO2CumulativeMt.toLocaleString()}</td>
                  <td style={{ padding: "7px 8px", fontWeight: 700, color: c.impliedUSDPerTonne < 0 ? "#16a34a" : T.text }}>
                    {c.impliedUSDPerTonne < 0 ? "−" : ""}${Math.abs(c.impliedUSDPerTonne).toFixed(2)}/t
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 8, marginTop: 12 }}>
          {IMPLIED_COST_PER_TONNE.map(c => (
            <p key={c.sector} style={{ fontSize: 11.5, color: T.muted, lineHeight: 1.6, margin: 0 }}>
              <b style={{ color: T.sub }}>{c.sector}:</b> {c.comparisonNote}
            </p>
          ))}
        </div>
      </Section>
    </BriefingShell>
  );
}
