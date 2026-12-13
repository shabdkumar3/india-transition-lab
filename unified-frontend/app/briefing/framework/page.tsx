"use client";

import Link from "next/link";
import { useState } from "react";
import { Workflow, Factory, TrendingUp } from "lucide-react";
import { BriefingShell, Section, Stat, SourceChip, T, CARD, SECTOR_COLORS } from "../briefing-shell";
import {
  BarChart, Bar, Cell, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, LabelList,
} from "recharts";

interface Route {
  id: string; name: string; trl: number;
  capex: string; emission: string; status: "existing" | "transition" | "near-zero";
  note: string;
}

const SECTOR_ROUTES: Record<string, { label: string; routes: Route[]; sources: string[] }> = {
  steel: {
    label: "Steel",
    sources: ["REF-005", "REF-006", "REF-007"],
    routes: [
      { id: "BF-BOF",       name: "BF-BOF (coking coal)",            trl: 9, capex: "~318 $/t",    emission: "~2.2 tCO₂/t",  status: "existing",   note: "Dominant route in India (55-57% of production, MoS-CEEW 2024). Mature but high emission." },
      { id: "Coal-DRI-EAF", name: "Coal-DRI → EAF",                    trl: 9, capex: "~321 $/t",    emission: "~2.5 tCO₂/t",  status: "existing",   note: "India-specific route (28% of production). Uses non-coking coal; higher emission than BF-BOF." },
      { id: "Coal-DRI-IF",  name: "Coal-DRI → Induction Furnace",       trl: 9, capex: "~325 $/t",    emission: "~2.6 tCO₂/t",  status: "existing",   note: "MSME cluster route, mostly eastern India. Lower capex but low scale efficiency." },
      { id: "NG-DRI-EAF",   name: "Natural-gas DRI → EAF",             trl: 9, capex: "~458 $/t",    emission: "~1.4 tCO₂/t",  status: "transition", note: "Gas-based reduction. ~40% lower emission than coal routes. Depends on NG supply." },
      { id: "Scrap-EAF",    name: "Scrap → Electric Arc Furnace",       trl: 9, capex: "~108 $/t",    emission: "~0.4 tCO₂/t",  status: "near-zero",  note: "Lowest capex, lowest emission. Supply-constrained: India collection rate 50-55% vs 80-85% EU/US." },
      { id: "H2-DRI-EAF",   name: "H₂-DRI → EAF",                       trl: 7, capex: "~642 $/t",    emission: "~0.1 tCO₂/t",  status: "near-zero",  note: "Green hydrogen reduction. First commercial plants 2025+. Requires NGHM supply & RE power at scale." },
    ],
  },
  cement: {
    label: "Cement",
    sources: ["REF-008", "REF-009"],
    routes: [
      { id: "Coal-OPC",        name: "Coal-fired OPC",                 trl: 9, capex: "~90 $/t",  emission: "~0.75 tCO₂/t",  status: "existing",   note: "Ordinary Portland Cement, coal kiln. Being phased down (no new capacity in model)." },
      { id: "Coal-Blended",    name: "Coal + Blended (SCM)",            trl: 9, capex: "~85 $/t",  emission: "~0.60 tCO₂/t",  status: "existing",   note: "Default route in India. Blended with fly ash, slag (SCMs). India clinker:cement ratio ~68-72%." },
      { id: "Coal-LC3",        name: "LC3 (limestone calcined clay)",   trl: 7, capex: "~120 $/t", emission: "~0.47 tCO₂/t",  status: "transition", note: "Novel low-clinker chemistry. IIT Madras tech. Pilot deployments 2024+." },
      { id: "AltFuel-Blended", name: "Alt-fuel + Blended",              trl: 8, capex: "~110 $/t", emission: "~0.50 tCO₂/t",  status: "transition", note: "RDF, biomass, MSW substitution in kiln. India TSR ~4%, NITI target 20% by 2030." },
      { id: "CCUS-Blended",    name: "CCUS-equipped Blended",           trl: 6, capex: "~200 $/t", emission: "~0.08 tCO₂/t",  status: "near-zero",  note: "~90% capture rate assumed. NITI National CCUS Mission pilot: 0.67 Mt/yr cement by 2030." },
    ],
  },
  aluminium: {
    label: "Aluminium",
    sources: ["REF-010", "REF-011", "REF-012"],
    routes: [
      { id: "CoalPP-Primary", name: "Primary Al + captive coal power", trl: 9, capex: "~1800 $/t", emission: "~17 tCO₂/t",   status: "existing",   note: "Dominant route (BALCO, NALCO, Vedanta). Smelting at ~13,500 kWh/t with coal captive power." },
      { id: "GridPP-Primary", name: "Primary Al + grid power",          trl: 9, capex: "~1800 $/t", emission: "~9 tCO₂/t",    status: "existing",   note: "Grid-connected variant. Intensity depends on India grid EI trajectory (~0.72 → 0.05 tCO₂/kWh)." },
      { id: "RE-Primary",     name: "Primary Al + renewable power",     trl: 8, capex: "~1900 $/t", emission: "~1.6 tCO₂/t",  status: "transition", note: "Dedicated RE PPA or captive solar/wind. Residual = process + anode CO₂." },
      { id: "Inert-Anode",    name: "Inert-anode (Hall-Héroult)",       trl: 6, capex: "~2200 $/t", emission: "~0.2 tCO₂/t",  status: "near-zero",  note: "Elysis (Rio Tinto × Alcoa) commercial by 2030. Eliminates anode CO₂ entirely." },
      { id: "Secondary-Al",   name: "Secondary (scrap remelt)",         trl: 9, capex: "~500 $/t",  emission: "~0.4 tCO₂/t",  status: "near-zero",  note: "95% less energy than primary. India secondary share ~18% (NITI 2026), target 50% by 2070." },
    ],
  },
  fertiliser: {
    label: "Fertiliser (ammonia)",
    sources: ["REF-013", "REF-014"],
    routes: [
      { id: "NG-SMR",        name: "Natural-gas SMR → NH₃",            trl: 9, capex: "~450 $/t NH₃", emission: "~1.8 tCO₂/t NH₃", status: "existing",   note: "Dominant route (90%+ of India ammonia per IEA 2021). Steam methane reforming of NG for H₂ feedstock." },
      { id: "Coal-Gasif",    name: "Coal gasification → NH₃",           trl: 9, capex: "~700 $/t NH₃", emission: "~3.5 tCO₂/t NH₃", status: "existing",   note: "Residual legacy capacity. Phased out — IEA & CEEW both confirm no new coal-ammonia in India." },
      { id: "NG-SMR-CCS",    name: "NG-SMR + CCUS (blue NH₃)",         trl: 7, capex: "~650 $/t NH₃", emission: "~0.4 tCO₂/t NH₃", status: "transition", note: "~85% capture. Transitional while green-H₂ scales up." },
      { id: "Green-H2",      name: "Electrolysis → green NH₃",         trl: 7, capex: "~900 $/t NH₃", emission: "~0.05 tCO₂/t NH₃",status: "near-zero",  note: "~10,500 kWh/t NH₃. India NGHM targets 25-30 GW electrolyser capacity by 2050 (IEA SDS)." },
      { id: "Biomass-Reform", name: "Biomass gasification → NH₃",      trl: 6, capex: "~800 $/t NH₃", emission: "~0.3 tCO₂/t NH₃", status: "transition", note: "Negative-emission potential if BECCS. Supply-limited by agri residue availability." },
    ],
  },
  textile: {
    label: "Textile",
    sources: ["REF-015", "REF-016"],
    routes: [
      { id: "Coal-Conventional", name: "Coal-fired thermal processing", trl: 9, capex: "~50 $/t",   emission: "~5.5 tCO₂/t",   status: "existing",   note: "Default route for dyeing / drying / finishing. Process heat below 200°C." },
      { id: "Gas-Transition",    name: "Natural gas thermal",           trl: 9, capex: "~55 $/t",   emission: "~3.2 tCO₂/t",   status: "existing",   note: "Transition fuel. Phased out in GEI/Aii NZS pathway post-2030." },
      { id: "Biomass-Cogen",     name: "Biomass cogeneration",          trl: 8, capex: "~80 $/t",   emission: "~0.3 tCO₂/t",   status: "transition", note: "Agri-residue combustion. Supply-capped (India 22% energy from biomass already, competing uses)." },
      { id: "RE-Electrified",    name: "Renewable-powered electric",    trl: 8, capex: "~110 $/t",  emission: "~0.1 tCO₂/t",   status: "near-zero",  note: "6,500 kWh/t with assumed RE blend. GEI corporate PPA ramp: 50% 2030 → 100% 2040." },
      { id: "Green-H2-Steam",    name: "Green-H₂ steam",                trl: 6, capex: "~130 $/t",  emission: "~0.05 tCO₂/t",  status: "near-zero",  note: "High-temp textile processes (~200°C). Deployment 2035+ when green H₂ competitive." },
      { id: "Circular-Fibre",    name: "Circular / recycled fibre",     trl: 7, capex: "~90 $/t",   emission: "~0.2 tCO₂/t",   status: "near-zero",  note: "Chemical & mechanical recycling. GEI targets 30% circular share by 2050. Supply-capped by collection." },
    ],
  },
};

