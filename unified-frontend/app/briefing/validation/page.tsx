"use client";

import { FlaskConical, AlertTriangle, CheckCircle2, XCircle, SearchCode, History, Scale, Calculator } from "lucide-react";
import { BriefingShell, Section, Stat, T, CARD, SECTOR_COLORS } from "../briefing-shell";
import {
  SENSITIVITY_CHECKS, STEEL_REINVESTIGATION, SECTOR_ROBUSTNESS, VALIDATION_SUMMARY,
} from "@/lib/validation-data";
import { SECTOR_CALIBRATION, CALIBRATION_METHOD_NOTE } from "@/lib/historical-calibration";
import { ROADMAP_BENCHMARKS, BENCHMARK_COMPARISONS, BENCHMARKING_SCOPE_NOTE } from "@/lib/independent-benchmarking";
import { VERIFICATION_ROWS, VERIFICATION_METHODOLOGY } from "@/lib/mathematical-verification";

export default function ValidationPage() {
  const sectors = ["Steel", "Cement", "Aluminium", "Fertiliser", "Textile"];

  return (
    <BriefingShell
      title="Validation & Uncertainty"
      subtitle="Historical calibration, single-variable robustness checks and their scientific limitations, across all 5 sectors."
    >
      <Section id="historical-calibration" icon={<History size={16} color={T.accent} />} title="Historical calibration"
        subtitle="How closely does each sector's 2024 baseline anchor match independently published production data?">
        <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.7, margin: "0 0 14px" }}>{CALIBRATION_METHOD_NOTE}</p>
        <div style={{ overflowX: "auto" }}>
          <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 12 }}>
            <thead>
              <tr style={{ borderBottom: `1px solid ${T.border}` }}>
                {["Sector", "Model 2024", "Published figure", "Year / source", "Deviation"].map(h => (
                  <th key={h} style={{ textAlign: "left", padding: "6px 8px", color: T.dim, fontWeight: 700, fontSize: 10, textTransform: "uppercase" }}>{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {SECTOR_CALIBRATION.map(c => (
                <tr key={c.sector} style={{ borderBottom: `1px solid ${T.border}` }}>
                  <td style={{ padding: "7px 8px", fontWeight: 600, color: SECTOR_COLORS[c.sector.toLowerCase()] }}>{c.sector}</td>
                  <td style={{ padding: "7px 8px", color: T.sub }}>{c.modelValue2024} {c.modelUnit}</td>
                  <td style={{ padding: "7px 8px", color: T.sub }}>{c.comparisonValue} {c.modelUnit.split(" ").slice(1).join(" ")}</td>
                  <td style={{ padding: "7px 8px", color: T.muted, fontSize: 11 }}>{c.comparisonYear}, {c.comparisonSource}</td>
                  <td style={{ padding: "7px 8px", fontWeight: 700, color: c.deviationPct === null ? T.dim : Math.abs(c.deviationPct) < 5 ? "#16a34a" : "#b45309" }}>
                    {c.deviationPct !== null ? `${c.deviationPct > 0 ? "+" : ""}${c.deviationPct.toFixed(1)}%` : "n/a"}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 8, marginTop: 14 }}>
          {SECTOR_CALIBRATION.map(c => (
            <div key={c.sector} style={{ ...CARD, padding: 10, borderLeft: `3px solid ${SECTOR_COLORS[c.sector.toLowerCase()]}` }}>
              <p style={{ fontSize: 12, fontWeight: 700, color: T.text, margin: "0 0 3px" }}>{c.sector}</p>
              <p style={{ fontSize: 11.5, color: T.muted, lineHeight: 1.5, margin: 0 }}>{c.assessment}</p>
            </div>
          ))}
        </div>
      </Section>

      <Section id="independent-benchmarking" icon={<Scale size={16} color={T.accent} />} title="Independent benchmarking against published roadmaps"
        subtitle="How this project's CPS and NZS scenarios compare against each roadmap's own stated Business-As-Usual and net-zero-achievable trajectories.">
        <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.7, margin: "0 0 14px" }}>{BENCHMARKING_SCOPE_NOTE}</p>
        <div style={{ overflowX: "auto", marginBottom: 14 }}>
          <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 12 }}>
            <thead>
              <tr style={{ borderBottom: `1px solid ${T.border}` }}>
                {["Sector", "This project CPS 2070", "This project NZS 2070", "Roadmap BAU 2070", "Roadmap net-zero 2070"].map(h => (
                  <th key={h} style={{ textAlign: "left", padding: "6px 8px", color: T.dim, fontWeight: 700, fontSize: 10, textTransform: "uppercase" }}>{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {BENCHMARK_COMPARISONS.map(b => (
                <tr key={b.sector} style={{ borderBottom: `1px solid ${T.border}` }}>
                  <td style={{ padding: "7px 8px", fontWeight: 600, color: SECTOR_COLORS[b.sector.toLowerCase()] }}>{b.sector}</td>
                  <td style={{ padding: "7px 8px", color: T.sub }}>{b.projectCPS2070} Mt</td>
                  <td style={{ padding: "7px 8px", color: T.sub }}>{b.projectNZS2070} Mt</td>
                  <td style={{ padding: "7px 8px", color: T.sub }}>{b.roadmapBAU2070} Mt</td>
                  <td style={{ padding: "7px 8px", color: T.sub }}>{b.roadmapNZ2070 !== null ? `~${b.roadmapNZ2070} Mt` : "not located"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        {BENCHMARK_COMPARISONS.map(b => (
          <div key={b.sector} style={{ ...CARD, padding: 12, marginBottom: 10, borderLeft: `3px solid ${SECTOR_COLORS[b.sector.toLowerCase()]}` }}>
            <p style={{ fontSize: 12.5, fontWeight: 700, color: T.text, margin: "0 0 6px" }}>{b.sector}</p>
            <p style={{ fontSize: 11.5, color: T.muted, lineHeight: 1.6, margin: "0 0 6px" }}><b>Demand assumptions:</b> {b.demandAssumptionNote}</p>
            <p style={{ fontSize: 11.5, color: T.muted, lineHeight: 1.6, margin: "0 0 6px" }}><b>CPS vs BAU:</b> {b.cpsVsBauNote}</p>
            <p style={{ fontSize: 11.5, color: "#b45309", lineHeight: 1.6, margin: 0 }}><b>NZS vs net-zero target:</b> {b.nzsVsNzNote}</p>
          </div>
        ))}
        <p style={{ fontSize: 10.5, color: T.dim, marginTop: 4 }}>
          Sources: {ROADMAP_BENCHMARKS.map(r => `${r.source}, p.${r.page}`).join("; ")}.
        </p>
      </Section>

      <Section id="overview" icon={<FlaskConical size={16} color={T.accent} />} title="Methodology: single-variable robustness checks"
        subtitle="Change one price or cost variable at a time, nothing else, at low and high plausible values. Check whether the 2070 CO₂ outcome moves.">
        <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.7, margin: 0 }}>
          Each variable is changed one at a time, with every other parameter held at the baseline (RUN-0) value, and
          the resulting 2070 CO₂ figure compared against RUN-0. A variable that produces no change across its
          plausible range indicates the solution is bound by a physical or supply constraint rather than by that
          cost assumption; a variable that does move the outcome indicates a genuine economic margin. Every figure
          below is a direct solver output, computed against the live deployed model.
        </p>
      </Section>

      <Section id="steel-reinvestigation" icon={<SearchCode size={16} color={T.accent} />} title="Steel: re-investigating an earlier robustness claim"
        subtitle="A prior single-variable check reported all 9 of its tests as null. Direct re-investigation does not confirm this for 3 of the 5 variables re-tested.">
        <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.7, margin: "0 0 10px" }}>
          <b>Original claim:</b> {STEEL_REINVESTIGATION.originalClaim}
        </p>
        <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.7, margin: "0 0 10px" }}>
          <b>Parameter-propagation check:</b> {STEEL_REINVESTIGATION.methodologyError}
        </p>
        <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.7, margin: "0 0 10px" }}>
          <b>Corrected method:</b> {STEEL_REINVESTIGATION.correctedMethod}
        </p>
        <p style={{ fontSize: 12.5, color: T.text, lineHeight: 1.7, margin: "0 0 10px", fontWeight: 600 }}>
          {STEEL_REINVESTIGATION.finding}
        </p>
        <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.7, margin: "0 0 10px" }}>
          <b>Mechanism:</b> {STEEL_REINVESTIGATION.mechanism}
        </p>
        <p style={{ fontSize: 12.5, color: "#b45309", lineHeight: 1.7, margin: 0 }}>
          <b>Open question:</b> {STEEL_REINVESTIGATION.openQuestion}
        </p>
      </Section>

      <Section id="cross-sector" icon={<AlertTriangle size={16} color="#b45309" />} title="Cross-sector split: constraint-driven vs price-driven"
        subtitle="Not a uniform finding — each sector's result traces to a specific, identifiable model-structure reason.">
        <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.7, margin: "0 0 14px" }}>{VALIDATION_SUMMARY}</p>
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
          {SECTOR_ROBUSTNESS.map(r => (
            <div key={r.sector} style={{ ...CARD, padding: "10px 14px", minWidth: 150 }}>
              <p style={{ fontSize: 11, fontWeight: 700, color: SECTOR_COLORS[r.sector.toLowerCase()], margin: "0 0 4px" }}>{r.sector}</p>
              <p style={{ fontSize: 18, fontWeight: 800, color: T.text, margin: 0 }}>{r.checksMoved}/{r.checksRun}</p>
              <p style={{ fontSize: 10, color: T.dim, margin: "2px 0 0" }}>checks moved outcome</p>
            </div>
          ))}
        </div>
      </Section>

      {sectors.map(sector => {
        const checks = SENSITIVITY_CHECKS.filter(c => c.sector === sector);
        const robustness = SECTOR_ROBUSTNESS.find(r => r.sector === sector)!;
        return (
          <Section key={sector} id={`val-${sector.toLowerCase()}`}
            icon={<FlaskConical size={16} color={SECTOR_COLORS[sector.toLowerCase()]} />}
            title={`${sector}: ${robustness.checksMoved}/${robustness.checksRun} checks moved`}>
            <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.6, margin: "0 0 10px" }}>{robustness.interpretation}</p>
            {checks && (
              <div style={{ overflowX: "auto" }}>
                <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 11.5 }}>
                  <thead>
                    <tr style={{ borderBottom: `1px solid ${T.border}` }}>
                      {["Variable", "Low", "High", "Baseline 2070", "Low 2070", "High 2070", "Moved?"].map(h => (
                        <th key={h} style={{ textAlign: "left", padding: "5px 8px", color: T.dim, fontWeight: 700, fontSize: 9.5, textTransform: "uppercase" }}>{h}</th>
                      ))}
                    </tr>
                  </thead>
                  <tbody>
                    {checks.map(c => (
                      <tr key={c.label} style={{ borderBottom: `1px solid ${T.border}` }}>
                        <td style={{ padding: "6px 8px", color: T.sub, fontWeight: 600 }}>{c.label}</td>
                        <td style={{ padding: "6px 8px", color: T.muted }}>{c.low}</td>
                        <td style={{ padding: "6px 8px", color: T.muted }}>{c.high}</td>
                        <td style={{ padding: "6px 8px", color: T.muted }}>{c.baseline_2070}</td>
                        <td style={{ padding: "6px 8px", color: T.muted }}>{c.low_2070}</td>
                        <td style={{ padding: "6px 8px", color: T.muted }}>{c.high_2070}</td>
                        <td style={{ padding: "6px 8px" }}>
                          {c.moved
                            ? <span style={{ display: "inline-flex", alignItems: "center", gap: 4, color: "#16a34a", fontWeight: 700 }}><CheckCircle2 size={12} /> Yes</span>
                            : <span style={{ display: "inline-flex", alignItems: "center", gap: 4, color: T.dim, fontWeight: 700 }}><XCircle size={12} /> No</span>}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </Section>
        );
      })}

      <Section id="mathematical-verification" icon={<Calculator size={16} color={T.accent} />} title="Mathematical verification"
        subtitle="Internal consistency checks: does the solver's output satisfy its own constraints? This is distinct from empirical validation (above) and published benchmarking — it checks the arithmetic, not the real-world match.">
        <div style={{ overflowX: "auto", marginBottom: 14 }}>
          <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 11.5 }}>
            <thead>
              <tr style={{ borderBottom: `1px solid ${T.border}` }}>
                {["Sector", "Scenario", "Status", "Demand (Mt)", "Σ route production", "Reported CO₂", "Recomputed CO₂", "Deviation", "Unmet demand"].map(h => (
                  <th key={h} style={{ textAlign: "left", padding: "5px 7px", color: T.dim, fontWeight: 700, fontSize: 9.5, textTransform: "uppercase" }}>{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {VERIFICATION_ROWS.map((r, i) => (
                <tr key={i} style={{ borderBottom: `1px solid ${T.border}` }}>
                  <td style={{ padding: "6px 7px", fontWeight: 600, color: SECTOR_COLORS[r.sector.toLowerCase()] }}>{r.sector}</td>
                  <td style={{ padding: "6px 7px", color: T.muted }}>{r.scenario}</td>
                  <td style={{ padding: "6px 7px" }}>
                    <span style={{ display: "inline-flex", alignItems: "center", gap: 3, color: "#16a34a", fontWeight: 600 }}><CheckCircle2 size={11} /> {r.solverStatus}</span>
                  </td>
                  <td style={{ padding: "6px 7px", color: T.muted }}>{r.demandMt}</td>
                  <td style={{ padding: "6px 7px", color: T.muted }}>{r.sumOfRouteProductionMt}</td>
                  <td style={{ padding: "6px 7px", color: T.muted }}>{r.reportedCO2TotalMt}</td>
                  <td style={{ padding: "6px 7px", color: T.muted }}>{r.recomputedCO2FromIntensityMt}</td>
                  <td style={{ padding: "6px 7px", color: "#16a34a", fontWeight: 600 }}>{r.deviationPct}%</td>
                  <td style={{ padding: "6px 7px", color: T.muted }}>{r.unmetDemandMt}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
          <p style={{ fontSize: 12, color: T.sub, lineHeight: 1.6, margin: 0 }}><b>Demand satisfaction:</b> {VERIFICATION_METHODOLOGY.demandSatisfaction}</p>
          <p style={{ fontSize: 12, color: T.sub, lineHeight: 1.6, margin: 0 }}><b>Emissions accounting:</b> {VERIFICATION_METHODOLOGY.emissionsAccounting}</p>
          <p style={{ fontSize: 12, color: T.sub, lineHeight: 1.6, margin: 0 }}><b>Solver convergence:</b> {VERIFICATION_METHODOLOGY.solverConvergence}</p>
          <p style={{ fontSize: 12, color: T.sub, lineHeight: 1.6, margin: 0 }}><b>Reproducibility:</b> {VERIFICATION_METHODOLOGY.reproducibility}</p>
        </div>
      </Section>

      <Section id="limitations" icon={<AlertTriangle size={16} color="#b45309" />} title="Scope and scientific limitations of this validation">
        <ul style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.8, paddingLeft: 20, margin: 0 }}>
          <li><b>Historical calibration.</b> Each sector&apos;s 2024 baseline is calibrated to its own configured demand anchor; it has not been checked against an independently assembled historical production/emissions series, so calibration error prior to 2024 cannot currently be quantified.</li>
          <li><b>Independent model benchmarking.</b> No formal error metric (such as MAE or RMSE) against a second published India-sector model&apos;s full trajectory has been computed; the comparisons available elsewhere on this site are qualitative, against each sector&apos;s 2-3 primary literature sources.</li>
          <li><b>Joint parameter uncertainty.</b> Every check above varies exactly one parameter; the combined effect of simultaneous uncertainty across several parameters (a joint or Monte Carlo analysis) has not been estimated.</li>
          <li><b>Result stability over time.</b> A subsequent change to a sector&apos;s model or configuration could alter these figures without an automatic warning; no regression test currently re-runs these specific checks to confirm the results still hold.</li>
        </ul>
      </Section>
    </BriefingShell>
  );
}
