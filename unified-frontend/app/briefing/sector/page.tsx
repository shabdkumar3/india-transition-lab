"use client";

import Link from "next/link";
import { Factory, ExternalLink } from "lucide-react";
import { BriefingShell, Section, T, CARD, SECTOR_COLORS } from "../briefing-shell";

const SECTORS = [
  { id: "steel",      label: "Steel",      prod_2070: "821 Mt",    growth: "5.7×", dominant: "Comprehensive CCUS", dom_value: "−74.3%" },
  { id: "cement",     label: "Cement",     prod_2070: "1,900 Mt",  growth: "4.8×", dominant: "Energy efficiency",   dom_value: "−3.7%"  },
  { id: "aluminium",  label: "Aluminium",  prod_2070: "38 Mt",     growth: "8.6×", dominant: "Scrap realignment",    dom_value: "−31.9%" },
  { id: "fertiliser", label: "Fertiliser", prod_2070: "39.7 Mt NH₃", growth: "2.3×", dominant: "Carbon price (removed)", dom_value: "+341%" },
  { id: "textile",    label: "Textile",    prod_2070: "61 Mt fibre", growth: "7.3×", dominant: "RE-procurement ramp", dom_value: "−52.1%" },
];

export default function SectorDossiersIndex() {
  return (
    <BriefingShell
      title="Sector Dossiers"
      subtitle="One-page per sector — profile, sources, 5 interventions, dominant result, live Lab link."
    >
      <Section id="overview" icon={<Factory size={16} color={T.accent} />} title="Pick a sector">
        <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(280px, 1fr))", gap: 14 }}>
          {SECTORS.map(s => (
            <Link key={s.id} href={`/briefing/sector/${s.id}`}
              style={{
                ...CARD, padding: 18, textDecoration: "none", color: T.text,
                borderTop: `3px solid ${SECTOR_COLORS[s.id]}`, display: "block",
                transition: "transform 150ms, box-shadow 150ms",
              }}
              onMouseEnter={e => { e.currentTarget.style.transform = "translateY(-2px)"; e.currentTarget.style.boxShadow = "0 4px 12px rgba(0,0,0,0.08)"; }}
              onMouseLeave={e => { e.currentTarget.style.transform = "translateY(0)"; e.currentTarget.style.boxShadow = CARD.boxShadow as string; }}>
              <div style={{ display: "flex", alignItems: "center", gap: 10, marginBottom: 10 }}>
                <h3 style={{ fontSize: 17, fontWeight: 800, color: SECTOR_COLORS[s.id], margin: 0, flex: 1 }}>{s.label}</h3>
                <ExternalLink size={14} color={T.dim} />
              </div>
              <div style={{ fontSize: 11.5, color: T.muted, lineHeight: 1.7 }}>
                <div><b>2070 production:</b> {s.prod_2070} <span style={{ color: T.dim }}>({s.growth} growth)</span></div>
                <div><b>Dominant lever:</b> {s.dominant}</div>
                <div><b>Result:</b> <span style={{ color: s.dom_value.startsWith("-") || s.dom_value.startsWith("−") ? "#16a34a" : "#dc2626", fontWeight: 600 }}>{s.dom_value}</span> vs RUN-0</div>
              </div>
            </Link>
          ))}
        </div>
      </Section>
    </BriefingShell>
  );
}
