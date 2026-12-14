"use client";

import { useState, useEffect } from "react";
import Link from "next/link";
import { Zap, Loader2, PlayCircle, AlertCircle } from "lucide-react";
import { BriefingShell, Section, Stat, T, CARD, SECTOR_COLORS } from "../briefing-shell";
import { SECTORS, SECTOR_LIST } from "@/lib/sectors";
import { runScenario, type RunResult } from "@/lib/api";
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend,
} from "recharts";

interface LiveRun { status: "idle" | "running" | "ok" | "error"; result?: RunResult; error?: string; }

export default function ResultsPage() {
  const sectors = SECTOR_LIST.map(s => s.id);
  const [runs, setRuns] = useState<Record<string, LiveRun>>({});
  const [autoRun, setAutoRun] = useState(false);

  async function runOne(sectorId: string, scenario: "CPS" | "NZS") {
    const key = `${sectorId}_${scenario}`;
    setRuns(r => ({ ...r, [key]: { status: "running" } }));
    try {
      const sectorCfg = SECTORS[sectorId as keyof typeof SECTORS];
      const res = await runScenario(sectorCfg, scenario, {}, { forceLive: true });
      if (res.status === "ok" || res.yearly_results) {
        setRuns(r => ({ ...r, [key]: { status: "ok", result: res } }));
      } else {
        setRuns(r => ({ ...r, [key]: { status: "error", error: res.message ?? "Solver returned no result." } }));
      }
    } catch (e) {
      setRuns(r => ({ ...r, [key]: { status: "error", error: e instanceof Error ? e.message : "Request failed." } }));
    }
  }

  async function runAll() {
    for (const s of sectors) {
      for (const sc of ["CPS", "NZS"] as const) {
        await runOne(s, sc);
      }
    }
  }

  useEffect(() => {
    if (autoRun) { runAll(); setAutoRun(false); }
  }, [autoRun]); // eslint-disable-line react-hooks/exhaustive-deps

  // Build chart data (yearly intensity) per sector
  function trajectory(sectorId: string, scenario: "CPS" | "NZS"): Array<{year: number; value: number}> {
    const r = runs[`${sectorId}_${scenario}`]?.result;
    if (!r?.yearly_results) return [];
    return Object.entries(r.yearly_results)
      .map(([y, d]) => ({ year: Number(y), value: Number(d.co2_intensity ?? 0) }))
      .filter(d => [2024, 2030, 2040, 2050, 2060, 2070].includes(d.year))
      .sort((a, b) => a.year - b.year);
  }

  const completed = Object.values(runs).filter(r => r.status === "ok").length;
  const failed = Object.values(runs).filter(r => r.status === "error").length;

  return (
    <BriefingShell
      title="Live Results"
      subtitle="Real MILP/LP backend × 5 sectors × 2 scenarios = 10 live solves. Click any card to run; or run all at once."
    >
      <Section id="overview" icon={<Zap size={16} color={T.accent} />} title="Execute a live scenario from this page"
        subtitle="This page bypasses the pre-baked cache that powers the rest of the site. Every result below is a fresh MILP/LP solve, sent from your browser to the deployed backend, returning in a few seconds.">
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginBottom: 12 }}>
          <Stat label="Live solvers" value={5} unit="sectors" />
          <Stat label="Scenarios per sector" value={2} unit="(CPS, NZS)" />
          <Stat label="Completed this session" value={completed} unit={`/ ${sectors.length * 2}`} color={completed > 0 ? "#16a34a" : undefined} />
          {failed > 0 && <Stat label="Failed" value={failed} color="#dc2626" />}
        </div>
        <button onClick={() => setAutoRun(true)}
          style={{
            display: "flex", alignItems: "center", gap: 7, padding: "8px 18px", borderRadius: 7,
            fontSize: 12.5, fontWeight: 700, cursor: "pointer", border: "none",
            background: T.accent, color: "#fff",
          }}>
          <PlayCircle size={14} /> Run all 10 scenarios
        </button>
      </Section>

      <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(300px, 1fr))", gap: 14 }}>
        {sectors.map(sectorId => {
          const sectorLabel = SECTORS[sectorId as keyof typeof SECTORS]?.label ?? sectorId;
          return (
            <div key={sectorId} style={{ ...CARD, padding: 16, borderTop: `3px solid ${SECTOR_COLORS[sectorId]}` }}>
              <h3 style={{ fontSize: 14, fontWeight: 700, color: T.text, margin: "0 0 10px" }}>{sectorLabel}</h3>
              {(["CPS", "NZS"] as const).map(sc => {
                const key = `${sectorId}_${sc}`;
                const run = runs[key];
                const y70 = run?.result?.yearly_results?.[2070] ?? run?.result?.yearly_results?.[2069];
                return (
                  <div key={sc} style={{ marginBottom: 8 }}>
                    <div style={{ display: "flex", alignItems: "center", gap: 8, marginBottom: 4 }}>
                      <b style={{ fontSize: 11, color: T.sub, minWidth: 30 }}>{sc}</b>
                      <button onClick={() => runOne(sectorId, sc)} disabled={run?.status === "running"}
                        style={{
                          padding: "3px 10px", fontSize: 10.5, fontWeight: 600, borderRadius: 5,
                          border: "none", cursor: run?.status === "running" ? "default" : "pointer",
                          background: run?.status === "running" ? T.border : (run?.status === "ok" ? "#16a34a" : T.accent),
                          color: "#fff",
                        }}>
                        {run?.status === "running" ? <Loader2 size={9} className="animate-spin" style={{ display: "inline" }} /> : null}
                        {run?.status === "ok" ? "✓ solved · re-run" : run?.status === "error" ? "retry" : "run"}
                      </button>
                      {run?.status === "ok" && y70 && (
                        <span style={{ marginLeft: "auto", fontSize: 11, color: T.muted }}>
                          2070: <b style={{ color: T.text }}>{Number(y70.co2_total ?? 0).toFixed(1)}</b> Mt ·{" "}
                          <b style={{ color: T.text }}>{Number(y70.co2_intensity ?? 0).toFixed(3)}</b>
                        </span>
                      )}
                      {run?.status === "error" && (
                        <span style={{ marginLeft: "auto", fontSize: 10.5, color: "#dc2626" }}>
                          <AlertCircle size={10} style={{ display: "inline", marginRight: 2 }} />
                          {run.error?.slice(0, 40)}
                        </span>
                      )}
                    </div>
                  </div>
                );
              })}

              {/* Trajectory mini chart */}
              {(runs[`${sectorId}_CPS`]?.status === "ok" || runs[`${sectorId}_NZS`]?.status === "ok") && (
                <ResponsiveContainer width="100%" height={140}>
                  <LineChart data={(() => {
                    const cps = trajectory(sectorId, "CPS");
                    const nzs = trajectory(sectorId, "NZS");
                    const years = Array.from(new Set([...cps, ...nzs].map(d => d.year))).sort((a, b) => a - b);
                    return years.map(y => ({
                      year: y,
                      CPS: cps.find(d => d.year === y)?.value,
                      NZS: nzs.find(d => d.year === y)?.value,
                    }));
                  })()}>
                    <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.06)" />
                    <XAxis dataKey="year" tick={{ fontSize: 9, fill: T.dim }} />
                    <YAxis tick={{ fontSize: 9, fill: T.dim }} />
                    <Tooltip contentStyle={{ fontSize: 10, padding: "4px 8px" }} />
                    <Legend wrapperStyle={{ fontSize: 9 }} />
                    <Line type="monotone" dataKey="CPS" stroke={SECTOR_COLORS[sectorId]} strokeWidth={2} dot={{ r: 2 }} />
                    <Line type="monotone" dataKey="NZS" stroke="#16a34a" strokeWidth={2} strokeDasharray="4 2" dot={{ r: 2 }} />
                  </LineChart>
                </ResponsiveContainer>
              )}

              <Link href={`/${sectorId}/lab`}
                style={{ display: "block", marginTop: 8, fontSize: 11, color: T.accent, textDecoration: "none", fontWeight: 600 }}>
                Open full Lab for {sectorLabel} →
              </Link>
            </div>
          );
        })}
      </div>

      <Section id="what-this-proves" icon={<Zap size={16} color={T.accent} />} title="Interpretation">
        <ul style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.8, paddingLeft: 20, margin: 0 }}>
          <li>Backend runs on <code>itl-backend-20sh.onrender.com</code>, the deployed FastAPI service.</li>
          <li>Each click calls <code>runScenario()</code> with <code>forceLive</code> set, bypassing the static cache the rest of the site uses for instant page loads.</li>
          <li>Results come from the MILP/LP solver (HiGHS for steel, scipy milp for others) at the moment of the click, not from a pre-baked file.</li>
          <li>Any failure here reflects a real backend issue, not a page bug — the error message is shown inline.</li>
        </ul>
      </Section>
    </BriefingShell>
  );
}
