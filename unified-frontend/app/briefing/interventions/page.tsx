"use client";

import Link from "next/link";
import { useState } from "react";
import { ListChecks, ExternalLink, Zap, X, FlaskConical, AlertTriangle, ScatterChartIcon } from "lucide-react";
import { BriefingShell, Section, SourceChip, T, CARD, SECTOR_COLORS } from "../briefing-shell";
import {
  ScatterChart, Scatter, XAxis, YAxis, ZAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell as RCell,
} from "recharts";
import {
  INTERVENTIONS, STATUS_LABEL, STATUS_COLOR, TYPE_COLOR,
  type InterventionStatus as Status,
} from "@/lib/intervention-registry";
import {
  INTEGRATED_SCENARIO, INTEGRATED_SCENARIO_SUMMARY, PROPOSED_VARIANT_FAMILIES,
} from "@/lib/scenario-builder";

const SECTORS = ["Steel", "Cement", "Aluminium", "Fertiliser", "Textile"];

export default function InterventionsExplorerPage() {
  const [sectorFilter, setSectorFilter] = useState<string | null>(null);
  const [statusFilter, setStatusFilter] = useState<Status | null>(null);
  const [typeFilter, setTypeFilter] = useState<string | null>(null);
  const [opened, setOpened] = useState<string | null>(null);

  const filtered = INTERVENTIONS.filter(i => {
    if (sectorFilter && i.sector !== sectorFilter) return false;
    if (statusFilter && i.status !== statusFilter) return false;
    if (typeFilter && i.type !== typeFilter) return false;
    return true;
  });

  return (
    <BriefingShell
      title="Interventions Explorer"
      subtitle="All 25 candidate interventions across 5 sectors (5 per sector) — mechanism, evidence, sources, result, and live link to the Lab (where available)."
    >
      <Section id="filters" icon={<ListChecks size={16} color={T.accent} />} title="Browse & filter" subtitle={`${filtered.length} of ${INTERVENTIONS.length} shown`}>
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginBottom: 12 }}>
          <div>
            <p style={{ fontSize: 9, fontWeight: 700, letterSpacing: "0.1em", textTransform: "uppercase", color: T.dim, margin: "0 0 4px" }}>Sector</p>
            <div style={{ display: "flex", gap: 4, flexWrap: "wrap" }}>
              <button onClick={() => setSectorFilter(null)} style={chipStyle(!sectorFilter, T.accent)}>All</button>
              {SECTORS.map(s => (
                <button key={s} onClick={() => setSectorFilter(s)}
                  style={chipStyle(sectorFilter === s, SECTOR_COLORS[s.toLowerCase()])}>
                  {s}
                </button>
              ))}
            </div>
          </div>
          <div>
            <p style={{ fontSize: 9, fontWeight: 700, letterSpacing: "0.1em", textTransform: "uppercase", color: T.dim, margin: "0 0 4px" }}>Status</p>
            <div style={{ display: "flex", gap: 4, flexWrap: "wrap" }}>
              <button onClick={() => setStatusFilter(null)} style={chipStyle(!statusFilter, T.accent)}>All</button>
              {(Object.keys(STATUS_LABEL) as Status[]).map(s => (
                <button key={s} onClick={() => setStatusFilter(s)} style={chipStyle(statusFilter === s, STATUS_COLOR[s])}>
                  {STATUS_LABEL[s]}
                </button>
              ))}
            </div>
          </div>
          <div>
            <p style={{ fontSize: 9, fontWeight: 700, letterSpacing: "0.1em", textTransform: "uppercase", color: T.dim, margin: "0 0 4px" }}>Lever type</p>
            <div style={{ display: "flex", gap: 4, flexWrap: "wrap" }}>
              <button onClick={() => setTypeFilter(null)} style={chipStyle(!typeFilter, T.accent)}>All</button>
              {Object.entries(TYPE_COLOR).map(([t, c]) => (
                <button key={t} onClick={() => setTypeFilter(t)} style={chipStyle(typeFilter === t, c)}>
                  {t}
                </button>
              ))}
            </div>
          </div>
        </div>

        <div style={{ display: "flex", flexDirection: "column", gap: 10 }}>
          {filtered.map(iv => {
            const key = `${iv.sector}-${iv.id}`;
            const open = opened === key;
            return (
              <div key={key} style={{ ...CARD, padding: 0, overflow: "hidden" }}>
                <button onClick={() => setOpened(open ? null : key)}
                  style={{
                    width: "100%", padding: "12px 16px", textAlign: "left", background: T.card, border: "none",
                    cursor: "pointer", display: "flex", alignItems: "center", gap: 10,
                  }}>
                  <span style={{ width: 4, height: 32, borderRadius: 2, background: SECTOR_COLORS[iv.sector.toLowerCase()] }} />
                  <div style={{ flex: 1 }}>
                    <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
                      <code style={{ fontSize: 10.5, color: T.dim, fontWeight: 600 }}>{iv.sector} · {iv.id}</code>
                      <b style={{ fontSize: 13, color: T.text }}>{iv.name}</b>
                    </div>
                  </div>
                  <span style={{ fontSize: 10, fontWeight: 700, padding: "2px 7px", background: `${TYPE_COLOR[iv.type]}18`, color: TYPE_COLOR[iv.type], borderRadius: 4 }}>
                    {iv.type}
                  </span>
                  <span style={{ fontSize: 10, fontWeight: 700, padding: "2px 7px", background: `${STATUS_COLOR[iv.status]}18`, color: STATUS_COLOR[iv.status], borderRadius: 4 }}>
                    {STATUS_LABEL[iv.status]}
                  </span>
                  <span style={{ fontSize: 16, color: T.dim, transform: open ? "rotate(90deg)" : "rotate(0)", transition: "transform 150ms" }}>›</span>
                </button>
                {open && (
                  <div style={{ padding: "0 16px 16px 30px", borderTop: `1px solid ${T.border}`, paddingTop: 12, background: T.bg }}>
                    <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.6, margin: "0 0 10px" }}>
                      <b>Mechanism:</b> {iv.mechanism}
                    </p>
                    <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.6, margin: "0 0 10px" }}>
                      <b>Evidence:</b> {iv.evidence} <span style={{ marginLeft: 4 }}>{iv.sources.map(r => <SourceChip key={r} id={r} />)}</span>
                    </p>
                    {iv.result && (
                      <div style={{ padding: "8px 12px", background: T.card, borderLeft: `3px solid ${STATUS_COLOR[iv.status]}`, borderRadius: 4, marginBottom: 8 }}>
                        <p style={{ fontSize: 12, color: T.sub, lineHeight: 1.6, margin: 0 }}>
                          <b>Result:</b> {iv.result}
                        </p>
                      </div>
                    )}
                    {iv.labHook && (
                      <Link href={`/${iv.labHook}/lab`}
                        style={{ display: "inline-flex", alignItems: "center", gap: 6, fontSize: 12, color: T.accent, textDecoration: "none", fontWeight: 600, marginTop: 4 }}>
                        <Zap size={12} /> Try this in the live {iv.sector} Lab
                        <ExternalLink size={10} />
                      </Link>
                    )}
                  </div>
                )}
              </div>
            );
          })}
        </div>
      </Section>

      <Section id="comparison-dashboard" icon={<ScatterChartIcon size={16} color={T.accent} />} title="Intervention comparison dashboard"
        subtitle="Every intervention with a comparable 2070 effect, plotted against its implementation maturity — reveals which levers are both well-evidenced and impactful, vs weakly evidenced or weak in effect.">
        <ResponsiveContainer width="100%" height={300}>
          <ScatterChart margin={{ top: 10, right: 20, bottom: 10, left: 0 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.06)" />
            <XAxis type="number" dataKey="maturity" name="Implementation status" domain={[-0.5, 3.5]}
              ticks={[0, 1, 2, 3]} tickFormatter={(v) => ["Excluded", "Blocked", "Documented", "Implemented"][v] ?? ""}
              tick={{ fontSize: 10, fill: T.dim }} />
            <YAxis type="number" dataKey="effect" name="2070 effect" unit="%" tick={{ fontSize: 11, fill: T.dim }}
              label={{ value: "2070 CO₂ effect (%)", angle: -90, position: "insideLeft", style: { fontSize: 10, fill: T.dim } }} />
            <ZAxis range={[60, 60]} />
            <Tooltip cursor={{ strokeDasharray: "3 3" }}
              content={({ payload }) => {
                if (!payload || !payload[0]) return null;
                const d = payload[0].payload as { label: string; sector: string; effect: number };
                return (
                  <div style={{ background: "#fff", border: `1px solid ${T.border}`, padding: "6px 10px", fontSize: 11 }}>
                    <b>{d.sector} · {d.label}</b><br/>2070 effect: {d.effect}%
                  </div>
                );
              }} />
            {SECTORS.map(sector => {
              const maturityOf = { screened: 0, blocked: 1, paper: 2, live: 3 } as Record<string, number>;
              const data = INTERVENTIONS
                .filter(i => i.sector === sector && i.effect2070 !== null)
                .map(i => ({ maturity: maturityOf[i.status], effect: i.effect2070, label: i.name, sector: i.sector }));
              return <Scatter key={sector} data={data} fill={SECTOR_COLORS[sector.toLowerCase()]} name={sector} />;
            })}
          </ScatterChart>
        </ResponsiveContainer>
        <p style={{ fontSize: 11.5, color: T.muted, lineHeight: 1.6, margin: "8px 0 0" }}>
          Excludes the 4 candidates with no comparable 2070 figure (infeasible or structurally not-yet-implementable
          cases — see the explorer above for those). Fertiliser&apos;s +341.5% point (a carbon-price-removal
          sensitivity, not an additive lever) is the clear outlier on the effect axis; excluding it, most
          implemented levers cluster between -75% and +15%.
        </p>
      </Section>

      {/* Module J: Proposed Integrated Transition Scenario — the original contribution */}
      <Section id="integrated-scenario" icon={<FlaskConical size={16} color={T.accent} />} title="Proposed Integrated Transition Scenario"
        subtitle="Combining each sector's live interventions and re-solving through the real optimisation framework — not adding up individual percentages.">
        <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.7, margin: "0 0 14px" }}>{INTEGRATED_SCENARIO_SUMMARY}</p>
        <div style={{ overflowX: "auto" }}>
          <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 12 }}>
            <thead>
              <tr style={{ borderBottom: `1px solid ${T.border}` }}>
                {["Sector", "Combined overrides", "RUN-0 2070", "Combined 2070", "Combined %", "Naive sum %"].map(h => (
                  <th key={h} style={{ textAlign: "left", padding: "6px 8px", color: T.dim, fontWeight: 700, fontSize: 10, textTransform: "uppercase", letterSpacing: "0.04em" }}>{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {INTEGRATED_SCENARIO.map(row => (
                <tr key={row.sector} style={{ borderBottom: `1px solid ${T.border}` }}>
                  <td style={{ padding: "8px", fontWeight: 600, color: SECTOR_COLORS[row.sector.toLowerCase()], verticalAlign: "top" }}>{row.sector}</td>
                  <td style={{ padding: "8px", color: T.muted, maxWidth: 280, verticalAlign: "top" }}>{row.combinedOverrides}</td>
                  <td style={{ padding: "8px", color: T.sub, verticalAlign: "top" }}>{row.run0_2070} Mt</td>
                  <td style={{ padding: "8px", color: T.sub, verticalAlign: "top" }}>{row.combined_2070 !== null ? `${row.combined_2070} Mt` : "N/A"}</td>
                  <td style={{ padding: "8px", fontWeight: 700, color: row.combined_pct === null ? T.dim : row.combined_pct < 0 ? "#16a34a" : "#dc2626", verticalAlign: "top" }}>
                    {row.combined_pct !== null ? `${row.combined_pct}%` : "—"}
                  </td>
                  <td style={{ padding: "8px", color: T.dim, verticalAlign: "top" }}>
                    {row.naiveSum_pct !== null ? `${row.naiveSum_pct}%` : "—"}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 10, marginTop: 16 }}>
          {INTEGRATED_SCENARIO.map(row => (
            <div key={row.sector} style={{ ...CARD, padding: 12, borderLeft: `3px solid ${row.status === "run" ? SECTOR_COLORS[row.sector.toLowerCase()] : T.dim}` }}>
              <p style={{ fontSize: 12, fontWeight: 700, color: T.text, margin: "0 0 4px" }}>
                {row.sector} {row.status === "not-applicable" && <span style={{ color: "#b45309", fontWeight: 600 }}>— not applicable</span>}
              </p>
              <p style={{ fontSize: 12, color: T.sub, lineHeight: 1.6, margin: 0 }}>{row.interactionNote}</p>
            </div>
          ))}
        </div>
      </Section>

      {/* Further experimental designs proposed by this research */}
      <Section id="proposed-variants" icon={<AlertTriangle size={16} color="#b45309" />} title="Proposed experimental designs for further research"
        subtitle="These are candidate scenario families identified by this research as methodologically defensible extensions, presented as a proposed design, not as executed results.">
        <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
          {PROPOSED_VARIANT_FAMILIES.map(v => (
            <div key={v.name} style={{ ...CARD, padding: 10 }}>
              <p style={{ fontSize: 12, fontWeight: 700, color: T.text, margin: "0 0 3px" }}>{v.name}</p>
              <p style={{ fontSize: 11.5, color: T.muted, lineHeight: 1.5, margin: 0 }}>{v.description}</p>
            </div>
          ))}
        </div>
      </Section>
    </BriefingShell>
  );
}

function chipStyle(active: boolean, color: string): React.CSSProperties {
  return {
    padding: "4px 11px", borderRadius: 6, fontSize: 11, fontWeight: 600, cursor: "pointer",
    border: `1px solid ${active ? color + "55" : T.border}`,
    background: active ? color + "12" : T.bg,
    color: active ? color : T.muted,
  };
}
