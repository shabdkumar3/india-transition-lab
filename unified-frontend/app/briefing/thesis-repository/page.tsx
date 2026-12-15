"use client";

import { useState } from "react";
import { BookMarked, Sigma, FlaskConical, Download, FileCode } from "lucide-react";
import { BriefingShell, Section, T, CARD, SourceChip } from "../briefing-shell";
import { BIBLIOGRAPHY, MATH_FORMULATION, REPRODUCIBLE_RUNS, CODE_ANNEXURE_NOTE } from "@/lib/thesis-repository";
import { EXTERNAL_SOURCES } from "@/lib/briefing-data";
import { INTERVENTIONS } from "@/lib/intervention-registry";
import { SECTOR_CALIBRATION } from "@/lib/historical-calibration";

function downloadJSON(filename: string, data: unknown) {
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url; a.download = filename; a.click();
  URL.revokeObjectURL(url);
}

export default function ThesisRepositoryPage() {
  const [copiedId, setCopiedId] = useState<string | null>(null);

  return (
    <BriefingShell
      title="Thesis Repository"
      subtitle="Bibliography, mathematical formulation, reproducible experiments and research datasets underlying this project."
    >
      <Section id="bibliography" icon={<BookMarked size={16} color={T.accent} />} title="Bibliography"
        subtitle={`${BIBLIOGRAPHY.length} externally published sources, formatted as a reference list. Internal project documents and the 5 sector manuscripts are excluded, per this site's citation standard — see Published Pathways & Research Gaps.`}>
        <ol style={{ fontSize: 12.5, color: T.sub, lineHeight: 2, paddingLeft: 22, margin: "0 0 12px" }}>
          {BIBLIOGRAPHY.map(b => (
            <li key={b.id} id={`bib-${b.id}`}>
              {b.citation} <SourceChip id={b.id} />
            </li>
          ))}
        </ol>
        <button onClick={() => downloadJSON("itl-bibliography.json", BIBLIOGRAPHY)}
          style={{ display: "inline-flex", alignItems: "center", gap: 6, fontSize: 11.5, padding: "6px 12px", borderRadius: 6, border: `1px solid ${T.border}`, background: T.bg, color: T.muted, cursor: "pointer" }}>
          <Download size={12} /> Export bibliography (JSON)
        </button>
      </Section>

      <Section id="math-formulation" icon={<Sigma size={16} color={T.accent} />} title="Mathematical formulation"
        subtitle="The actual optimisation structure the deployed solvers use, verified directly against the model source code — not a generic MILP textbook template.">
        <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
          {MATH_FORMULATION.map(m => (
            <div key={m.title} style={{ ...CARD, padding: 14 }}>
              <p style={{ fontSize: 13, fontWeight: 700, color: T.text, margin: "0 0 8px" }}>{m.title}</p>
              <pre style={{
                fontSize: 11.5, color: T.sub, background: T.bg, padding: 12, borderRadius: 6,
                overflowX: "auto", margin: "0 0 8px", fontFamily: "ui-monospace, monospace", lineHeight: 1.6,
              }}>{m.latex}</pre>
              <p style={{ fontSize: 11.5, color: T.muted, lineHeight: 1.6, margin: 0 }}>{m.note}</p>
            </div>
          ))}
        </div>
      </Section>

      <Section id="reproducible-experiments" icon={<FlaskConical size={16} color={T.accent} />} title="Reproducible experiments"
        subtitle="Exact request payloads for the headline results shown elsewhere on this site, so any of them can be independently re-executed against the deployed model.">
        <div style={{ display: "flex", flexDirection: "column", gap: 10 }}>
          {REPRODUCIBLE_RUNS.map(r => (
            <div key={r.label} style={{ ...CARD, padding: 12 }}>
              <p style={{ fontSize: 12.5, fontWeight: 700, color: T.text, margin: "0 0 4px" }}>{r.label}</p>
              <p style={{ fontSize: 10.5, color: T.dim, margin: "0 0 6px", fontFamily: "ui-monospace, monospace" }}>{r.endpoint}</p>
              <div style={{ position: "relative" }}>
                <pre style={{
                  fontSize: 11, color: T.sub, background: T.bg, padding: 10, borderRadius: 6,
                  overflowX: "auto", margin: "0 0 6px", fontFamily: "ui-monospace, monospace", whiteSpace: "pre-wrap", wordBreak: "break-all",
                }}>{r.payload}</pre>
                <button
                  onClick={() => { navigator.clipboard.writeText(r.payload); setCopiedId(r.label); setTimeout(() => setCopiedId(null), 1500); }}
                  style={{ fontSize: 10.5, padding: "3px 8px", borderRadius: 4, border: `1px solid ${T.border}`, background: "#fff", color: T.muted, cursor: "pointer" }}>
                  {copiedId === r.label ? "Copied" : "Copy payload"}
                </button>
              </div>
              <p style={{ fontSize: 11.5, color: T.muted, lineHeight: 1.5, margin: 0 }}>{r.resultNote}</p>
            </div>
          ))}
        </div>
      </Section>

      <Section id="code-annexure" icon={<FileCode size={16} color={T.accent} />} title="Model code and configuration annexure">
        <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.7, margin: 0 }}>{CODE_ANNEXURE_NOTE}</p>
      </Section>

      <Section id="dataset-exports" icon={<Download size={16} color={T.accent} />} title="Dataset exports"
        subtitle="The structured datasets underlying this site's figures and tables, as raw JSON for independent re-analysis.">
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
          <button onClick={() => downloadJSON("itl-sources.json", EXTERNAL_SOURCES)}
            style={{ display: "inline-flex", alignItems: "center", gap: 6, fontSize: 12, padding: "8px 14px", borderRadius: 6, border: `1px solid ${T.border}`, background: "#fff", color: T.sub, cursor: "pointer" }}>
            <Download size={13} /> Sources ({EXTERNAL_SOURCES.length} entries)
          </button>
          <button onClick={() => downloadJSON("itl-interventions.json", INTERVENTIONS)}
            style={{ display: "inline-flex", alignItems: "center", gap: 6, fontSize: 12, padding: "8px 14px", borderRadius: 6, border: `1px solid ${T.border}`, background: "#fff", color: T.sub, cursor: "pointer" }}>
            <Download size={13} /> Intervention registry ({INTERVENTIONS.length} entries)
          </button>
          <button onClick={() => downloadJSON("itl-historical-calibration.json", SECTOR_CALIBRATION)}
            style={{ display: "inline-flex", alignItems: "center", gap: 6, fontSize: 12, padding: "8px 14px", borderRadius: 6, border: `1px solid ${T.border}`, background: "#fff", color: T.sub, cursor: "pointer" }}>
            <Download size={13} /> Historical calibration ({SECTOR_CALIBRATION.length} entries)
          </button>
        </div>
      </Section>
    </BriefingShell>
  );
}
