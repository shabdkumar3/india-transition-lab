"use client";

import { useParams } from "next/navigation";
import Link from "next/link";
import { Factory, Zap, BookOpen, Workflow, Target, ExternalLink, AlertCircle } from "lucide-react";
import { BriefingShell, Section, Stat, SourceChip, T, CARD, SECTOR_COLORS } from "../../briefing-shell";
import { SECTOR_REFERENCES } from "@/lib/sector-references";
import { INTERVENTIONS, type Intervention } from "@/lib/intervention-registry";
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend, BarChart, Bar, Cell,
} from "recharts";

interface Dossier {
  slug: string; label: string;
  tagline: string;
  profile: {
    prod_2024: string; prod_2070: string; growth: string;
    intensity_2024: string; intensity_2070: string;
    emissions_2070_cps: string; emissions_2070_nzs: string;
  };
  sources: string[];     // REF-IDs
  sources_label: string; // human text
  routes: string[];      // key routes
  trajectory: Array<{ year: number; cps: number; nzs: number }>;
  caveats: string[];
}

// intervention_bars and the dominant-finding callout are DERIVED from
// lib/intervention-registry.ts, not hardcoded per dossier -- removes the
// third copy of this data that used to drift independently (see commit
// "refactor: single-source-of-truth intervention registry").
function interventionBarsFor(sectorLabel: Dossier["label"]): Array<{ id: string; effect: number; label: string }> {
  return INTERVENTIONS.filter(i => i.sector === sectorLabel).map(i => ({
    id: i.id, effect: i.effect2070 ?? 0, label: i.name,
  }));
}
function dominantFor(sectorLabel: Dossier["label"]): { name: string; effect: string; mechanism: string } {
  const candidates = INTERVENTIONS.filter(i => i.sector === sectorLabel && i.effect2070 !== null);
  const d = candidates.reduce((a, b) => Math.abs(b.effect2070!) > Math.abs(a.effect2070!) ? b : a);
  const sign = d.effect2070! > 0 ? "+" : "";
  return {
    name: `${d.id}: ${d.name}`,
    effect: `${sign}${d.effect2070}% 2070 CO₂`,
    mechanism: d.result,
  };
}

