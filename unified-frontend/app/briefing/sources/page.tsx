"use client";

import { useState, useMemo } from "react";
import { Library, Filter, ExternalLink, AlertTriangle } from "lucide-react";
import { BriefingShell, Section, Stat, T, CARD, SECTOR_COLORS } from "../briefing-shell";
import { SOURCES, EXTERNAL_SOURCES, GAPS } from "@/lib/briefing-data";
import {
  PieChart, Pie, Cell, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip,
  ResponsiveContainer, Legend,
} from "recharts";

const CATEGORY_COLORS: Record<string, string> = {
  "Government": "#2563eb",
  "International agency": "#0284c7",
  "Academic / research institute": "#16a34a",
  "Industry association": "#ea580c",
  "Project internal": "#7a7e74",
};

function detectCategory(s: typeof SOURCES[number]): string {
  const i = (s.institution || "").toLowerCase();
  if (i.includes("niti") || i.includes("ministry") || i.includes("government") || i.includes("bee") || i.includes("mnre") || i.includes("cea")) return "Government";
  if (i.includes("iea") || i.includes("world bank") || i.includes("irena") || i.includes("world business council")) return "International agency";
  if (i.includes("ceew") || i.includes("lse") || i.includes("grantham")) return "Academic / research institute";
  if (i.includes("iai") || i.includes("wbcsd") || i.includes("gei") || i.includes("apparel")) return "Industry association";
  if (i.includes("project")) return "Project internal";
  return "Academic / research institute";
}

const SECTORS = ["Steel", "Cement", "Aluminium", "Fertiliser", "Textiles", "Cross-sector"];

