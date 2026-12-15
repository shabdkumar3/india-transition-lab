"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  Home, AlertCircle, Library, BookOpenCheck, Workflow, Cpu, Zap, ListChecks,
  Lightbulb, Factory, GraduationCap, Landmark, FlaskConical, BookMarked,
} from "lucide-react";

export const T = {
  text: "#23261f", sub: "#474c44", muted: "#7a7e74", dim: "#a8ada5",
  border: "#e8e5de", card: "#ffffff", bg: "#f7f6f2", accent: "#2563eb",
};

export const CARD: React.CSSProperties = {
  background: T.card, border: `1px solid ${T.border}`, borderRadius: 10,
  boxShadow: "0 1px 3px rgba(0,0,0,0.04)",
};

export const SECTOR_COLORS: Record<string, string> = {
  steel: "#2563eb", cement: "#ea580c", aluminium: "#0284c7",
  textile: "#db2777", fertiliser: "#65a30d",
};

// Grouped by the project's 11-chapter research structure. Multiple pages
// can serve one chapter (e.g. Chapter 6 covers both the live Results page
// and the 5 Sector Dossiers); grouping is for navigation only and does
// not imply a separate file per sub-item beyond what already exists.
const CHAPTERS: { n: number; chapter: string; pages: { href: string; label: string; Icon: typeof Home }[] }[] = [
  { n: 1, chapter: "Research Overview", pages: [
    { href: "/briefing", label: "Overview", Icon: Home },
  ]},
  { n: 2, chapter: "India & the Transition Challenge", pages: [
    { href: "/briefing/problem", label: "National Context", Icon: AlertCircle },
  ]},
  { n: 3, chapter: "Published Pathways & Research Gaps", pages: [
    { href: "/briefing/sources", label: "Evidence Library", Icon: Library },
  ]},
  { n: 4, chapter: "Sector & Technology Assessment", pages: [
    { href: "/briefing/framework", label: "Technology Framework", Icon: Workflow },
  ]},
  { n: 5, chapter: "Data & Model Methodology", pages: [
    { href: "/briefing/methodology", label: "Methodology", Icon: BookOpenCheck },
  ]},
  { n: 6, chapter: "Sector Laboratories", pages: [
    { href: "/briefing/results", label: "Live Results", Icon: Zap },
    { href: "/briefing/sector", label: "Sector Dossiers", Icon: Factory },
  ]},
  { n: 7, chapter: "Interventions & Scenario Builder", pages: [
    { href: "/briefing/interventions", label: "Interventions Explorer", Icon: ListChecks },
  ]},
  { n: 8, chapter: "Financial & Feasibility Assessment", pages: [
    { href: "/briefing/financial", label: "Financial Assessment", Icon: Landmark },
  ]},
  { n: 9, chapter: "Validation & Uncertainty", pages: [
    { href: "/briefing/validation", label: "Validation", Icon: FlaskConical },
  ]},
  { n: 10, chapter: "Findings & Policy Recommendations", pages: [
    { href: "/briefing/findings", label: "Findings & Policy", Icon: Lightbulb },
  ]},
  { n: 11, chapter: "Thesis Repository", pages: [
    { href: "/briefing/thesis-repository", label: "Repository", Icon: BookMarked },
    { href: "/briefing/glossary", label: "Glossary", Icon: GraduationCap },
  ]},
];
const PAGES = CHAPTERS.flatMap(c => c.pages);

