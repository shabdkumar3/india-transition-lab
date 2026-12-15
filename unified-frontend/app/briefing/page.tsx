"use client";

import Link from "next/link";
import { useState } from "react";
import {
  Home, AlertCircle, Library, BookOpenCheck, Workflow, Cpu, Zap, ListChecks,
  Lightbulb, Factory, GraduationCap, ArrowRight, Loader2, Target,
} from "lucide-react";
import { BriefingShell, Section, Stat, T, CARD, SECTOR_COLORS } from "./briefing-shell";
import { SECTORS, SECTOR_LIST } from "@/lib/sectors";
import { runScenario, type RunResult } from "@/lib/api";
import { EXTERNAL_SOURCES, DATA_POINTS, GAPS } from "@/lib/briefing-data";
import { SECTOR_REFERENCES } from "@/lib/sector-references";
import { statusCounts, TOTAL_INTERVENTIONS } from "@/lib/intervention-registry";
import {
  RESEARCH_TITLE, RESEARCH_SUBTITLE, RESEARCH_QUESTION, RESEARCH_OBJECTIVES,
  RESEARCH_SCOPE_IN, RESEARCH_SCOPE_OUT, ORIGINAL_CONTRIBUTION,
} from "@/lib/research-overview";

const CARD_HOVER: React.CSSProperties = {
  ...CARD, padding: 18, textDecoration: "none", color: T.text,
  display: "block", transition: "transform 150ms, box-shadow 150ms",
};

const PAGES_FEATURED = [
  { href: "/briefing/problem",       Icon: AlertCircle,  title: "The Problem",       desc: "Why decarbonising India's industry is a dual challenge — demand growth vs 2070 net-zero commitment." },
  { href: "/briefing/sources",       Icon: Library,      title: "Sources",           desc: `${EXTERNAL_SOURCES.length} cited reports from NITI, IEA, CEEW, IAI, MoS, World Bank, GEI/Aii, with category and sector breakdown.` },
  { href: "/briefing/methodology",   Icon: BookOpenCheck, title: "Methodology",      desc: "7-step research framework: Sources → National context → Baseline → Gaps → Lever split → Model → Triangulate." },
  { href: "/briefing/framework",     Icon: Workflow,     title: "Tech Framework",    desc: "Routes + TRL for 5 sectors. Steel's 6-route MILP, cement's 5, aluminium's 5, fertiliser's 5, textile's 6." },
  { href: "/briefing/results",       Icon: Zap,          title: "Live Results",      desc: "Click a sector × scenario to execute the live MILP/LP solver and see the result render in real time." },
  { href: "/briefing/interventions", Icon: ListChecks,   title: "Interventions",     desc: "All 25 candidate interventions across 5 sectors with implemented/documented/blocked status and per-intervention deep cards." },
  { href: "/briefing/findings",      Icon: Lightbulb,    title: "Findings & Policy", desc: "Dominant lever per sector + cross-cutting patterns + policy recommendations by lever type." },
  { href: "/briefing/sector/steel",  Icon: Factory,      title: "Sector Dossiers",   desc: "Deep per-sector pages: profile, sources used, 5 interventions, strongest result, link to Lab." },
  { href: "/briefing/glossary",      Icon: GraduationCap, title: "Glossary",         desc: "CCTS, CCUS, CPS/NZS, MILP, PLI, NGHM, RUN-0, SEC, DRI — defined with real sourced context." },
];