export default function SourcesPage() {
  const [sectorFilter, setSectorFilter] = useState<string | null>(null);
  const [catFilter, setCatFilter] = useState<string | null>(null);
  const [query, setQuery] = useState("");

  const enriched = useMemo(() => SOURCES.map(s => ({ ...s, _cat: detectCategory(s) })), []);

  const filtered = useMemo(() => enriched.filter(s => {
    if (sectorFilter && s.sector !== sectorFilter) return false;
    if (catFilter && s._cat !== catFilter) return false;
    if (query && !(`${s.title} ${s.institution}`.toLowerCase().includes(query.toLowerCase()))) return false;
    return true;
  }), [enriched, sectorFilter, catFilter, query]);

  const byCategory = useMemo(() => {
    const counts: Record<string, number> = {};
    enriched.forEach(s => { counts[s._cat] = (counts[s._cat] || 0) + 1; });
    return Object.entries(counts).map(([name, value]) => ({ name, value }));
  }, [enriched]);

  const bySector = useMemo(() => {
    const counts: Record<string, number> = {};
    enriched.forEach(s => { counts[s.sector] = (counts[s.sector] || 0) + 1; });
    return Object.entries(counts).map(([sector, count]) => ({ sector, count }))
      .sort((a, b) => b.count - a.count);
  }, [enriched]);

  return (
    <BriefingShell
      title="Sources"
      subtitle={`${EXTERNAL_SOURCES.length} externally published reports from NITI Aayog, IEA, CEEW, IAI, MoS, World Bank, GEI/Aii, plus ${SOURCES.length - EXTERNAL_SOURCES.length} internal project documents — the full library.`}
    >
      <Section id="overview" icon={<Library size={16} color={T.accent} />} title="Why 2–3 primary sources per sector">
        <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.7, margin: "0 0 10px" }}>
          Following the research methodology: no more than three primary sources per sector, so triangulation
          stays tractable. Each sector&apos;s 2-3 sources are read in full, their data extracted, and their
          assumptions compared horizontally. Beyond that, extra sources add volume without proportionate insight.
        </p>
        <p style={{ fontSize: 13, color: T.sub, lineHeight: 1.7, margin: 0 }}>
          The three slots fill a specific triangle: one <b>government</b> source (NITI Aayog roadmaps, India
          perspective, policy anchor), one <b>international agency</b> source (IEA / World Bank, global benchmarks),
          and one <b>academic / sector-association</b> source (CEEW, IAI, GEI/Aii, techno-economic depth).
        </p>
      </Section>

      <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginBottom: 16 }}>
        <Stat label="External sources" value={EXTERNAL_SOURCES.length} />
        <Stat label="Internal project docs" value={SOURCES.length - EXTERNAL_SOURCES.length} color="#7a7e74" />
        <Stat label="Sector-specific" value={enriched.filter(s => s.sector !== "Cross-sector" && s.sector !== "All five").length} />
        <Stat label="Government" value={enriched.filter(s => s._cat === "Government").length} />
        <Stat label="International agency" value={enriched.filter(s => s._cat === "International agency").length} />
        <Stat label="Academic" value={enriched.filter(s => s._cat === "Academic / research institute").length} />
      </div>

      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16, marginBottom: 16 }}>
        <Section icon={<Library size={16} color={T.accent} />} title="Sources by category">
          <ResponsiveContainer width="100%" height={240}>
            <PieChart>
              <Pie data={byCategory} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={85}
                label={(entry) => `${entry.value}`}>
                {byCategory.map((d, i) => (
                  <Cell key={i} fill={CATEGORY_COLORS[d.name] || T.muted} />
                ))}
              </Pie>
              <Tooltip contentStyle={{ background: "#fff", border: `1px solid ${T.border}`, borderRadius: 6, fontSize: 12 }} />
              <Legend wrapperStyle={{ fontSize: 10.5, color: T.muted }} />
            </PieChart>
          </ResponsiveContainer>
        </Section>

        <Section icon={<Library size={16} color={T.accent} />} title="Sources by sector">
          <ResponsiveContainer width="100%" height={240}>
            <BarChart data={bySector} layout="vertical" margin={{ top: 4, right: 20, left: 8, bottom: 4 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.06)" horizontal={false} />
              <XAxis type="number" tick={{ fontSize: 11, fill: T.dim }} />
              <YAxis type="category" dataKey="sector" width={90} tick={{ fontSize: 11, fill: T.sub }} />
              <Tooltip contentStyle={{ background: "#fff", border: `1px solid ${T.border}`, borderRadius: 6, fontSize: 12 }} />
              <Bar dataKey="count" fill={T.accent} radius={[0, 4, 4, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </Section>
      </div>

      <Section id="research-gaps" icon={<AlertTriangle size={16} color="#b45309" />} title="Research gap identification"
        subtitle={`${GAPS.length} documented gaps, inconsistencies or absences found while triangulating the sources above against each other and against this project's own model — reported individually, not just counted.`}>
        <div style={{ display: "flex", flexDirection: "column", gap: 10 }}>
          {GAPS.map(g => (
            <div key={g.id} style={{ ...CARD, padding: 12, borderLeft: `3px solid #b45309` }}>
              <div style={{ display: "flex", gap: 8, alignItems: "baseline", marginBottom: 6 }}>
                <code style={{ fontSize: 10.5, color: T.dim, fontWeight: 700 }}>{g.id}</code>
                <p style={{ fontSize: 12.5, fontWeight: 700, color: T.text, margin: 0 }}>{g.topic}</p>
                <span style={{ fontSize: 10, color: T.muted, marginLeft: "auto" }}>{g.sector}</span>
              </div>
              <p style={{ fontSize: 11.5, color: T.sub, lineHeight: 1.6, margin: "0 0 4px" }}><b>What the sources report:</b> {g.what_sources_report}</p>
              <p style={{ fontSize: 11.5, color: T.muted, lineHeight: 1.6, margin: 0 }}><b>What is absent:</b> {g.what_is_absent}</p>
            </div>
          ))}
        </div>
      </Section>

      {/* Filter bar */}
      <Section id="list" icon={<Filter size={16} color={T.accent} />} title="Browse all sources"
        subtitle="Filter by sector, category, or search by title / institution.">
        <div style={{ display: "flex", gap: 8, flexWrap: "wrap", marginBottom: 12, alignItems: "center" }}>
          <input placeholder="Search title or institution…" value={query} onChange={e => setQuery(e.target.value)}
            style={{ padding: "6px 10px", fontSize: 12, border: `1px solid ${T.border}`, borderRadius: 6, flex: "1 1 200px", minWidth: 180 }} />
          <select value={sectorFilter || ""} onChange={e => setSectorFilter(e.target.value || null)}
            style={{ padding: "6px 10px", fontSize: 12, border: `1px solid ${T.border}`, borderRadius: 6 }}>
            <option value="">All sectors</option>
            {SECTORS.map(s => <option key={s} value={s}>{s}</option>)}
            <option value="All five">All five</option>
          </select>
          <select value={catFilter || ""} onChange={e => setCatFilter(e.target.value || null)}
            style={{ padding: "6px 10px", fontSize: 12, border: `1px solid ${T.border}`, borderRadius: 6 }}>
            <option value="">All categories</option>
            {Object.keys(CATEGORY_COLORS).map(c => <option key={c} value={c}>{c}</option>)}
          </select>
          <span style={{ fontSize: 11, color: T.dim }}>{filtered.length} of {SOURCES.length}</span>
        </div>

        <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
          {filtered.map(s => (
            <div id={s.id} key={s.id} style={{
              ...CARD, padding: 14, borderLeft: `3px solid ${CATEGORY_COLORS[s._cat] || T.muted}`,
              scrollMarginTop: 108,
            }}>
              <div style={{ display: "flex", gap: 10, alignItems: "flex-start", flexWrap: "wrap" }}>
                <code style={{ fontSize: 11, color: T.dim, fontWeight: 600 }}>{s.id}</code>
                <h3 style={{ fontSize: 13, fontWeight: 700, color: T.text, margin: 0, flex: 1, lineHeight: 1.3 }}>
                  {s.title}
                </h3>
                <span style={{
                  fontSize: 10, fontWeight: 600, padding: "2px 7px", borderRadius: 4,
                  background: `${CATEGORY_COLORS[s._cat] || T.muted}18`, color: CATEGORY_COLORS[s._cat] || T.muted,
                }}>{s._cat}</span>
              </div>
              <div style={{ display: "flex", gap: 10, fontSize: 11.5, color: T.muted, marginTop: 6, flexWrap: "wrap" }}>
                <span><b>Institution:</b> {s.institution}</span>
                {s.year && <span><b>Year:</b> {s.year}</span>}
                {s.sector && <span style={{ color: s.sector !== "Cross-sector" && s.sector !== "All five" ? SECTOR_COLORS[s.sector.toLowerCase().replace("s", "")] : T.muted, fontWeight: 600 }}>
                  {s.sector}
                </span>}
                {s.geography && <span>Geography: {s.geography}</span>}
                {s.scope && <span>Scope: {s.scope}</span>}
                {s.url && s.url !== "nan" && (
                  <a href={s.url} target="_blank" rel="noopener noreferrer"
                    style={{ color: T.accent, textDecoration: "none", display: "inline-flex", alignItems: "center", gap: 3 }}>
                    <ExternalLink size={10} /> original
                  </a>
                )}
              </div>
            </div>
          ))}
        </div>
      </Section>
    </BriefingShell>
  );
}