export function BriefingShell({ title, subtitle, children }:
  { title: string; subtitle: string; children: React.ReactNode }) {
  const pathname = usePathname();
  return (
    <div style={{ background: T.bg, minHeight: "100vh" }}>
      <header style={{ background: T.card, borderBottom: `1px solid ${T.border}`, position: "sticky", top: 0, zIndex: 50 }}>
        <div className="max-w-screen-2xl mx-auto px-6">
          <div className="flex items-center h-12 gap-4">
            <Link href="/" style={{ display: "flex", alignItems: "center", gap: 10, textDecoration: "none" }}>
              <div style={{
                width: 26, height: 26, borderRadius: 7,
                background: "linear-gradient(135deg, #1e3a5f, #2563eb)",
                display: "flex", alignItems: "center", justifyContent: "center",
              }}>
                <span style={{ color: "#fff", fontWeight: 900, fontSize: 9 }}>IN</span>
              </div>
              <div style={{ lineHeight: 1.2 }}>
                <div style={{ fontSize: 13, fontWeight: 700, color: T.text }}>India Transition Lab</div>
                <div style={{ fontSize: 9, letterSpacing: "0.1em", textTransform: "uppercase", color: T.dim }}>Project Briefing</div>
              </div>
            </Link>
            <div style={{ flex: 1 }} />
            <Link href="/" style={{ fontSize: 12, color: T.muted, textDecoration: "none", padding: "5px 10px" }}>← All Sectors</Link>
            <Link href="/compare" style={{ fontSize: 12, color: T.muted, textDecoration: "none", padding: "5px 10px" }}>Compare</Link>
            <Link href="/methodology" style={{ fontSize: 12, color: T.muted, textDecoration: "none", padding: "5px 10px" }}>Docs</Link>
          </div>
        </div>
      </header>

      <div style={{ background: T.card, borderBottom: `1px solid ${T.border}`, position: "sticky", top: 48, zIndex: 40 }}>
        <div className="max-w-screen-2xl mx-auto px-6">
          <div style={{ display: "flex", alignItems: "center", height: 44, gap: 12 }}>
            <div style={{ width: 3, height: 20, borderRadius: 2, background: T.accent }} />
            <span style={{ fontSize: 13, fontWeight: 700, color: T.text }}>{title}</span>
            <span style={{ color: T.border }}>·</span>
            <span style={{ fontSize: 11, color: T.muted }}>{subtitle}</span>
          </div>
        </div>
      </div>

      <div style={{
        maxWidth: 1400, margin: "0 auto", padding: "20px 24px 60px",
        display: "grid", gridTemplateColumns: "220px 1fr", gap: 20, alignItems: "start",
      }}>
        <nav style={{ ...CARD, padding: "12px 8px", position: "sticky", top: 108, maxHeight: "calc(100vh - 128px)", overflowY: "auto" }}>
          {CHAPTERS.map(c => (
            <div key={c.n} style={{ marginBottom: 10 }}>
              <p style={{
                fontSize: 9, fontWeight: 700, letterSpacing: "0.04em", color: T.dim,
                margin: "0 0 3px", padding: "0 10px 0 8px", display: "flex", gap: 5,
              }}>
                <span style={{ color: T.accent, fontWeight: 800 }}>{c.n}.</span>
                <span style={{ textTransform: "uppercase" }}>{c.chapter}</span>
              </p>
              {c.pages.map(p => {
                const active = p.href === "/briefing" ? pathname === p.href :
                               pathname === p.href || pathname.startsWith(p.href + "/");
                return (
                  <Link key={p.href} href={p.href}
                    style={{
                      display: "flex", alignItems: "center", gap: 8,
                      fontSize: 12, textDecoration: "none",
                      padding: "6px 10px 6px 20px", borderRadius: 6,
                      background: active ? `${T.accent}15` : "transparent",
                      color: active ? T.accent : T.muted, fontWeight: active ? 600 : 500,
                      transition: "background 120ms",
                    }}>
                    <p.Icon size={13} />
                    {p.label}
                  </Link>
                );
              })}
            </div>
          ))}
        </nav>

        <div>{children}</div>
      </div>
    </div>
  );
}

export function Section({ id, icon, title, subtitle, children }: {
  id?: string; icon?: React.ReactNode; title: string; subtitle?: string;
  children: React.ReactNode;
}) {
  return (
    <div id={id} style={{ ...CARD, padding: 20, marginBottom: 16, scrollMarginTop: 108 }}>
      <div style={{ display: "flex", alignItems: "center", gap: 8, marginBottom: subtitle ? 4 : 12 }}>
        {icon}
        <h2 style={{ fontSize: 15, fontWeight: 700, color: T.text, margin: 0 }}>{title}</h2>
      </div>
      {subtitle && <p style={{ fontSize: 12, color: T.muted, lineHeight: 1.5, margin: "0 0 14px", paddingLeft: icon ? 24 : 0 }}>{subtitle}</p>}
      {children}
    </div>
  );
}

export function Stat({ label, value, unit, color }:
  { label: string; value: string | number; unit?: string; color?: string }) {
  return (
    <div style={{ padding: "10px 14px", borderRadius: 8, background: T.bg, border: `1px solid ${T.border}`, minWidth: 140 }}>
      <p style={{ fontSize: 9, fontWeight: 700, letterSpacing: "0.1em", textTransform: "uppercase", color: T.dim, margin: "0 0 3px" }}>{label}</p>
      <p style={{ fontSize: 18, fontWeight: 700, color: color || T.text, margin: 0, lineHeight: 1.2 }}>
        {value}{unit && <span style={{ fontSize: 11, fontWeight: 500, color: T.muted, marginLeft: 3 }}>{unit}</span>}
      </p>
    </div>
  );
}

export function SourceChip({ id, label }: { id: string; label?: string }) {
  return (
    <Link href={`/briefing/sources#${id}`}
      style={{
        display: "inline-block", padding: "2px 8px", borderRadius: 4,
        fontSize: 10, fontFamily: "monospace", fontWeight: 600,
        background: `${T.accent}12`, color: T.accent, textDecoration: "none",
        marginRight: 4,
      }}>
      {label || id}
    </Link>
  );
}