const DOSSIERS: Record<string, Dossier> = {
  steel: {
    slug: "steel", label: "Steel",
    tagline: "The flagship sector. Most mature MILP, most interventions live, most complete set of real data.",
    profile: {
      prod_2024: "144.3 Mt", prod_2070: "821 Mt", growth: "5.7×",
      intensity_2024: "2.54 tCO₂/t", intensity_2070: "0.79 tCO₂/t",
      emissions_2070_cps: "645.8 Mt CO₂", emissions_2070_nzs: "51.6 Mt CO₂",
    },
    sources: ["REF-005", "REF-006", "REF-007", "REF-024", "REF-025"],
    sources_label: "IEA 2020 Iron & Steel Roadmap + MoS-CEEW 2024 Greening Steel + CEEW 2026 SME Clusters + BEE CCTS notification + LSE Grantham CCTS analysis",
    routes: ["BF-BOF", "Coal-DRI-EAF", "Coal-DRI-IF", "NG-DRI-EAF", "Scrap-EAF", "H₂-DRI-EAF"],
    trajectory: [
      { year: 2024, cps: 2.53, nzs: 2.47 },
      { year: 2030, cps: 2.44, nzs: 0.76 },
      { year: 2050, cps: 1.63, nzs: 0.24 },
      { year: 2070, cps: 0.79, nzs: 0.06 },
    ],
    caveats: [
      "INT-01 NG-DRI surge is partly a model artefact: no NG supply cap exists (ML-01 flagged, not yet resolved in production backend).",
      "INT-03 assumes simultaneous CCUS rollout across 4 routes from 2030. Realistic deployment would be phased.",
    ],
  },
  cement: {
    slug: "cement", label: "Cement",
    tagline: "Process emissions dominate. CCUS carries the long-run abatement weight, efficiency carries the near-term.",
    profile: {
      prod_2024: "395 Mt", prod_2070: "1,900 Mt", growth: "4.8×",
      intensity_2024: "0.68 tCO₂/t", intensity_2070: "0.32 tCO₂/t",
      emissions_2070_cps: "614.68 Mt CO₂", emissions_2070_nzs: "557.7 Mt CO₂",
    },
    sources: ["REF-008", "REF-009"],
    sources_label: "IEA/WBCSD 2018 Low-Carbon Cement Roadmap + NITI Aayog 2026 Cement Sector Decarbonisation Roadmap",
    routes: ["Coal-OPC", "Coal-Blended", "Coal-LC3", "AltFuel-Blended", "CCUS-Blended"],
    trajectory: [
      { year: 2024, cps: 0.68, nzs: 0.68 },
      { year: 2030, cps: 0.58, nzs: 0.53 },
      { year: 2050, cps: 0.37, nzs: 0.28 },
      { year: 2070, cps: 0.32, nzs: 0.29 },
    ],
    caveats: [
      "Three-way conflict in NITI-attributed 2070 demand (model 1,900 Mt, Vol.4 Table E1 1,985 Mt, Cement Roadmap 2,100 Mt).",
      "INT-04 CCTS price is BORROWED from steel evidence (no India-specific cement price exists).",
      "INT-05 switches demand to NITI Roadmap's own 2,100 Mt — the model is INFEASIBLE under this. Real finding, not a bug.",
    ],
  },
  aluminium: {
    slug: "aluminium", label: "Aluminium",
    tagline: "Electricity-dominated emissions. Scrap is the game-changer. Nuclear is on the roadmap but unsourced.",
    profile: {
      prod_2024: "4.4 Mt", prod_2070: "38 Mt", growth: "8.6×",
      intensity_2024: "15.83 tCO₂/t", intensity_2070: "1.56 tCO₂/t",
      emissions_2070_cps: "59.1 Mt CO₂", emissions_2070_nzs: "43.8 Mt CO₂",
    },
    sources: ["REF-010", "REF-011", "REF-012"],
    sources_label: "CEEW 2024 Al Industry MAC curve + IAI 2021 1.5°C Scenario (global) + NITI Aayog 2026 Al Roadmap",
    routes: ["CoalPP-Primary", "GridPP-Primary", "RE-Primary", "Inert-Anode", "Secondary-Al"],
    trajectory: [
      { year: 2024, cps: 15.83, nzs: 15.83 },
      { year: 2030, cps: 8.81,  nzs: 7.10  },
      { year: 2050, cps: 2.07,  nzs: 1.42  },
      { year: 2070, cps: 1.56,  nzs: 1.15  },
    ],
    caveats: [
      "INT-02 captive nuclear BLOCKED: NITI 2026 names it #2 priority but no capital cost sourced anywhere.",
      "INT-05: secondary aluminium is now CCTS-notified (13 Jan 2026, PIB PRID=2217239), but no intensity target or price exists yet to model — screened out for modelling, not for policy status.",
      "INT-04 assumes imported scrap is bundled in secondary-share figures (scope ambiguity flagged).",
    ],
  },
  fertiliser: {
    slug: "fertiliser", label: "Fertiliser (ammonia)",
    tagline: "Hydrogen feedstock, cost-plus urea subsidy, zero sourced carbon price. Policy signals matter more than tech in this sector.",
    profile: {
      prod_2024: "17.3 Mt NH₃", prod_2070: "39.7 Mt NH₃", growth: "2.3×",
      intensity_2024: "2.35 tCO₂/t NH₃", intensity_2070: "0.11 tCO₂/t NH₃",
      emissions_2070_cps: "4.5 Mt CO₂", emissions_2070_nzs: "3.0 Mt CO₂",
    },
    sources: ["REF-013", "REF-014"],
    sources_label: "IEA 2021 Ammonia Technology Roadmap + CEEW 2024 Economic Feasibility of Green Ammonia for India",
    routes: ["NG-SMR", "Coal-Gasif", "NG-SMR-CCS", "Green-H2", "Biomass-Reform"],
    trajectory: [
      { year: 2024, cps: 2.35, nzs: 2.35 },
      { year: 2030, cps: 1.93, nzs: 1.60 },
      { year: 2050, cps: 0.27, nzs: 0.18 },
      { year: 2070, cps: 0.11, nzs: 0.08 },
    ],
    caveats: [
      "Internal baseline carbon price has no cited India-specific source for fertiliser. CEEW recommends inclusion as forward-looking policy, not description of enacted policy.",
      "Hydrogen supply cap (INT-03) assumes a 50% capacity factor to translate IEA's 25-30 GW figure — stated as assumption, not source-derived.",
      "Urea subsidy asymmetry (INT-04) is most India-distinctive finding but requires LP objective restructure to implement.",
    ],
  },
  textile: {
    slug: "textile", label: "Textile",
    tagline: "Process heat below 200°C. Electrification is the destination; procurement is the lever. Heat pumps left on the table.",
    profile: {
      prod_2024: "8.4 Mt fibre", prod_2070: "61 Mt fibre", growth: "7.3×",
      intensity_2024: "3.33 tCO₂/t", intensity_2070: "0.12 tCO₂/t",
      emissions_2070_cps: "7.5 Mt CO₂", emissions_2070_nzs: "1.1 Mt CO₂",
    },
    sources: ["REF-015", "REF-016"],
    sources_label: "GEI/Aii 2025 Low-Carbon Thermal Roadmap (India-specific) + World Bank 2025 EE&D Note (Pakistan — used only for generic background)",
    routes: ["Coal-Conventional", "Gas-Transition", "Biomass-Cogen", "RE-Electrified", "Green-H2-Steam", "Circular-Fibre"],
    trajectory: [
      { year: 2024, cps: 3.33, nzs: 3.33 },
      { year: 2030, cps: 1.57, nzs: 1.10 },
      { year: 2050, cps: 0.29, nzs: 0.11 },
      { year: 2070, cps: 0.12, nzs: 0.02 },
    ],
    caveats: [
      "Second source is Pakistan-specific (World Bank 2025). Used only for generic thermal-process background, never for India-calibrated numbers.",
      "INT-01 heat pump route is paper-only: electricity intensity would be DERIVED from GEI's reported COP range, not sourced directly from vendor data.",
      "INT-03 CBAM price is cross-country modelling convenience, not India-specific. Weakest-evidenced case.",
    ],
  },
};

