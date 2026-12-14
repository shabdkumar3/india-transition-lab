# ITL Research System — Implementation Plan & Progress Tracker

**Status as of this entry: ACTIVE DEVELOPMENT. This file is the single source of**
**truth for what's done, what's in progress, what's verified, and what's blocked.**
**Read this file first in any new session before touching `/briefing`.**

---

## 0. Governing decisions (locked in by user, 2026-12-14)

- Full 11-chapter architecture, NOT phase-gated on per-phase approval.
- Target ~35-45 pages total, NOT 139 separate views. Consolidate aggressively.
  Single authoritative location per data type (see §2 Content Ownership).
- Working title: **"India's Industrial Transition towards Net Zero 2070"**
  Subtitle: *"An Integrated Assessment of Technology Pathways, Policy
  Interventions, Resource Constraints and Financial Implications"*
  — both must be centrally configurable (one constant, not hardcoded per page).
- 5 manuscripts (steel + 4 sector papers) = INTERNAL research documents.
  NEVER cite as independent external evidence. Only use to reconstruct
  experiment design / assumptions / outputs, always traced back to the
  REAL external publication underneath.
- Every external claim must trace to actual source PDF (page/table/figure),
  verified by reading the actual PDF, not assumed from the manuscripts.
- Presentation Mode (dedicated guided walkthrough UI): HELD OFF per
  explicit user instruction 2026-12-14 ("presentation alahg se mat banao
  abhi"). Do not build this yet.
- Target: presentation-ready by 25 Dec 2026 (buffer before early-Jan 2027
  presentation). Not a hard page-count deadline — correctness over coverage.
- Deployment: rebuild in place, preserve existing URLs/functionality,
  verify via build+browser before each push, keep git history as the
  recoverable snapshot (no separate branch infrastructure needed given
  this is a solo-dev single-remote repo — git log IS the snapshot history).

---

## 1. Chapter structure (11 chapters, consolidating the original 14-module brief)

| # | Chapter | Route | Consolidates modules |
|---|---|---|---|
| 1 | Research Overview | `/briefing` | A (overview, objectives, scope, contribution) |
| 2 | India & the Transition Challenge | `/briefing/national` | B (all 7 sub-pages → 1 page, tabbed) |
| 3 | Published Pathways & Research Gaps | `/briefing/literature` | C (7 sub-pages → 1 page w/ tabs: Library, Model Comparison, Assumptions, Tech Coverage, Gaps, Evidence Quality, Synthesis) |
| 4 | Sector & Technology Assessment | `/briefing/sectors-technology` | D + F (selection methodology, subsector mapping, technology atlas) |
| 5 | Data & Model Methodology | `/briefing/methodology` | E + G (data layers, parameter DB, harmonisation, MILP formulation, solver demo) — data explorer may be its own page given data volume |
| 6 | Sector Laboratories | `/briefing/sector/[id]` | H (5 dossiers, each internally tabbed: Overview/Baseline/Interventions/Finance/Validation/Findings — NOT 12 separate pages × 5) |
| 7 | Interventions & Scenario Builder | `/briefing/interventions` | I + J (registry + individual deep-dive via expand, + scenario/combination builder as a tab) |
| 8 | Financial & Feasibility Assessment | `/briefing/finance` | K (consolidated — cross-sector + per-sector via filter, not separate pages) |
| 9 | Validation & Uncertainty | `/briefing/validation` | L (calibration, benchmarking, sensitivity, uncertainty, reproducibility — tabbed) |
| 10 | Findings & Policy Recommendations | `/briefing/findings` | M (cross-sector dashboard, resource competition, findings, recommendations, roadmap) |
| 11 | Thesis Repository | `/briefing/repository` | N (figure export, code annexure, dataset export, bibliography, archive) |

Plus: `/briefing/sources` stays as the **Evidence Library** (authoritative
citation store — chapter 3 links into it, doesn't duplicate it).

**Total: ~11 chapter routes + 5 sector dynamic routes + sources = ~17 route
files, each internally richer (tabs/panels) rather than split into dozens
of thin pages.** This is how we hit "35-45 pages of content" without 139
files — tabs count as pages for research-depth purposes, not for file count.

---

## 2. Content ownership (single source of truth — CRITICAL, prevents duplication)

| Information | Authoritative location | File |
|---|---|---|
| Publications/citations | Evidence Library | `lib/briefing-data.ts` → `SOURCES[]` |
| Parameters/data points | Data Explorer (within Methodology) | `lib/briefing-data.ts` → `DATA_POINTS[]` |
| Research gaps | Literature chapter | `lib/briefing-data.ts` → `GAPS[]` |
| Technology specs | Sector & Technology Assessment | NEW: `lib/technology-atlas.ts` |
| Mathematical equations | Methodology chapter | NEW: `lib/model-formulation.ts` |
| Sector baseline/intervention results | Sector Laboratories | NEW: `lib/intervention-registry.ts` (replaces hardcoded arrays duplicated across `interventions/page.tsx`, `findings/page.tsx`, `sector/[id]/page.tsx`) |
| Scenario/combined runs | Scenario Builder (tab in ch.7) | Calls real backend live, no hardcoded duplicate |
| Financial data | Finance chapter | NEW: `lib/financial-data.ts` (built from what sector papers + sources actually contain, gaps flagged) |
| Model version/run provenance | Validation chapter | NEW: `lib/validation-data.ts` |

**Action: the current 3 pages (`interventions/page.tsx`, `findings/page.tsx`,
`sector/[id]/page.tsx`) each hardcode their own copy of the 25 interventions
with slightly different numbers. This is the exact duplication problem.
MUST consolidate into `lib/intervention-registry.ts` as the single source,
imported everywhere. This is Phase 0/1 work, high priority.**

---

## 3. Phase 0 — Correctness audit (IN PROGRESS)

### 3.1 Numerical discrepancies to resolve

| # | Issue | Status | Resolution |
|---|---|---|---|
| 1 | Steel NZS 2070: dossier ~104 Mt vs live 51.6 Mt | 🔲 TODO | Re-run live, diff config, reconcile |
| 2 | Cement CPS 2070: dossier 614.7 vs live 703.2 | 🔲 TODO | Re-run live, diff config, reconcile |
| 3 | Intervention count: site says "24", registry has 25 | 🔲 TODO | Fix display count everywhere to 25 |
| 4 | Fertiliser INT-05: "+341.5%... triples" — math says ~4.4× not 3× | 🔲 TODO | Fix wording: "+341.5% (final emissions ~4.4x baseline)" |
| 5 | Cement efficiency: dossier says 14%, manuscript says 10%/11.4% | 🔲 TODO | Match manuscript exactly |
| 6 | Textile 2070: some places -52.11%, should check vs -66.2% (different milestone) | 🔲 TODO | Audit, label which year each % refers to |
| 7 | CCTS scope: site claims aluminium/textile outside CCTS; user says Jan 2026 PIB notification includes secondary aluminium + textiles | 🔲 TODO — must verify against real notification | **CRITICAL — do not change claim until source verified** |
| 8 | MILP formulation shown as multi-year aggregate; actual code is annual LP/MILP solved year-by-year | 🔲 TODO | Rewrite methodology math page to match `optimization/model.py` structure |
| 9 | Internal docs (PROJECT_STATE.md, sectors.ts) counted in source register as if external | 🔲 TODO | Remove REF-020/021/022 from "external sources" count; keep as internal-only tagged |

### 3.2 Jargon to remove (dev-facing language → academic language)

Find-and-replace across all `/briefing/*` pages:
- "26 REAL sources" → "26 cited sources" / just the number
- "No AI-generated citations" → DELETE
- "Hit the real solver" / "Not mock data" → "Execute live scenario"
- "Nothing invented" → "Evidence Gaps and Data Limitations" (reframe as a section, not a boast)
- "What this proves" → "Interpretation"
- "Supervisor's own..." / "sir ki transcript" references → DELETE (never reference internal conversations in evaluator-facing copy)
- "Honestly refused/screened out" → "Excluded — insufficient evidence" (keep the finding, drop the tone)
- "Live in Lab" / "Paper only" → "Implemented" / "Documented analysis, not yet executed"

---

## 4. What's DONE (from the original single-page build, being superseded)

- `lib/briefing-data.ts` — 26 sources, 98 data points, 8 gaps extracted from
  `reference_data_workflow/*.xlsx`. KEEP as the Evidence Library base, but
  audit entries REF-020/021/022 (internal docs miscounted as external).
- `lib/sector-references.ts` — 119 raw citations extracted from the 5
  manuscripts' reference lists. KEEP as a cross-check source, but these are
  manuscript bibliographies, NOT independently verified — each entry needs
  checking against `SOURCES[]` (deduped) before being treated as authoritative.
- 10 pages built (`/briefing`, `/problem`, `/sources`, `/methodology`,
  `/framework`, `/results`, `/interventions`, `/findings`, `/sector[/id]`,
  `/glossary`) — ALL SUPERSEDED by the 11-chapter consolidation above.
  Being restructured, not deleted outright until replacements are live.

## 5. What's NEXT (in order)

1. Build `lib/intervention-registry.ts` — single source for all 25 interventions,
   reconciled against the 5 manuscripts directly (not the already-duplicated page data).
2. Read actual source PDFs (local files in `reference_data_workflow/sources/`)
   to verify every externally-attributed number before it goes on any page.
3. Resolve CCTS scope using the real notification (search for it in
   `reference_data_workflow/sources/` or verify online if available).
4. Re-run steel NZS and cement CPS live, diff against manuscript figures,
   document the reconciliation (likely a config/version drift, per user's
   note — investigate don't just overwrite).
5. Rebuild chapters 1-3 (Overview, National, Literature) first since they're
   foundational and referenced by everything downstream.
6. Chapters 4-7 (Sector/Tech, Methodology, Sector Labs, Interventions).
7. Chapters 8-11 (Finance, Validation, Findings, Repository) — built honestly
   with gaps flagged where data doesn't exist, not fabricated.

---

*Last updated: 2026-12-14. Update this file after every meaningful unit of work.*