export default function BriefingHomePage() {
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
    } finally { setLiveRunning(false); }
  }

  const totalRefs = Object.values(SECTOR_REFERENCES).reduce((n, l) => n + l.length, 0);
  const sectors = Array.from(new Set(DATA_POINTS.map(d => d.sector))).filter(s => s && s !== "Cross-sector");

  return (
    <BriefingShell
      title="Project Briefing"
      subtitle="Complete package — national context, sources, methodology, framework, live results, interventions, findings, per-sector dossiers, glossary."
    >
      {/* Hero stats */}
      <div style={{ ...CARD, padding: 22, marginBottom: 16 }}>
        <p style={{ fontSize: 10, fontWeight: 700, letterSpacing: "0.12em", textTransform: "uppercase", color: T.dim, margin: "0 0 4px" }}>
          India Transition Lab · NITI Aayog Internship Project
        </p>
        <h1 style={{ fontSize: 24, fontWeight: 800, color: T.text, margin: "0 0 6px", lineHeight: 1.2 }}>
          {RESEARCH_TITLE}
        </h1>
        <p style={{ fontSize: 14, color: T.muted, fontWeight: 600, margin: "0 0 14px", maxWidth: 820 }}>
          {RESEARCH_SUBTITLE}
        </p>
        <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.7, margin: "0 0 16px", maxWidth: 820 }}>
          A techno-economic transition modelling platform for India&apos;s 5 heavy-industry sectors — steel, cement,
          aluminium, fertiliser, textile — calibrated to NITI Aayog Vol.4, benchmarked against IEA/CEEW/IAI
          literature, and solved via sector-specific MILP/LP cost-minimisation models over 2024–2070.
        </p>
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
          <Stat label="Sectors modelled" value={5} />
          <Stat label="External sources cited" value={EXTERNAL_SOURCES.length} />
          <Stat label="Data points extracted" value={DATA_POINTS.length} />
          <Stat label="Identified gaps" value={GAPS.length} />
          <Stat label="Candidate interventions" value={25} />
          <Stat label="Live in Lab today" value={statusCounts().live} unit={`/ ${TOTAL_INTERVENTIONS}`} color="#16a34a" />
          <Stat label="References cited" value={totalRefs} />
          <Stat label="Horizon" value="2024–2070" />
        </div>
      </div>

      <Section id="research-question" icon={<Target size={16} color={T.accent} />} title="Research question">
        <p style={{ fontSize: 14, color: T.text, lineHeight: 1.7, fontWeight: 600, margin: 0 }}>{RESEARCH_QUESTION}</p>
      </Section>

      <Section id="objectives" icon={<ListChecks size={16} color={T.accent} />} title="Research objectives">
        <ol style={{ fontSize: 13, color: T.sub, lineHeight: 1.8, paddingLeft: 20, margin: 0 }}>
          {RESEARCH_OBJECTIVES.map((o, i) => <li key={i} style={{ marginBottom: 6 }}>{o}</li>)}
        </ol>
      </Section>

      <Section id="contribution" icon={<Lightbulb size={16} color={T.accent} />} title="Original contribution — &quot;what is your contribution?&quot;">
        <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.75, margin: 0 }}>{ORIGINAL_CONTRIBUTION}</p>
      </Section>

      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16, marginBottom: 16 }}>
        <Section id="scope-in" icon={<AlertCircle size={16} color="#16a34a" />} title="Scope: what this research covers">
          <ul style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.7, paddingLeft: 18, margin: 0 }}>
            {RESEARCH_SCOPE_IN.map((s, i) => <li key={i} style={{ marginBottom: 6 }}>{s}</li>)}
          </ul>
        </Section>
        <Section id="scope-out" icon={<AlertCircle size={16} color="#b45309" />} title="Scope: explicit boundaries">
          <ul style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.7, paddingLeft: 18, margin: 0 }}>
            {RESEARCH_SCOPE_OUT.map((s, i) => <li key={i} style={{ marginBottom: 6 }}>{s}</li>)}
          </ul>
        </Section>
      </div>

      {/* Quick live run — proves backend is live */}
      <Section id="live" icon={<Zap size={16} color={T.accent} />} title="Quick Live Verification"
        subtitle="Execute the live optimisation model directly — pick a sector × scenario, click Run, see the computed 2070 result in a few seconds.">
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
              background: liveRunning ? T.border : T.accent, color: liveRunning ? T.muted : "#fff", marginLeft: "auto",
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
            <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
              <Stat label="Status" value="✓ Solved live" color="#16a34a" />
              <Stat label="2070 CO₂ total" value={Number(y70.co2_total ?? 0).toFixed(1)} unit="Mt" />
              <Stat label="2070 intensity" value={Number(y70.co2_intensity ?? 0).toFixed(3)} unit="tCO₂/unit" />
              <Link href={`/${liveSector}/lab`} style={{ alignSelf: "center", fontSize: 12, color: T.accent, textDecoration: "none", fontWeight: 600 }}>
                Open full Lab for {liveSector} →
              </Link>
            </div>
          );
        })()}
      </Section>

      {/* Nav cards to every page */}
      <h2 style={{ fontSize: 13, fontWeight: 700, color: T.sub, margin: "20px 0 10px", letterSpacing: "0.05em" }}>
        Explore the full briefing
      </h2>
      <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(260px, 1fr))", gap: 12 }}>
        {PAGES_FEATURED.map(p => (
          <Link key={p.href} href={p.href} style={CARD_HOVER}
            onMouseEnter={e => { e.currentTarget.style.transform = "translateY(-2px)"; e.currentTarget.style.boxShadow = "0 4px 12px rgba(0,0,0,0.08)"; }}
            onMouseLeave={e => { e.currentTarget.style.transform = "translateY(0)"; e.currentTarget.style.boxShadow = CARD.boxShadow as string; }}>
            <div style={{ display: "flex", alignItems: "center", gap: 10, marginBottom: 6 }}>
              <p.Icon size={16} color={T.accent} />
              <h3 style={{ fontSize: 14, fontWeight: 700, color: T.text, margin: 0 }}>{p.title}</h3>
              <ArrowRight size={13} color={T.dim} style={{ marginLeft: "auto" }} />
            </div>
            <p style={{ fontSize: 11.5, color: T.muted, lineHeight: 1.5, margin: 0 }}>{p.desc}</p>
          </Link>
        ))}
      </div>

      <p style={{ fontSize: 11, color: T.dim, textAlign: "center", marginTop: 30, maxWidth: 700, marginLeft: "auto", marginRight: "auto", lineHeight: 1.5 }}>
        This briefing follows a fixed 7-step research methodology (sources → national context → baseline →
        gaps → lever classification → modelling → triangulation). Every citation traces to a source document;
        every number carries its provenance; every intervention&apos;s implementation status is reported as-is.
        Sectors covered: {sectors.join(", ")}.
      </p>
    </BriefingShell>
  );
}
