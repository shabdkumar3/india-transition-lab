"use client";

import { FlaskConical, AlertTriangle, CheckCircle2, XCircle, SearchCode } from "lucide-react";
import { BriefingShell, Section, Stat, T, CARD, SECTOR_COLORS } from "../briefing-shell";
import {
  SENSITIVITY_CHECKS, STEEL_REINVESTIGATION, SECTOR_ROBUSTNESS, VALIDATION_SUMMARY,
} from "@/lib/validation-data";

export default function ValidationPage() {
  const sectors = ["Steel", "Cement", "Aluminium", "Fertiliser", "Textile"];

  return (
    <BriefingShell
      title="Validation & Uncertainty"
      subtitle="Does the model's behaviour survive single-variable robustness checks? Replicated across all 5 sectors."
    >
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

      <Section id="limitations" icon={<AlertTriangle size={16} color="#b45309" />} title="What this validation does NOT cover">
        <ul style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.8, paddingLeft: 20, margin: 0 }}>
          <li><b>No historical calibration.</b> None of the 5 sectors' 2024 baseline has been checked against actual historical production/emissions data from a third-party source — only against each sector's own configured demand anchor.</li>
          <li><b>No independent model benchmarking.</b> No MAE/RMSE or equivalent comparison against a second published India-sector model's full trajectory exists yet.</li>
          <li><b>No multi-variable / Monte Carlo uncertainty analysis.</b> Every check above changes exactly one variable; joint uncertainty across several parameters simultaneously has not been tested.</li>
          <li><b>No reproducibility harness.</b> There is no automated regression test that re-runs these checks and flags a result that has silently changed after a future model/config edit — see <code>scripts/check_cache_freshness.py</code> for the adjacent (but different) problem of stale cached results, which this does not solve.</li>
        </ul>
      </Section>
    </BriefingShell>
  );
}