export default function SectorDossierPage() {
  const params = useParams();
  const slug = String(params?.id ?? "steel");
  const d = DOSSIERS[slug];

  if (!d) {
    return (
      <BriefingShell title="Sector Dossier" subtitle="Not found">
        <Section title="Sector not recognised"><p>Try: steel · cement · aluminium · fertiliser · textile.</p></Section>
      </BriefingShell>
    );
  }

  const refs = SECTOR_REFERENCES[d.label.split(" ")[0]] ?? [];
  const interventionBars = interventionBarsFor(d.label);
  const dominant = dominantFor(d.label);

  return (
    <BriefingShell
      title={`${d.label} Dossier`}
      subtitle={d.tagline}
    >
      {/* Profile */}
      <Section id="profile" icon={<Factory size={16} color={SECTOR_COLORS[slug]} />} title="Sector profile">
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
          <Stat label="Production 2024" value={d.profile.prod_2024} />
          <Stat label="Production 2070" value={d.profile.prod_2070} unit={`(${d.profile.growth} growth)`} />
          <Stat label="Intensity 2024" value={d.profile.intensity_2024} />
          <Stat label="Intensity 2070 CPS" value={d.profile.intensity_2070} color={SECTOR_COLORS[slug]} />
          <Stat label="Emissions 2070 CPS" value={d.profile.emissions_2070_cps} />
          <Stat label="Emissions 2070 NZS" value={d.profile.emissions_2070_nzs} color="#16a34a" />
        </div>
      </Section>

      {/* Trajectory */}
      <Section id="trajectory" icon={<Workflow size={16} color={SECTOR_COLORS[slug]} />} title="CO₂ intensity trajectory"
        subtitle={`${d.label} CPS vs NZS over 2024-2070.`}>
        <ResponsiveContainer width="100%" height={240}>
          <LineChart data={d.trajectory}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.06)" />
            <XAxis dataKey="year" tick={{ fontSize: 11, fill: T.dim }} />
            <YAxis tick={{ fontSize: 11, fill: T.dim }} label={{ value: "tCO₂/unit", angle: -90, position: "insideLeft", style: { fontSize: 10, fill: T.dim } }} />
            <Tooltip contentStyle={{ background: "#fff", border: `1px solid ${T.border}`, borderRadius: 6, fontSize: 12 }} />
            <Legend wrapperStyle={{ fontSize: 11 }} />
            <Line type="monotone" dataKey="cps" stroke={SECTOR_COLORS[slug]} strokeWidth={2.5} dot={{ r: 4 }} name="CPS" />
            <Line type="monotone" dataKey="nzs" stroke="#16a34a" strokeWidth={2.5} strokeDasharray="5 3" dot={{ r: 4 }} name="NZS" />
          </LineChart>
        </ResponsiveContainer>
      </Section>

      {/* Interventions tornado */}
      <Section id="interventions" icon={<Target size={16} color={SECTOR_COLORS[slug]} />} title="Intervention results"
        subtitle="Each intervention's 2070 CO₂ effect vs RUN-0. Green = emissions fall, red = rise.">
        <ResponsiveContainer width="100%" height={240}>
          <BarChart data={interventionBars} layout="vertical" margin={{ top: 4, right: 50, left: 8, bottom: 4 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.06)" horizontal={false} />
            <XAxis type="number" tick={{ fontSize: 11, fill: T.dim }} unit="%" />
            <YAxis type="category" dataKey="id" width={60} tick={{ fontSize: 11, fill: T.sub }} />
            <Tooltip contentStyle={{ background: "#fff", border: `1px solid ${T.border}`, borderRadius: 6, fontSize: 12 }}
              formatter={(val: unknown, _n: unknown, item) => {
                const label = (item?.payload as { label?: string } | undefined)?.label ?? "";
                return [`${val}%`, label];
              }} />
            <Bar dataKey="effect" radius={[0, 4, 4, 0]}>
              {interventionBars.map((b, i) => (
                <Cell key={i} fill={b.effect < 0 ? "#16a34a" : b.effect > 0 ? "#dc2626" : T.muted} />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
        <Link href="/briefing/interventions" style={{ display: "inline-block", marginTop: 8, fontSize: 12, color: T.accent, textDecoration: "none", fontWeight: 600 }}>
          See full mechanism + evidence for each →
        </Link>
      </Section>

      {/* Dominant finding */}
      <Section id="dominant" icon={<Zap size={16} color={SECTOR_COLORS[slug]} />} title="Dominant finding">
        <div style={{ padding: 14, borderLeft: `3px solid ${SECTOR_COLORS[slug]}`, background: T.bg, borderRadius: 6 }}>
          <h3 style={{ fontSize: 14, fontWeight: 700, color: T.text, margin: "0 0 4px" }}>{dominant.name}</h3>
          <p style={{ fontSize: 18, fontWeight: 800, color: SECTOR_COLORS[slug], margin: "0 0 8px" }}>{dominant.effect}</p>
          <p style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.6, margin: 0 }}>{dominant.mechanism}</p>
        </div>
      </Section>

      {/* Sources used */}
      <Section id="sources" icon={<BookOpen size={16} color={SECTOR_COLORS[slug]} />} title="Primary sources used"
        subtitle={d.sources_label}>
        <div style={{ display: "flex", gap: 6, flexWrap: "wrap", marginBottom: 12 }}>
          {d.sources.map(r => <SourceChip key={r} id={r} />)}
        </div>
        <p style={{ fontSize: 11.5, color: T.muted, lineHeight: 1.6 }}>
          Full reference list for {d.label}: <b>{refs.length} entries</b>. See the <Link href="/briefing/sources" style={{ color: T.accent }}>Sources page</Link> for the browsable library.
        </p>
      </Section>

      {/* Caveats */}
      <Section id="caveats" icon={<AlertCircle size={16} color="#b45309" />} title="Caveats & scope limits">
        <ul style={{ fontSize: 12.5, color: T.sub, lineHeight: 1.8, paddingLeft: 20, margin: 0 }}>
          {d.caveats.map((c, i) => <li key={i}>{c}</li>)}
        </ul>
      </Section>

      {/* Lab link */}
      <div style={{ ...CARD, padding: 16, display: "flex", alignItems: "center", gap: 12 }}>
        <Zap size={20} color={SECTOR_COLORS[slug]} />
        <div style={{ flex: 1 }}>
          <b style={{ fontSize: 13, color: T.text }}>Run this sector live</b>
          <p style={{ fontSize: 11.5, color: T.muted, margin: "2px 0 0" }}>Open the full Lab with all parameters — CPS/NZS toggle, intervention sliders, live solve.</p>
        </div>
        <Link href={`/${d.slug}/lab`} style={{
          padding: "8px 16px", background: SECTOR_COLORS[slug], color: "#fff", borderRadius: 7,
          fontSize: 12, fontWeight: 700, textDecoration: "none", display: "flex", alignItems: "center", gap: 6,
        }}>
          Open {d.label} Lab <ExternalLink size={12} />
        </Link>
      </div>
    </BriefingShell>
  );
}
