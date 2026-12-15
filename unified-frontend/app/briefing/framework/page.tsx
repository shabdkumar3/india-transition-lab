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
  capex: string; capexProvenance: "EXTERNAL" | "PROJECT_PROPOSAL" | "EXTERNAL_PENDING" | "DERIVED";
  capexSource: string;
  status: "existing" | "transition" | "near-zero";
  note: string;
}

// CAPEX figures below are read directly from each sector backend's own
// config.yaml (the same numbers the live MILP/LP solver uses), not
// hand-estimated -- corrected 2026-12-14 after finding every one of the
// previous hand-written figures disagreed with the model's actual input
// (e.g. cement Coal-OPC was shown as ~90 $/t; the config uses 105.0 $/t,
// sourced to IEA Cement Technology Roadmap 2018 Table 3.1). Steel's
// config only stores annualised capex (capital charge per tonne per
// year), so its overnight figures below are derived via the standard
// capital-recovery-factor formula using the model's own discount rate
// (8%) and asset lifetime (25 yr): CRF = r(1+r)^n / ((1+r)^n - 1) ≈
// 0.0937; overnight = annualised / CRF. This derivation is transparent
// and reproducible, not an independent estimate.
//
// Per-route CO2 INTENSITY is intentionally not shown as a single static
// number: the model computes it dynamically every year from each route's
// fuel mix, grid-electricity intensity trajectory and (where applicable)
// CCUS capture rate -- it is not a fixed constant. See each sector's Lab
// or Sector Dossier for the live, year-by-year computed trajectory.
const SECTOR_ROUTES: Record<string, { label: string; routes: Route[]; sources: string[] }> = {
  steel: {
    label: "Steel",
    sources: ["REF-005", "REF-006", "REF-007"],
    routes: [
      { id: "BF-BOF",       name: "BF-BOF (coking coal)",          trl: 9, capex: "≈779 $/t",  capexProvenance: "DERIVED", capexSource: "Derived from model's annualised capex (73 $/t/yr) via CRF at 8% discount, 25yr life", status: "existing",   note: "Dominant route in India (55-57% of production, MoS-CEEW 2024). Mature but high emission." },
      { id: "Coal-DRI-EAF", name: "Coal-DRI → EAF",                 trl: 9, capex: "≈875 $/t",  capexProvenance: "DERIVED", capexSource: "Derived from model's annualised capex (82 $/t/yr) via CRF at 8% discount, 25yr life", status: "existing",   note: "India-specific route (28% of production). Uses non-coking coal; higher emission than BF-BOF." },
      { id: "Coal-DRI-IF",  name: "Coal-DRI → Induction Furnace",  trl: 9, capex: "≈656 $/t",  capexProvenance: "DERIVED", capexSource: "Derived from model's annualised capex (61.5 $/t/yr) via CRF at 8% discount, 25yr life", status: "existing",   note: "MSME cluster route, mostly eastern India. Lower capex but low scale efficiency." },
      { id: "NG-DRI-EAF",   name: "Natural-gas DRI → EAF",         trl: 9, capex: "≈1,014 $/t", capexProvenance: "DERIVED", capexSource: "Derived from model's annualised capex (95 $/t/yr) via CRF at 8% discount, 25yr life", status: "transition", note: "Gas-based reduction. Depends on NG supply." },
      { id: "Scrap-EAF",    name: "Scrap → Electric Arc Furnace",  trl: 9, capex: "≈491 $/t",  capexProvenance: "DERIVED", capexSource: "Derived from model's annualised capex (46 $/t/yr) via CRF at 8% discount, 25yr life", status: "near-zero",  note: "Lowest capex of the six. Supply-constrained: India collection rate 50-55% vs 80-85% EU/US." },
      { id: "H2-DRI-EAF",   name: "H₂-DRI → EAF",                  trl: 7, capex: "≈685 $/t",  capexProvenance: "DERIVED", capexSource: "Derived from model's annualised capex (64.2 $/t/yr) via CRF at 8% discount, 25yr life", status: "near-zero",  note: "Green hydrogen reduction. First commercial plants 2025+. Requires NGHM supply & RE power at scale." },
    ],
  },
  cement: {
    label: "Cement",
    sources: ["REF-008", "REF-009"],
    routes: [
      { id: "Coal-OPC",        name: "Coal-fired OPC",               trl: 9, capex: "105 $/t",  capexProvenance: "EXTERNAL", capexSource: "IEA Cement Technology Roadmap 2018, Table 3.1", status: "existing",   note: "Ordinary Portland Cement, coal kiln. Being phased down (no new capacity in model)." },
      { id: "Coal-Blended",    name: "Coal + Blended (SCM)",         trl: 9, capex: "90 $/t",   capexProvenance: "EXTERNAL", capexSource: "IEA Cement Technology Roadmap 2018 (blended cement, greenfield)", status: "existing",   note: "Default route in India. Blended with fly ash, slag (SCMs). India clinker:cement ratio ~68-72%." },
      { id: "Coal-LC3",        name: "LC3 (limestone calcined clay)",trl: 7, capex: "115 $/t",  capexProvenance: "PROJECT_PROPOSAL", capexSource: "IEA Cement Roadmap 2018 / GCCA Net Zero 2021 (LC3 cost range)", status: "transition", note: "Novel low-clinker chemistry. IIT Madras tech. Pilot deployments 2024+." },
      { id: "AltFuel-Blended", name: "Alt-fuel + Blended",           trl: 8, capex: "125 $/t",  capexProvenance: "PROJECT_PROPOSAL", capexSource: "GCCA Net Zero 2021 / Heidelberg India AFR economics 2022", status: "transition", note: "RDF, biomass, MSW substitution in kiln. India TSR ~4%, NITI target 20% by 2030." },
      { id: "CCUS-Blended",    name: "CCUS-equipped Blended",        trl: 6, capex: "220 $/t",  capexProvenance: "PROJECT_PROPOSAL", capexSource: "GCCA India Roadmap 2024; India CCUS feasibility study 2022", status: "near-zero",  note: "NITI National CCUS Mission pilot: 0.67 Mt/yr cement by 2030." },
    ],
  },
  aluminium: {
    label: "Aluminium",
    sources: ["REF-010", "REF-011", "REF-012"],
    routes: [
      { id: "CoalPP-Primary", name: "Primary Al + captive coal power", trl: 9, capex: "2,800 $/t", capexProvenance: "EXTERNAL", capexSource: "IAI 2023 Global Aluminium Sector Pathways; NALCO/Vedanta capex disclosures", status: "existing",   note: "Dominant route (BALCO, NALCO, Vedanta). Smelting at ~13,500 kWh/t with coal captive power." },
      { id: "GridPP-Primary", name: "Primary Al + grid power",         trl: 9, capex: "2,600 $/t", capexProvenance: "EXTERNAL", capexSource: "IAI 2023; grid-connected smelters have lower capex than captive power plant", status: "existing",   note: "Grid-connected variant. Intensity depends on India grid EI trajectory." },
      { id: "RE-Primary",     name: "Primary Al + renewable power",    trl: 8, capex: "3,400 $/t", capexProvenance: "PROJECT_PROPOSAL", capexSource: "IAI 2023 scenario analysis; RE premium estimated 20-30% over grid", status: "transition", note: "Dedicated RE PPA or captive solar/wind. Residual = process + anode CO₂." },
      { id: "Inert-Anode",    name: "Inert-anode (Hall-Héroult)",      trl: 6, capex: "4,200 $/t", capexProvenance: "PROJECT_PROPOSAL", capexSource: "Elysis/Rio Tinto 2022 press release; IEA 2023 Aluminium Technology Roadmap", status: "near-zero",  note: "Elysis (Rio Tinto × Alcoa) commercial by 2030. Eliminates anode CO₂ entirely." },
      { id: "Secondary-Al",   name: "Secondary (scrap remelt)",        trl: 9, capex: "380 $/t",   capexProvenance: "EXTERNAL", capexSource: "European Aluminium 2022; UNEP 2011 Recycling Rates of Metals", status: "near-zero",  note: "95% less energy than primary. India secondary share ~18% (NITI 2026), target 50% by 2070." },
    ],
  },
  fertiliser: {
    label: "Fertiliser (ammonia)",
    sources: ["REF-013", "REF-014"],
    routes: [
      { id: "NG-SMR",        name: "Natural-gas SMR → NH₃",    trl: 9, capex: "650 $/t NH₃",  capexProvenance: "EXTERNAL", capexSource: "IEA 2022 Global Hydrogen Review Appendix; IRENA 2022 Green Hydrogen Cost", status: "existing",   note: "Dominant route (90%+ of India ammonia per IEA 2021). Steam methane reforming of NG for H₂ feedstock." },
      { id: "Coal-Gasif",    name: "Coal gasification → NH₃",  trl: 9, capex: "900 $/t NH₃",  capexProvenance: "EXTERNAL", capexSource: "IEA 2022; Chinese coal-to-ammonia reference $800-1000/t", status: "existing",   note: "Residual legacy capacity. Phased out — IEA & CEEW both confirm no new coal-ammonia in India." },
      { id: "NG-SMR-CCS",    name: "NG-SMR + CCUS (blue NH₃)", trl: 7, capex: "780 $/t NH₃",  capexProvenance: "PROJECT_PROPOSAL", capexSource: "IEA 2022 Appendix: 650 SMR + ~130 CCS premium", status: "transition", note: "Transitional while green-H₂ scales up." },
      { id: "Green-H2",      name: "Electrolysis → green NH₃", trl: 7, capex: "1,600 $/t NH₃",capexProvenance: "PROJECT_PROPOSAL", capexSource: "IRENA 2022 Green Hydrogen Cost Review; Haldor Topsoe 2023", status: "near-zero",  note: "India NGHM targets 25-30 GW electrolyser capacity by 2050 (IEA SDS)." },
      { id: "Biomass-Reform", name: "Biomass gasification → NH₃", trl: 6, capex: "1,100 $/t NH₃", capexProvenance: "EXTERNAL_PENDING", capexSource: "Limited commercial scale; estimate from biomass gasification + Haber-Bosch", status: "transition", note: "Negative-emission potential if BECCS. Supply-limited by agri residue availability." },
    ],
  },
  textile: {
    label: "Textile",
    sources: ["REF-015", "REF-016"],
    routes: [
      { id: "Coal-Conventional", name: "Coal-fired thermal processing", trl: 9, capex: "120 $/t", capexProvenance: "EXTERNAL_PENDING", capexSource: "MSME textile survey data; DPIIT 2023 textile cluster reports", status: "existing",   note: "Default route for dyeing / drying / finishing. Process heat below 200°C." },
      { id: "Gas-Transition",    name: "Natural gas thermal",           trl: 9, capex: "140 $/t", capexProvenance: "EXTERNAL_PENDING", capexSource: "GAIL industrial heat cost 2023; gas boiler capex estimates", status: "existing",   note: "Transition fuel. Phased out in GEI/Aii NZS pathway post-2030." },
      { id: "Biomass-Cogen",     name: "Biomass cogeneration",          trl: 8, capex: "200 $/t", capexProvenance: "EXTERNAL_PENDING", capexSource: "MNRE biomass cogeneration programme data; typical cluster cost", status: "transition", note: "Agri-residue combustion. Supply-capped (competing uses)." },
      { id: "RE-Electrified",    name: "Renewable-powered electric",    trl: 8, capex: "350 $/t", capexProvenance: "EXTERNAL_PENDING", capexSource: "IEA 2023 industrial heat decarbonisation; EU textile RE case studies", status: "near-zero",  note: "6,500 kWh/t with assumed RE blend. GEI corporate PPA ramp: 50% 2030 → 100% 2040." },
      { id: "Green-H2-Steam",    name: "Green-H₂ steam",                trl: 6, capex: "450 $/t", capexProvenance: "PROJECT_PROPOSAL", capexSource: "Hydrogen Europe 2023 industrial heat; limited textile-specific data", status: "near-zero",  note: "High-temp textile processes (~200°C). Deployment 2035+ when green H₂ competitive." },
      { id: "Circular-Fibre",    name: "Circular / recycled fibre",     trl: 7, capex: "280 $/t", capexProvenance: "EXTERNAL_PENDING", capexSource: "Renewlane/Carbios 2023 chemical recycling costs; EU textile recycling", status: "near-zero",  note: "Chemical & mechanical recycling. GEI targets 30% circular share by 2050. Supply-capped by collection." },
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

        <div style={{ marginBottom: 6, fontSize: 11.5, color: T.muted }}>
          Primary sources: {sec.sources.map(r => <SourceChip key={r} id={r} />)}
        </div>
        <p style={{ fontSize: 11, color: T.dim, margin: "0 0 12px", lineHeight: 1.5 }}>
          CAPEX below is read directly from the live model&apos;s own config (same figures the solver uses), with
          each route&apos;s provenance tag. CO₂ intensity per route is not shown as a single static number here —
          the model computes it dynamically every year from fuel mix, grid-electricity intensity and (where
          applicable) CCUS capture rate; see the Sector Dossier or Lab for the live, year-by-year value.
        </p>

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
              <div style={{ display: "flex", gap: 20, fontSize: 11.5, color: T.sub, marginBottom: 2, flexWrap: "wrap" }}>
                <span><b>CAPEX:</b> {r.capex}</span>
                <span style={{
                  fontSize: 9.5, fontWeight: 700, padding: "1px 6px", borderRadius: 4,
                  background: r.capexProvenance === "EXTERNAL" ? "#16a34a18" : r.capexProvenance === "DERIVED" ? "#2563eb18" : "#b4530918",
                  color: r.capexProvenance === "EXTERNAL" ? "#16a34a" : r.capexProvenance === "DERIVED" ? "#2563eb" : "#b45309",
                }}>{r.capexProvenance.replace("_", " ")}</span>
              </div>
              <p style={{ fontSize: 10.5, color: T.dim, margin: "0 0 6px", lineHeight: 1.4 }}>{r.capexSource}</p>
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

      <Section id="interaction-matrix" icon={<Workflow size={16} color={T.accent} />} title="Technology interaction across sectors"
        subtitle="Where do the 5 sectors' technology choices share, or compete for, the same underlying infrastructure?">
        <div style={{ display: "flex", flexDirection: "column", gap: 10 }}>
          <div style={{ ...CARD, padding: 12, borderLeft: "3px solid #65a30d" }}>
            <p style={{ fontSize: 12.5, fontWeight: 700, color: T.text, margin: "0 0 4px" }}>Green hydrogen: Steel ↔ Fertiliser</p>
            <p style={{ fontSize: 12, color: T.sub, lineHeight: 1.6, margin: 0 }}>
              Steel&apos;s H₂-DRI-EAF route and fertiliser&apos;s Green-H₂ route both draw on the same National Green
              Hydrogen Mission electrolyser build-out. This project&apos;s own model confirms steel&apos;s hydrogen
              demand is supply-capped, not price-sensitive (see Validation &amp; Uncertainty) — consistent with a
              genuinely scarce, shared early-stage resource rather than two independent sector-specific supplies.
              A quantified competition check is not currently possible without an assumed electrolyser capacity
              factor (see Findings &amp; Policy Recommendations for why that assumption is not invented here).
            </p>
          </div>
          <div style={{ ...CARD, padding: 12, borderLeft: "3px solid #2563eb" }}>
            <p style={{ fontSize: 12.5, fontWeight: 700, color: T.text, margin: "0 0 4px" }}>CCUS: Steel, Cement, Aluminium</p>
            <p style={{ fontSize: 12, color: T.sub, lineHeight: 1.6, margin: 0 }}>
              All three sectors model a CCUS-equipped route, each treated as an independent capacity-ramp constraint
              within its own sector model. None of the 3 models currently represents shared CO₂ transport or storage
              infrastructure (pipelines, saline aquifer storage) as a cross-sector constraint — each sector&apos;s
              CCUS ramp rate is set independently. If a shared national CO₂ transport network were a genuine
              near-term bottleneck, the 3 sectors&apos; CCUS ramp assumptions would be optimistic in combination,
              even where each is individually defensible. This is reported as an open modelling limitation, not a
              resolved finding.
            </p>
          </div>
          <div style={{ ...CARD, padding: 12, borderLeft: "3px solid #ea580c" }}>
            <p style={{ fontSize: 12.5, fontWeight: 700, color: T.text, margin: "0 0 4px" }}>Grid decarbonisation: all 5 sectors</p>
            <p style={{ fontSize: 12, color: T.sub, lineHeight: 1.6, margin: 0 }}>
              Every sector&apos;s electricity-consuming routes (aluminium&apos;s GridPP-Primary, cement and textile&apos;s
              electrified processes, etc.) depend on the same national grid-emission-intensity trajectory. A
              slower-than-assumed pace of power-sector decarbonisation would raise every sector&apos;s indirect
              emissions simultaneously, not just one — this is a shared, correlated risk across all 5 sectors&apos;
              results, not 5 independent uncertainties.
            </p>
          </div>
          <div style={{ ...CARD, padding: 12, borderLeft: "3px solid #db2777" }}>
            <p style={{ fontSize: 12.5, fontWeight: 700, color: T.text, margin: "0 0 4px" }}>Scrap and secondary material: Steel ↔ Aluminium</p>
            <p style={{ fontSize: 12, color: T.sub, lineHeight: 1.6, margin: 0 }}>
              Steel&apos;s Scrap-EAF route and aluminium&apos;s Secondary-Al route both depend on domestic end-of-life
              metal collection infrastructure, but draw on physically distinct material streams (ferrous vs
              non-ferrous scrap) with no shared supply-chain constraint in either model — unlike hydrogen and CCUS,
              this is NOT a genuine competition, despite the superficial similarity of both being &quot;recycling
              levers&quot;. Reported explicitly to avoid a false analogy.
            </p>
          </div>
        </div>
      </Section>

      <p style={{ fontSize: 11, color: T.dim, textAlign: "center", marginTop: 20 }}>
        For live scenario testing with these routes: <Link href="/compare" style={{ color: T.accent }}>Compare page</Link> or any sector&apos;s{" "}
        <Link href="/steel/lab" style={{ color: T.accent }}>Lab</Link>.
      </p>
    </BriefingShell>
  );
}
