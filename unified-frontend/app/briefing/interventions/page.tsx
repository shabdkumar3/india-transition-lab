"use client";

import Link from "next/link";
import { useState } from "react";
import { ListChecks, ExternalLink, Zap, X } from "lucide-react";
import { BriefingShell, Section, SourceChip, T, CARD, SECTOR_COLORS } from "../briefing-shell";
import {
  INTERVENTIONS, STATUS_LABEL, STATUS_COLOR, TYPE_COLOR,
  type InterventionStatus as Status,
} from "@/lib/intervention-registry";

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