const TRL_COLORS: Record<number, string> = {
  6: "#dc2626", 7: "#ea580c", 8: "#ca8a04", 9: "#16a34a",
};
const STATUS_COLORS: Record<string, string> = {
  "existing": "#7a7e74", "transition": "#ea580c", "near-zero": "#16a34a",
};

export default function FrameworkPage() {
  const [active, setActive] = useState<string>("steel");
  const sec = SECTOR_ROUTES[active];

  const trlAll = Object.entries(SECTOR_ROUTES).flatMap(([sid, s]) =>
    s.routes.map(r => ({ sector: s.label, route: r.id, trl: r.trl }))
  );

  return (
    <BriefingShell
      title="Technology Framework"
      subtitle="Routes, technology readiness, and resource requirements across the 5 sectors — the physics of each transition."
    >
      <Section id="overview" icon={<Workflow size={16} color={T.accent} />} title="How the framework fits together"
        subtitle="Each sector's MILP picks a cost-minimising mix of routes each year. Routes differ in capex, emission intensity, technology readiness, and resource dependencies.">
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
          <Stat label="Sectors" value={5} />
          <Stat label="Routes modelled" value={Object.values(SECTOR_ROUTES).reduce((n, s) => n + s.routes.length, 0)} />
          <Stat label="TRL ≥ 9 (commercial)"  value={trlAll.filter(r => r.trl >= 9).length} color="#16a34a" />
          <Stat label="TRL 6-8 (pilot/early)" value={trlAll.filter(r => r.trl < 9).length}  color="#ea580c" />
          <Stat label="Near-zero routes"      value={Object.values(SECTOR_ROUTES).reduce((n, s) => n + s.routes.filter(r => r.status === "near-zero").length, 0)} color="#16a34a" />
        </div>
      </Section>

      {/* Sector selector */}
      <Section id="per-sector" icon={<Factory size={16} color={T.accent} />} title="Per-sector routes">
        <div style={{ display: "flex", gap: 6, flexWrap: "wrap", marginBottom: 14 }}>
          {Object.entries(SECTOR_ROUTES).map(([id, s]) => (
            <button key={id} onClick={() => setActive(id)}
              style={{
                padding: "6px 14px", borderRadius: 7, fontSize: 12, fontWeight: 600, cursor: "pointer",
                border: `1px solid ${active === id ? SECTOR_COLORS[id] + "55" : T.border}`,
                background: active === id ? SECTOR_COLORS[id] + "12" : T.bg,
                color: active === id ? SECTOR_COLORS[id] : T.muted,
              }}>
              {s.label}
            </button>
          ))}
        </div>

        <div style={{ marginBottom: 12, fontSize: 11.5, color: T.muted }}>
          Primary sources: {sec.sources.map(r => <SourceChip key={r} id={r} />)}
        </div>

        <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
          {sec.routes.map(r => (
            <div key={r.id} style={{ ...CARD, padding: 12, borderLeft: `3px solid ${STATUS_COLORS[r.status]}` }}>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 6, flexWrap: "wrap", gap: 8 }}>
                <div>
                  <code style={{ fontSize: 11, color: T.dim, fontWeight: 600, marginRight: 8 }}>{r.id}</code>
                  <b style={{ fontSize: 13, color: T.text }}>{r.name}</b>
                </div>
                <div style={{ display: "flex", gap: 6 }}>
                  <span style={{ fontSize: 10, fontWeight: 700, padding: "2px 7px", borderRadius: 4, background: `${TRL_COLORS[r.trl]}18`, color: TRL_COLORS[r.trl] }}>
                    TRL {r.trl}
                  </span>
                  <span style={{ fontSize: 10, fontWeight: 700, padding: "2px 7px", borderRadius: 4, background: `${STATUS_COLORS[r.status]}18`, color: STATUS_COLORS[r.status] }}>
                    {r.status}
                  </span>
                </div>
              </div>
              <div style={{ display: "flex", gap: 20, fontSize: 11.5, color: T.sub, marginBottom: 6 }}>
                <span><b>CAPEX:</b> {r.capex}</span>
                <span><b>Emission:</b> {r.emission}</span>
              </div>
              <p style={{ fontSize: 11.5, color: T.muted, margin: 0, lineHeight: 1.5 }}>{r.note}</p>
            </div>
          ))}
        </div>
      </Section>

      <Section id="trl-matrix" icon={<TrendingUp size={16} color={T.accent} />} title="TRL across all sectors"
        subtitle="Technology readiness level per route. TRL 9 = fully commercial; TRL 6-8 = pilot to early commercial.">
        <ResponsiveContainer width="100%" height={320}>
          <BarChart data={trlAll}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.06)" />
            <XAxis dataKey="route" tick={{ fontSize: 9, fill: T.dim }} angle={-35} textAnchor="end" height={100} interval={0} />
            <YAxis domain={[5, 9]} tick={{ fontSize: 11, fill: T.dim }} label={{ value: "TRL", angle: -90, position: "insideLeft", style: { fontSize: 10, fill: T.dim } }} />
            <Tooltip contentStyle={{ background: "#fff", border: `1px solid ${T.border}`, borderRadius: 6, fontSize: 12 }}
              content={({ payload }) => {
                if (!payload || !payload[0]) return null;
                const d = payload[0].payload as typeof trlAll[number];
                return (
                  <div style={{ background: "#fff", border: `1px solid ${T.border}`, padding: "6px 10px", fontSize: 11 }}>
                    <b>{d.route}</b><br/>{d.sector} · TRL {d.trl}
                  </div>
                );
              }} />
            <Bar dataKey="trl" radius={[2, 2, 0, 0]}>
              {trlAll.map((d, i) => <Cell key={i} fill={SECTOR_COLORS[d.sector.toLowerCase().replace("fertiliser (ammonia)", "fertiliser")]} />)}
              <LabelList dataKey="trl" position="top" style={{ fontSize: 9, fill: T.muted }} />
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </Section>

      <p style={{ fontSize: 11, color: T.dim, textAlign: "center", marginTop: 20 }}>
        For live scenario testing with these routes: <Link href="/compare" style={{ color: T.accent }}>Compare page</Link> or any sector&apos;s{" "}
        <Link href="/steel/lab" style={{ color: T.accent }}>Lab</Link>.
      </p>
    </BriefingShell>
  );
}
