# ITL Research System — Implementation Plan & Progress Tracker

**Status as of this entry: ACTIVE DEVELOPMENT. This file is the single source of**
**truth for what's done, what's in progress, what's verified, and what's blocked.**
**Read this file first in any new session before touching `/briefing`.**

---

## STATUS SUMMARY (updated 2026-12-15 — read this first)

**Push status: still held.** Nothing has been pushed to origin since the
explicit "abhi push mat karwa" instruction. All work below is committed
locally only. Ask before pushing, or wait for explicit instruction.

**What genuinely exists now** (all verified: typecheck + build + browser,
every number traced to a real source or live solver call):
- Phase 0 correctness: cache-staleness bug found and fixed (real root
  cause: stale pre-baked cache serving wrong numbers), CCTS scope
  corrected (verified against the real Jan 2026 notification), several
  fabricated/wrong figures found and corrected (textile -66.2%, steel
  "~104 Mt" dossier figure, cement's capex table — all were invented or
  wrong, now fixed with real sourced values).
- Single-source-of-truth data layer: `lib/intervention-registry.ts`,
  `lib/national-context.ts`, `lib/financial-data.ts`,
  `lib/scenario-builder.ts`, `lib/historical-calibration.ts`,
  `lib/independent-benchmarking.ts`, `lib/mathematical-verification.ts`,
  `lib/validation-data.ts`, `lib/research-overview.ts`,
  `lib/thesis-repository.ts` — each one real data, not duplicated
  hardcoded copies.
- All 11 chapters have real content (not placeholder pages): nav is
  consolidated and numbered (§5.15); Chapter 11 (Thesis Repository) has
  a real bibliography, the actual MILP/LP formulation (verified against
  the solver code), 5 reproducible experiment payloads, and dataset
  exports (§5.16).
- Validation & Uncertainty (Chapter 9) is now genuinely deep: historical
  calibration (5 sectors, real government data, §5.11), independent
  benchmarking against NITI's own cement/aluminium roadmaps (§5.12, a
  major finding: this project's cement NZS is 2.2-2.8x NITI's own
  net-zero target), mathematical verification (§5.13), and a full
  re-investigation of steel's "9/9 null" sensitivity claim that found it
  does NOT hold for 3 of 5 variables re-tested (§5.9/5.13-area, search
  "STEEL_REINVESTIGATION").
- Module J (Proposed Integrated Transition Scenario) is real and run for
  4 of 5 sectors against the live backend, with 4 distinct interaction
  patterns found (negative/positive/additive/null) — see §5.9.
- Evaluator-facing language audit done once (§5.10) — dev-status, file
  paths, function names, "this session" language removed from every
  page. This needs to stay true for any NEW content added later — write
  new sections in this register from the start, don't scrub after.
- Chapter-content audit now COMPLETE for all 10 content chapters (the
  full checklist: motivation, literature, data, methodology, assumptions,
  interactive analysis, results, comparison, interpretation, policy
  implications, limitations, citations). Real gaps found and fixed in
  each: Chapter 1 (specified title never implemented), Chapter 2 (Energy
  Demand/Supply Sankey requirement had zero content — a real Sankey
  needs flow data this project's PDF extraction didn't yield, so a real,
  honestly-scoped stacked-bar primary-energy-mix chart was built instead,
  §this entry), Chapter 3 (8 real research gaps were counted but never
  displayed — now shown individually), Chapter 4 (missing Technology
  Interaction Matrix), Chapter 5 (math formulation was owned by the
  wrong chapter per the content-ownership table — moved), Chapter 6 (no
  cross-references to Chapters 8/9), Chapter 7 (Intervention Comparison
  Dashboard scatter plot entirely absent — built from real registry
  data, §this entry), Chapter 8 (Marginal Abatement Cost requirement
  entirely absent — computed 2 real implied-cost-per-tonne figures
  directly from the live solver, explicitly NOT a standard discounted
  MAC curve, §this entry), Chapter 10 (Implementation Roadmap and
  Conclusions sections both absent — built from the existing Policy
  Matrix and Original Contribution content, not new claims, §this
  entry). Chapter 9 was already audited in depth earlier this session.
  This is a genuine milestone: every chapter in the 11-chapter structure
  now has real, checked content against the full content checklist —
  NOT a claim that each chapter is now beyond further improvement (see
  the remaining items below, especially sensitivity breadth and
  benchmarking coverage, which are real further-depth work, not
  audit-checklist gaps).

**What is explicitly NOT done yet** (do not claim otherwise):
- Sensitivity analysis still covers only 4 variables per sector (16 +
  5 steel-specific = 21 checks total). The directive asked for CAPEX,
  OPEX, efficiency, deployment timelines, capacity constraints and
  technology-penetration limits too, with multiple perturbation levels,
  tornado charts, switching thresholds and sensitivity rankings — none
  of that breadth exists yet, only the core price/WACC checks.
- No Monte Carlo / joint multi-variable uncertainty analysis exists.
- No automated regression-test harness re-runs the sensitivity or
  verification checks after a future model/config change (the cache-
  freshness script, §6, is a related but different problem).
- Quantified independent benchmarking exists for only 2 of 5 sectors
  (cement, aluminium) — steel, fertiliser, textile remain qualitative.
- The hypothesis in §5.12 (cement's NZS gap vs NITI's own target is
  likely explained by under-aggressive CCUS activation) has NOT been
  confirmed by actually re-running the model with CCUS maximised.

**UPDATE 2026-12-15, same session**: expanded sensitivity analysis with
a CAPEX dimension — each sector's key clean-technology route (cement
CCUS-Blended, aluminium Inert-Anode, fertiliser Green-H2, textile
RE-Electrified), ±20%, verified directly against the solver. Steel
already had this (BF-BOF capex). New total: 21 checks (was 16). Major
finding: aluminium's Inert-Anode capex is the single most elastic
variable found anywhere in this exercise (+20% capex -> +11.3% 2070
emissions), larger than any price-adjustment check in any sector —
identifies the Inert-Anode investment decision as the most consequential
single assumption in the aluminium model. Textile's capex check is also
null, consistent with and reinforcing its already-documented fixed-blend
explanation. Updated SECTOR_ROBUSTNESS counts and VALIDATION_SUMMARY
accordingly.

**UPDATE 2026-12-15, same session**: audited Chapter 3 (Published
Pathways & Research Gaps, `/briefing/sources`). Found all 8 entries of
`GAPS` (carefully researched, each with topic/what_sources_report/
what_is_absent) were never displayed anywhere on the site — only ever
counted as a stat. Added a "Research gap identification" section
showing each gap individually. This directly satisfies Module C's
explicit "Research Gap Identification" requirement, which the chapter
previously had zero content for.

**UPDATE 2026-12-15, same session**: audited Chapter 5 (Data & Model
Methodology, `/briefing/methodology`). Found a real single-source-of-
truth violation: the chapter's own "modelling core" section had a
simplified, slightly-imprecise generic formulation (no SLACK/shortfall
term, no resource-accounting block, ambiguous on steel's annualised vs
overnight capex) while the REAL, code-verified formulation lived on
Thesis Repository instead — backwards, since the content-ownership table
(§2) says "Mathematical equations" belongs to Model Methodology. Fixed:
moved the real `MATH_FORMULATION` content to own this chapter, and
Thesis Repository now links to it instead of duplicating.

**UPDATE 2026-12-15, same session**: audited Chapter 2 (India & the
Transition Challenge, `/briefing/problem`). Found the explicitly-named
"Energy Demand/Supply Sankey" requirement had zero content — primary
energy mix data existed only as prose, not visualised. A true Sankey
needs year-by-year source-to-sector flow data this project's PDF
extraction did not yield (scoped honestly, not forced); added instead a
real stacked-bar visualisation of the actual sourced 2070 primary-energy
mix (CPS vs NZS, NITI Vol.1 Figure 4.3), with an honest "Other (nuclear,
bioenergy)" residual category rather than silently folding unaccounted
percentages into Renewables or pretending the 4 named categories summed
to 100%.

**UPDATE 2026-12-15, same session**: audited Chapter 7 (Interventions &
Scenario Builder). Found Module I's "Intervention Comparison Dashboard
scatter plot" requirement entirely absent. Added a real scatter chart
plotting every intervention with a comparable 2070 effect against its
implementation maturity (Excluded/Blocked/Documented/Implemented),
coloured by sector — real data (effect2070 + status from the registry),
not fabricated cost data (no per-intervention $/t cost data exists, so a
true MAC-curve scatter was not attempted). Verified in browser:
fertiliser's +341.5% outlier is clearly visible, confirming the chart
reads correctly. Chapters 8 and 10 remain unaudited.

**UPDATE 2026-12-15, same session**: audited Chapter 8 (Financial &
Feasibility Assessment). Found the "Marginal Abatement Cost formula"
requirement entirely absent — no NPV or MAC calculation of any kind
existed. Computed real implied-cost-per-tonne figures directly from the
live solver for 2 interventions (cumulative whole-model total_cost delta
/ cumulative CO2 delta, 2024-2070): steel's comprehensive CCUS gives
$45.32/t (consistent in order of magnitude with typical literature CCUS
costs); aluminium's scrap realignment gives -$304.02/t (cost-saving,
same DIRECTION as the manuscript's own cited CEEW figure of -$25/t, but
~12x larger in magnitude — reported as an unreconciled discrepancy, not
papered over). Explicitly labelled as an undiscounted, whole-model
illustrative figure, NOT a standard levelized/discounted MAC curve
point, with the distinction spelled out on the page itself so it cannot
be mistaken for a publication-grade MAC calculation. Chapter 10 remains
unaudited.

**UPDATE 2026-12-15, same session**: audited Chapter 10 (Findings &
Policy Recommendations) — the last unaudited chapter, completing the
full 10-chapter content audit. Found the "Implementation Roadmap
timeline" and "Conclusions" requirements both entirely absent. Added an
"Implementation sequencing" section that groups the same 6 levers
already in the Policy Matrix by how far each already is from being a
real policy instrument (already-in-motion / near-term-action-needed /
structural-longer-horizon) — explicitly a re-sequencing of existing
analysis, not a new empirical timeline claim. Added a "Conclusions"
section that restates the research question, the 3-finding original
contribution (reusing `lib/research-overview.ts`'s already-verified
text, not inventing new claims), and an explicit statement of where the
evidence runs out. Verified both in browser.

**Next session should** (priority order): expand sensitivity-analysis
breadth (OPEX, efficiency, deployment timelines, capacity constraints,
technology-penetration limits remain untested — only price/WACC/
green-premium/CAPEX covered so far), build tornado-chart and
switching-threshold visualisation for the existing sensitivity checks,
consider Monte Carlo or a transparent scenario-ensemble uncertainty
analysis, extend independent benchmarking beyond cement/aluminium if an
equivalent locally-held roadmap document can be found for steel/
fertiliser/textile, and confirm or refute the cement-CCUS-under-
activation hypothesis by actually re-running the model with CCUS
parameters maximised. A second-pass re-audit of all 10 chapters (this
was the first pass; the directive explicitly warns a first pass is not
a guarantee of completeness) is lower priority than these substantive
analytical gaps.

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

## 2.5 Reconciliation: 614.68 vs 612.2 Mt cement CPS 2070 (RESOLVED 2026-12-14)

User's collaborator correctly flagged that I introduced a NEW inconsistency
while fixing the cache bug: I overwrote the cement dossier's 2070 CPS figure
to 612.2 Mt (matching my regenerated `cement_CPS_niti.json`) instead of the
manuscript's actual RUN-0 value. Root-caused, not just reverted blindly:

**The exact mechanism** (found in `sector-backends/configs/cement_config.yaml`):
there are two non-identical NITI-derived demand curves for cement:
- `demand.CPS` (the scenario's own built-in default, used when NO
  `demand_model`/`demand_anchors` override is sent): anchors at
  2024/2030/2040/2050/2060/2070 = 395/550/[interpolated ~1050]/1550/1750/1900 Mt
- `demand_trajectories.niti.anchors` (used when `demand_model: "niti"` is
  explicitly sent, e.g. by the Compare page's demand-model selector, and by
  my canonical-cache rebake script): same anchors EXCEPT it adds explicit
  2035=750 and 2040=1000 Mt points, giving a different interpolation shape
  from 2030-2050 even though both curves hit the identical 1900 Mt in 2070.

Because the MILP's route capacity-ramp constraints are path-dependent
(what you built in 2035-2040 affects what's cost-optimal to have built by
2070), these two demand paths produce slightly different 2070 outputs
(614.68 vs 612.24 Mt, ~0.4%) despite converging on identical final demand.
**Both are legitimate, correctly-computed, intentionally-different model
configurations — this is not a bug.** It only becomes a bug if the two are
conflated as being the same thing.

**Verified against the actual manuscript text** (`Cement_Sector_Decarbonisation_
Paper.docx`): "RUN-0 meets the fixed demand trajectory and reports... 614.7 Mt
in 2070" and later "numerically identical to RUN-0 at 2070: 614.68 Mt CO₂" —
confirmed RUN-0 = demand.CPS path (no demand_model override), NOT the niti
variant. Every one of the manuscript's 5 intervention percentages (INT-01
-1.20%, INT-02 variants 0.00%/-1.20%... NITI-levers -3.22%, IEA-2DS -3.70%,
CCUS pilot +0.55%) is computed against 614.68, confirmed by cross-checking
the absolute Mt values quoted for each case.

**Resolution applied:** dossier reverted to 614.68 Mt (matches manuscript
exactly). The regenerated `cement_CPS_niti.json` (612.24 Mt) is correct AS
a different, intentionally-distinct scenario (the "niti demand-model
selector" variant used elsewhere on the site) and was NOT reverted — it
was never stale, only the pre-regeneration 703.2 Mt was stale.

**Cross-sector check (same method, all verified against manuscript text):**

| Sector | Manuscript RUN-0 2070 (Mt CO₂) | Regenerated niti-cache 2070 | Match? |
|---|---|---|---|
| Steel | 645.82 | 645.8198 | ✅ exact |
| Cement | 614.68 (614.7 rounded) | 612.2419 | ⚠️ 0.4% — explained above, two valid demand paths |
| Aluminium | 59.10 | 59.1023 | ✅ exact |
| Fertiliser | 4.5356 | 4.5356 | ✅ exact |
| Textile | 7.4651 (7.47 rounded) | 7.4651 | ✅ exact |

So cement is the ONLY sector where the no-override default path and the
explicit `demand_model: "niti"` path diverge — confirmed by checking that
`cfg["demand"]["CPS"]` and `cfg["demand_trajectories"]["niti"]["anchors"]`
are identical for the other 4 sectors' configs (same anchors, same years,
no 2035/2040 split) — only cement's config has that extra granularity.
**Action item still open:** check whether cement's 2030/2050 intermediate
values (and the 5 intervention cases) also need the niti-cache / manuscript
distinction flagged anywhere else on the site (the interventions/page.tsx
results text already matches manuscript %s correctly, so likely fine, but
not yet exhaustively re-checked line by line).

NZS figures for aluminium/fertiliser/textile dossiers (43.8 / 3.0 / 1.1 Mt)
are NOT manuscript-verified — those 3 manuscripts explicitly did not report
NZS as a numbered research finding (fertiliser's paper calls its own NZS
run "diagnostic... not used to calculate the research-case percentages").
These 3 numbers come from the regenerated live/cached NZS run only. This
distinction must be preserved in any UI treatment (e.g. a footnote marking
"model-run NZS, not independently published") — do not present these as if
they had the same evidentiary status as the CPS/RUN-0 figures.

---

## 3. Phase 0 — Correctness audit (IN PROGRESS)

### 3.1 Numerical discrepancies to resolve

| # | Issue | Status | Resolution |
|---|---|---|---|
| 1 | Steel NZS 2070: dossier ~104 Mt vs live 51.6 Mt | ✅ DONE | No source ever gave 104 — fabricated. Corrected to verified 51.561 Mt (exact match: manuscript-equivalent no-override call, live backend, regenerated cache all agree). |
| 2 | Cement CPS 2070: dossier 614.7 vs live 703.2 | ✅ DONE — see §2.5 above for full reconciliation | 703.2 was a stale cache (now regenerated to 612.24); manuscript RUN-0 is 614.68 (dossier reverted to this, NOT to the cache value — they are two legitimately different configs, see §2.5). |
| 3 | Intervention count: site says "24", registry has 25 | ✅ DONE | Fixed in briefing/page.tsx, interventions/page.tsx, methodology/page.tsx, findings/page.tsx. |
| 4 | Fertiliser INT-05: "+341.5%... triples" — math says ~4.4× not 3× | ✅ DONE | Fixed wording in findings/page.tsx and sector/[id]/page.tsx to "~4.4× baseline" |
| 5 | Cement efficiency: dossier says 14%, manuscript says 10%/11.4% | ✅ DONE — was a false alarm | Checked `Cement_Sector_Decarbonisation_Paper.docx` directly: the manuscript's actual OUTPUT figures are -3.22%/-3.70% (two variants), which interventions/page.tsx's `result` field already matched correctly. "14%" (more precisely "-3%/2030→-14%/2070") is the SEC-reduction INPUT assumption, a different number describing a different thing — not a bug, just needed a clarifying label, now added ("Input assumption:... see result below for the 2070 CO₂ output"). No manuscript anywhere says "10%" or "11.4%" for cement efficiency — that figure in the original critique doesn't match this manuscript; flagging as possibly referring to a different document or a misreading, not actioned further without a specific citation. |
| 6 | Textile 2070: some places -52.11%, should check vs -66.2% (different milestone) | ✅ DONE — confirmed a real fabrication | Searched `Textile_Sector_Decarbonisation_Paper.docx` for "66.2" — **zero matches anywhere in the document.** The manuscript states plainly: "Both variants converge to an identical 2070 result (3.57 Mt CO₂, −52.11%)" — there is only one 2070 figure, not a range. The near-term (2030) divergence is +42.1% (Baseline-pathway variant) vs −33.3% (Ambitious-pathway variant) — these are 2030 numbers, not alternate 2070 readings. "-66.2%" was invented in an earlier session with no source backing it; removed and replaced with the manuscript's actual figures in interventions/page.tsx. |
| 7 | CCTS scope: site claims aluminium/textile outside CCTS; user says Jan 2026 PIB notification includes secondary aluminium + textiles | ✅ DONE 2026-12-14 | Confirmed via web search: PIB PRID=2217239, notification dated 13 Jan 2026, brings Petroleum Refineries, Petrochemicals, **Textiles** (173 obligated entities — largest sub-sector by count) and **Secondary Aluminium** (3 entities) under CCTS compliance (208 total obligated entities across 4 sectors that round). Primary aluminium is NOT in this notification. Fixed aluminium INT-05, textile INT-03, methodology page's "screened out" framing, and the sector-dossier bar label — all now correctly distinguish "notified CCTS coverage exists" from "no government-published intensity target/price exists yet to calibrate a model signal to" (the latter is the real, remaining reason these stay screened-out for modelling, not a scope-exclusion claim). |
| 8 | MILP formulation shown as multi-year aggregate; actual code is annual LP/MILP solved year-by-year | ✅ DONE — original premise was backwards | Verified directly in code: both steel (`optimization/model.py`, Pyomo) and the scipy-based sectors (`cement_backend_v3.py` etc.) call their solver **exactly once per run** (`milp.solve()` / `scipy.optimize.milp()`), building ONE joint MILP whose variables are indexed by `[route, year]` across the full 2024-2070 horizon, with explicit cross-year linking constraints (`ACT[r,t] ≤ ACT[r,t-1]`, capacity carryover via `NCAP[r,t-1]`, ramp limits). This is genuinely a multi-year/aggregate intertemporal optimization, not 47 independent annual solves. The manuscripts' own "year-by-year" phrasing describes the *output* (a trajectory reported per year), not the solve mechanics — consistent with, not contradicted by, an aggregate joint formulation. No methodology-page fix was needed; the existing description ("cost-minimising MILP/LP over 2024-2070... both solve 2024-2070 inclusive") was already accurate. Flagging that the original critique's premise on this specific item does not hold up against the actual source. |
| 9 | Internal docs (PROJECT_STATE.md, sectors.ts) counted in source register as if external | ✅ DONE | Data already tagged `category: "Internal"` for REF-020/021/022 (good prior work), but every UI display (`/briefing`, `/briefing/sources`) was reading raw `SOURCES.length` (26), silently including them. Added `EXTERNAL_SOURCES` (23) and `UNIQUE_EXTERNAL_PUBLICATIONS` (22, also collapses REF-023 back into its parent REF-004 since it's an extract, not an independent source) to `lib/briefing-data.ts`; updated every headline count to use `EXTERNAL_SOURCES.length`, and added an explicit "Internal project docs: 3" stat on the Sources page rather than hiding them. |

### 3.2 Jargon to remove (dev-facing language → academic language) — ✅ DONE 2026-12-14

Fixed across `/briefing`, `/briefing/sources`, `/briefing/methodology`,
`/briefing/results`, `/briefing/findings`, `/briefing/interventions`:
- All 7 "Supervisor: '<Hindi quote>'" rationale lines in methodology/page.tsx's
  STEPS array rewritten as plain academic methodological rationale (same
  substantive point, no quoted internal conversation, no Hindi).
- "teen se zyada le hi mat jaana" (sources page) → plain English methodology statement.
- "No AI-generated citations" → removed from landing page description.
- "Hit the real solver" / "no mock data, no pre-baking" (results page) →
  "Execute a live scenario" / accurate description of the forceLive bypass.
- "What this proves" → "Interpretation" (results page section title).
- "Screened out entirely" (implying zero CCTS exposure) → corrected per
  item 7 above to distinguish policy status from data availability.
- Verified via a final repo-wide grep: zero remaining matches for "sir ki",
  "real solver", "no mock data", "pre-baked JSON", "Nothing invented",
  "Honestly refused", "AI-generated" across app/briefing/.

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

## 5.5 Technology Framework CAPEX correction (RESOLVED 2026-12-14)

The `/briefing/framework` page's capex figures for all 27 routes across 5
sectors were hand-written approximations that disagreed with the actual
model config in every single case checked (e.g. cement Coal-OPC: page said
~90 $/t, config has 105.0 $/t sourced to IEA Cement Technology Roadmap 2018
Table 3.1; aluminium Inert-Anode: page said ~2200 $/t, config has 4200 $/t
— nearly 2x off). Fixed by reading `capex_usd_per_t` (or `_nh3` for
fertiliser) plus each route's own `provenance_capex`/`source_capex` tags
directly from `sector-backends/configs/{sector}_config.yaml` — this is the
exact data the live solver consumes, not a separate estimate.

Steel's config only stores **annualised** capex (capital charge per tonne
per year), not overnight capex. Derived overnight figures via the standard
capital-recovery-factor formula using the model's own discount rate (8%,
`baseline.yaml`) and asset lifetime (25yr): CRF = r(1+r)^n/((1+r)^n-1) ≈
0.0937, overnight = annualised / CRF. Documented as DERIVED with the
formula shown, not presented as sourced external data.

Per-route CO₂ intensity removed as a static figure: the model computes it
dynamically per year from fuel mix + grid-electricity trajectory + CCUS
capture, confirmed by checking the config (e.g. cement's constant
`process_co2_kg_per_kg_clinker` is only the calcination component, not the
total route intensity the MILP reports). Page now points to the Sector
Dossier/Lab for the real, live, year-by-year value instead of a fabricated
single number.

Textile's and fertiliser's `Biomass-Reform` capex are tagged
`EXTERNAL_PENDING` in the config itself (the model's own authors flagged
these as not yet properly externally sourced) — carried through to the
page's provenance badge rather than hidden.

## 5.6 Literature Assessment (Chapter 3) — scoped, partially blocked

Attempted to build a genuine cross-source "Assumption Comparison Matrix"
from `lib/briefing-data.ts`'s `DATA_POINTS` (98 extracted quantitative
observations). Checked which sector+variable combinations have data from
more than one source: only 7 do (cement/steel/aluminium/textile
production, industry final-energy, industry green-H2, CCUS deployment —
all REF-001 Vol.1 vs REF-004 Vol.4). All 7 are **already documented** in
`GAPS` (GAP-REAL-001/002/003), now surfaced on `/briefing/problem`.

Tried to build a proper side-by-side table anyway, but `DATA_POINTS` has
no `year` field — several of REF-004's values for the same variable are
different years of the same trajectory (e.g. cement production 1592,
1985, 451, 1590 Mt are 4 different years, not 4 conflicting estimates),
and without year alignment, picking one to compare against REF-001's
single value would be arbitrary and could misrepresent a real trajectory
as a disagreement. **Not built** rather than forced — this needs the
original `data_extraction.xlsx` re-read for its year column before a
comparison table can be built honestly. Flagged as a real, scoped
next-step, not completed.

**UPDATE 2026-12-14, same session:** did exactly that. Extracted each of
the 5 manuscripts' own convergence/divergence prose (searched all 5 docx
files for "both"/"converge"/"neither" near "source"/"review") and added
`literature_convergence` / `literature_divergence` fields to each sector
dossier in `sector/[id]/page.tsx`, rendered as a new "What the literature
says" section. This is real content lifted from the manuscripts, not
re-derived or invented — e.g. aluminium's divergence note directly covers
the CCTS-notification nuance fixed earlier this session (secondary
aluminium now notified, still no price to model). Chapter 3's cross-
sector aggregate view (comparing patterns across all 5 sectors) is still
not built — this is per-sector only so far.

## 5.7 Validation & Uncertainty (Chapter 9) — scoped, mostly not yet buildable

Checked all 5 manuscripts for existing sensitivity/robustness-check
content (the real-data basis Chapter 9 needs). Found: **only steel** has
a genuine systematic check — 9 single-variable price/cost sensitivity
tests (hydrogen price, iron-ore price, new blast-furnace capex, etc.,
each at low/high plausible values) run before any of the 5 intervention
cases, all 9 producing a null 2070 result, demonstrating the model is
constraint-driven (scrap/hydrogen availability) rather than price-driven.
Surfaced this as a caveat on the steel dossier.

Cement/aluminium/fertiliser/textile manuscripts have no equivalent
systematic robustness check — their "sensitivity" language refers only to
testing variants of a single named intervention (e.g. cement's two alt-
fuel-ramp variants), not an independent robustness pass.

**UPDATE 2026-12-14, same session — built.** Rather than leave this
unbuilt, replicated steel's exact methodology for the other 4 sectors:
wrote `scripts/run_sensitivity_checks.py`, ran 16 real single-variable
checks (4 per sector: a fuel/power price adjustment, WACC, green premium,
and one sector-specific variable) against the live deployed backend, and
got a genuinely informative, non-uniform result:

| Sector | Moved | Pattern |
|---|---|---|
| Steel | 0/9 | Constraint-driven (scrap/H₂ availability caps) |
| Cement | 4/4 | Price-driven (no hard constraint; small but real effects) |
| Aluminium | 3/4 | Mostly price-driven; RE-electricity price alone is a clean null |
| Fertiliser | 2/4 | Mixed — gas price moves it +52%, coal price doesn't move it at all |
| Textile | 1/4 | Mostly constraint-driven, like steel |

Each result traces to an identifiable model-structure reason, documented
per-sector (not asserted generically): textile's near-total null pattern
is explained by its RE-Electrified route's FIXED 80% blend (already a
known caveat on the textile dossier) rather than an economically
optimised share, so fuel-price changes can't shift production toward or
away from it; fertiliser's coal-price null is consistent with the
manuscript's own finding that coal-gasification capacity is phased out
by 2070 regardless of price.

New `lib/validation-data.ts` + new route `/briefing/validation`, added
to the nav. Explicitly documents what it does NOT cover (historical
calibration, independent model benchmarking, multi-variable/Monte-Carlo
uncertainty, a regression-test harness) rather than implying completeness.

## 5.8 Financial Assessment (Chapter 8) — BUILT 2026-12-14

Previously scoped as "needs new research" (§ above said only 1 real
figure existed). Found much more by reading NITI Vol.1's Chapter 6
("Financing Net Zero Pathways for India", pp.114-119) directly:

- National top-down figures: global climate finance (USD 1.9tn/yr vs
  USD 6-9tn needed for 1.5°C), India's financing gap (current flows
  USD 135bn/yr vs USD 300-450bn/yr required by one estimate), and —
  the key find — **Figure 6.2's own sector-wise breakdown**: Industry
  (including captive power) needs USD 3.42tn (CPS) → USD 6.11tn (NZS)
  cumulative by 2070, a USD 2.69tn incremental need. Also: India can
  credibly mobilise ~USD 16.2tn of the USD 22.7tn total NZS need —
  a ~USD 6.5tn residual gap even under a favourable scenario.
- New `lib/financial-data.ts`: holds these national figures (each with
  page + quote) plus a genuinely new calculation — **per-sector
  cumulative investment (2024-2070), computed by summing each sector's
  own live model output** (`total_investment` for steel, `investment_by_
  route` for the other 4) across every year of the canonical niti-demand
  run. This is real, reproducible model output (same capex terms as the
  Technology Framework page), not an independent estimate.
- **Honest top-down vs bottom-up reconciliation** (the most analytically
  interesting part): this project's 5 sectors sum to ~USD 0.88tn (CPS)
  / ~USD 0.92tn (NZS) — about 26% of NITI's national Industry CPS figure
  but only ~15% of its NZS figure. Flagged as a real, reportable finding:
  a partial share is expected (these 5 sectors exclude chemicals, auto,
  electronics, pharma, food processing and most captive-power capex),
  but the GROWTH RATE mismatch is the more notable gap — NITI's industry
  figure grows 79% CPS→NZS, this project's 5-sector sum grows only ~4.5%
  (aluminium's NZS investment is even LOWER than its CPS, since NZS
  shifts toward lower-capex secondary/scrap routes). Likely explanation:
  the national NZS figure is driven substantially by CCUS/green-hydrogen/
  captive-renewable capex that exists as a toggle in these models but may
  not carry a full capex term in every backend yet — an open item for a
  future model extension, not resolved here, stated as such on the page.
- New page: `/briefing/financial`, added to the nav (new chapter, no
  existing page covered this).

## 5.9 Module J: Proposed Integrated Transition Scenario — BUILT 2026-12-14

The actual original-research-contribution centrepiece. For each sector,
combined its "live" (Lab-runnable) interventions into one scenario and
**ran it for real against the deployed backend** — not estimated, not
additively constructed from each intervention's own reported percentage.

| Sector | Combined | RUN-0 2070 | Combined 2070 | Combined % | Naive sum % |
|---|---|---|---|---|---|
| Steel | INT-01+03+05 | 645.82 | 306.12 | **-52.6%** | -123.8% (meaningless) |
| Cement | INT-03+04 | 614.68 | 607.17 | **-1.22%** | +1.10% |
| Aluminium | INT-01+03+04 | 59.10 | 38.03 | **-35.65%** | -38.17% |
| Fertiliser | n/a | 4.5356 | — | not applicable | — |
| Textile | n/a | 7.4651 | — | not applicable | — |

Key findings, all genuine (not designed-in):
- **Steel shows heavy negative interaction**: naive sum of the 3 levers'
  own percentages is -123.8% (nonsensical, can't exceed -100%), and the
  real combined run (-52.6%) is smaller than even the single strongest
  lever alone (CCUS, -74.3%) — carbon price and CCUS compete for the same
  decarbonisation headroom rather than adding.
- **Aluminium is close to additive** (-35.65% real vs -38.17% naive) —
  its 3 levers act on different parts of the system (process fix, power-
  plant fix, feedstock-mix fix) and barely overlap.
- **Cement's weak combined result is NOT an interaction effect** — its
  two live levers are each individually weak. Its genuinely strongest
  lever (efficiency, -3.22% to -3.70% per the manuscript) is still
  paper-only, not wired into the Lab for a live run. Same pattern for
  textile (RE-procurement, -52.11%, also paper-only).
- **Fertiliser and textile have no meaningful integrated scenario at
  all** right now — each has exactly 1 live intervention, and in both
  cases it's a sensitivity/near-null case, not a stackable lever.
  Reported as a real limitation, not forced into a fake combination.

Added as a new section on `/briefing/interventions` (consolidated into
Chapter 7's existing page per the "don't create unnecessary new routes"
principle) rather than a separate page. Also lists 5 proposed next-phase
variant families (Technology-only, Tech+Policy, Resource-constrained,
Delayed, Demand-side) explicitly labelled "proposed, not yet run" — none
of these have been executed; they are candidate designs only.

**UPDATE 2026-12-14, same session — done.** Wired both gaps closed:
verified `sec_improvement` (cement) and `re_procurement_trajectory`
(textile) both work correctly against the live backend (cement: 586.52
Mt alone, -4.58%, close to the manuscript's -3.22%/-3.70%; textile:
3.5748 Mt alone, -52.1%, matching the manuscript's -52.11% almost
exactly), added real Lab UI toggles for both ("Energy Efficiency
(INT-02)" / "RE-Procurement Ramp (INT-02)") in `app/[sector]/lab/
page.tsx`, and re-ran the FULL combined scenario for all 5 sectors:

| Sector | Combined % | Naive sum % | Pattern |
|---|---|---|---|
| Steel | -52.6% | -123.8% (meaningless) | Heavy negative interaction |
| Cement | **-5.84%** | -4.03% | **Positive synergy** (levers reinforce) |
| Aluminium | -35.65% | -38.17% | Close to additive |
| Fertiliser | n/a | n/a | No combinable live levers |
| Textile | **-52.11%** | -52.11% | **Null interaction** — 2nd lever (CBAM) adds exactly 0, to 4 decimal places |

Updated `lib/intervention-registry.ts`: cement INT-02 and textile INT-02
are now `status: "live"` (were "paper"), bringing the registry to 13 live
/ 25 total (was 11). All hardcoded "11 of 25" counts across the site
(landing page, findings, methodology) replaced with `statusCounts()` /
`TOTAL_INTERVENTIONS` calls so this can't drift out of sync again.
Fertiliser remains the one sector with no combinable integrated scenario.

## 5.10 Evaluator-facing language audit (2026-12-14)

Explicit directive: the live site must read as an academic research
platform, not a software development log. Development status, "what's
left to build", file paths, endpoint names, and references to this
session/this repo's internal history must live ONLY in this tracker,
never on a page a PhD evaluation committee would see.

Swept every `app/briefing/*` page and `lib/*.ts` data file for: "this
session", "coming soon", "not yet built/covered", raw file paths
(`scripts/...`, `webapp/app/main.py`, `lib/...`), backend hostnames,
internal function names (`forceLive`, `runScenario()`), "bug"/"fixed" in
a dev sense, and "the manuscript"-as-internal-document framing where it
read as a status update rather than a citation. Fixed on sight:
- `/briefing/results`: removed "pre-baked cache", "bypasses the cache",
  "Completed this session", backend hostname, function names — reframed
  as "every result is a fresh model execution" without naming the
  implementation.
- `/briefing/validation`: "What this validation does NOT cover" →
  "Scope and scientific limitations of this validation"; removed the
  `scripts/check_cache_freshness.py` reference; reframed the steel
  re-investigation account to describe the audit methodologically
  (an audit of the request-handling layer, the objective-function
  construction) without bare file paths.
  "the endpoint bug" → "the original claim... first-reported checks".
- `/briefing/interventions`: "Proposed experiment families for the next
  phase" / "none of these have been run yet" → "Proposed experimental
  designs for further research" — ordinary academic future-work framing,
  not a sprint-backlog tone.
  Removed "wired into the Lab backend override path... just not exposed"
  from the cement/textile synergy findings (true but developer-framed;
  the finding itself — the real numbers and the interaction pattern — is
  unaffected and stays).
- `/briefing/findings`: "Not complete... interventions are not yet live"
  → "Not uniformly executed... have been run through the live model; the
  remainder are documented analytically" — same fact, academic framing.
  Also corrected a now-stale claim ("interaction effects not tested
  here") that Module J had since made false.
- `/briefing/problem`: "could not be independently re-verified this
  session" → "remains unverified" (the genuine scientific limitation —
  Vol.4 not being locally available — stays; the session-timestamp
  framing does not).

This is a first pass, not a guarantee of completeness — any future
addition to the site must be written in this register from the start,
not scrubbed after the fact.

## 5.11 Historical calibration (BUILT 2026-12-14)

Independently researched real historical production data for all 5
sectors (web search, government/industry sources: Ministry of Steel,
Joint Plant Committee, Indian Bureau of Mines, Ministry of Mines,
Department of Fertilizers, CEEW, IBEF), rather than concluding this
couldn't be established. Compared each sector's model-calibrated 2024
baseline against the best available published figure:

| Sector | Model 2024 | Published | Deviation |
|---|---|---|---|
| Steel | 144.29 Mt | 149.4 Mt (CY2024, Min. of Steel) | -3.4% |
| Cement | 395 Mt | 427 Mt (FY23-24, Infomerics) | -7.5% |
| Aluminium | 4.4 Mt | 4.1 Mt (FY23-24 est.) | +7.3% |
| Fertiliser | 17.3 Mt NH₃ | 18 Mt NH₃ (CEEW range 17-19) | -3.9% |
| Textile | 8.4 Mt fibre | ~6.8 Mt (cotton+MMF only) | not computable |

Honestly scoped: only steel has a complete enough published series
(2017-2024, both calendar-year and JPC fiscal-year) to support more than
a single-point check, and even steel's model treats 2024 as a fixed
anchor rather than independently simulating earlier years, so a true
multi-year MAE/RMSE isn't computable without a model-structure change.
Cement's published figures disagree with each other by 1-5% even between
official sources for the same year — part of its -7.5% gap is published-
data uncertainty, not necessarily model error. Textile's comparison
figure mixes non-matching years and units (cotton in bales, MMF in
tonnes) and omits fibre categories (wool, jute, silk) the model's "all
fibre" scope likely includes — reported as not computable rather than
forced into a misleading number.

New `lib/historical-calibration.ts` holds every sourced data point with
its exact year/unit/source, plus the per-sector assessment text, added to
`/briefing/validation` as a new "Historical calibration" section (now the
first section on the page). This is the first genuine single-point
historical validation this project has — not a full calibration exercise,
reported as such.

## 5.12 Independent benchmarking against NITI's own roadmaps (BUILT 2026-12-15)

Read NITI's own sector-specific decarbonisation roadmaps directly (both
held locally: cement and aluminium) for their stated Business-As-Usual
(BAU) and net-zero-achievable 2070 trajectories — not this project's
own "niti" demand anchor, the roadmap's OWN headline numbers.

**Cement** (p.44): BAU 1,323 MtCO2e by 2070 (demand reaching 2,100 Mt);
net-zero-achievable 198-252 MtCO2e, with CCUS alone contributing 35-54%
of the total reduction — by far the largest single lever. Compared
against this project's own CPS (614.68 Mt) and NZS (557.7 Mt):
- CPS sits well below the roadmap's BAU, as expected in direction (CPS
  already assumes some policy, unlike no-intervention BAU), but the
  demand assumption itself differs (project: 1,900 Mt; roadmap: 2,100
  Mt; NITI Vol.4 Table E1: 1,985 Mt — a documented 3-way NITI-internal
  conflict). The roadmap itself states its CMA-based demand figures and
  NITI's macro-scenario figures "are therefore not directly comparable"
  — an acknowledgement from the source, not an inference drawn here.
- **NZS is 2.2-2.8x HIGHER than the roadmap's own net-zero target**
  (557.7 vs ~225 Mt midpoint) — the more serious, genuinely comparable
  discrepancy, since both are meant to be lever-maximised decarbonisation
  cases. Leading hypothesis: this project's NZS likely doesn't activate
  CCUS as aggressively as the roadmap's own case, since CCUS is the
  roadmap's single largest lever by a wide margin. **Not yet confirmed**
  by re-running the model with a CCUS-maximised configuration — reported
  as a hypothesis, not a settled finding.

**Aluminium** (p.7): BAU 83→376 MtCO2e by 2070, production 4→37 Mt.
Production assumptions match closely with this project's own (38 Mt,
within 2.6%) — demand is NOT a source of disagreement here, unlike
cement. CPS (59.1 Mt) is ~84% below the roadmap's BAU — a much larger
gap than cement's equivalent, not explained by demand mismatch since
demand matches; indicates CPS already assumes substantially more
abatement than genuine BAU. The roadmap's own net-zero-achievable figure
was not located in this research pass (presented differently from
cement's clean BAU-to-NZ waterfall) — reported as an open gap.

**Scope, stated honestly**: only cement and aluminium have a locally-held
NITI roadmap with an explicit quantified BAU/NZ trajectory. Steel,
fertiliser and textile's benchmarking is qualitative (against the
literature's levers/assumptions, via each sector's "What the literature
says" section) — no equivalent quantified document for those 3 was
located in this pass.

New `lib/independent-benchmarking.ts`, added to `/briefing/validation`
as a new "Independent benchmarking against published roadmaps" section.

## 5.13 Mathematical verification (BUILT 2026-12-15)

Distinct from empirical validation and published benchmarking above:
checks that the solver's own output is internally consistent, not
whether it matches the real world. Computed directly from all 10
canonical 2070 results (5 sectors x CPS/NZS):

- **Demand satisfaction**: sum of production across all routes equals
  imposed demand to within 0.0001 Mt in every case; unmet demand is
  exactly zero in every case.
- **Emissions accounting**: recomputing total emissions independently
  (reported intensity x production) and comparing to the solver's own
  reported total agrees to within 0.27% in every case (median 0.014%) —
  consistent with display-rounding of the intensity figure, not an
  accounting error.
- **Solver convergence**: all 10 report feasible/optimal status. The
  one documented infeasible case (cement INT-05, under the Cement
  Roadmap's own higher 2,100 Mt demand figure) is a genuine capacity-
  ramp finding, reported separately, not a solver error.

New `lib/mathematical-verification.ts`, added to `/briefing/validation`.

## 5.14 Cross-sector resource competition (BUILT 2026-12-15)

Added the previously-missing "Cross-sector resource competition" finding
to `/briefing/findings`: steel and fertiliser both model a green-hydrogen
route against the same national supply story (NGHM). Steel's H2 demand is
independently confirmed supply-capped, not price-sensitive, in this
project's own model (consistent with Validation chapter's sensitivity
checks). A QUANTIFIED comparison (combined demand vs NGHM target) would
require converting fertiliser's electrolyser-capacity figure (GW) to an
annual mass figure (Mt/yr) via an assumed capacity factor — an assumption
this project has already, elsewhere, explicitly declined to invent.
Reported honestly as a qualitative finding (the sectors plausibly
compete for scarce early-stage supply) rather than forcing a fabricated
quantified number.

## 5.15 11-chapter nav consolidation (BUILT 2026-12-15)

Reorganized `briefing-shell.tsx`'s flat 12-item sidebar into the explicit
11-chapter structure, numbered, with pages grouped under their chapter
(not renamed routes — same URLs, same files, just organized navigation):

1. Research Overview → Overview
2. India & the Transition Challenge → National Context
3. Published Pathways & Research Gaps → Evidence Library
4. Sector & Technology Assessment → Technology Framework
5. Data & Model Methodology → Methodology
6. Sector Laboratories → Live Results + Sector Dossiers (2 pages, 1 chapter)
7. Interventions & Scenario Builder → Interventions Explorer
8. Financial & Feasibility Assessment → Financial Assessment
9. Validation & Uncertainty → Validation
10. Findings & Policy Recommendations → Findings & Policy
11. Thesis Repository → Glossary (placeholder; real Thesis Repository
    page still to be built — see next item)

No URLs changed, no files moved — purely a navigation reorganization,
zero regression risk. Verified in browser: all 11 numbered chapter
headers render with their pages grouped correctly.

Also caught and fixed one remaining dev-testing phrase during this
verification pass ("Prove the deployed MILP/LP solver is actually
reachable") that the earlier language-audit sweep missed.

## 5.16 Thesis Repository (BUILT 2026-12-15)

Built as substantive content, not a collection of download buttons, per
the explicit instruction. New route `/briefing/thesis-repository`:

- **Bibliography**: all 23 external sources formatted as a proper
  academic reference list (institution/year/title/URL), generated
  directly from the already-verified `EXTERNAL_SOURCES` data — not
  hand-retyped, so it can never drift from the Evidence Library.
- **Mathematical formulation**: the actual decision variables, objective
  function, demand-satisfaction, capacity-accounting and resource-
  accounting constraints, verified directly against `optimization/
  objective.py` and `constraints.py` (the same code audited during the
  steel sensitivity re-investigation) — not a generic MILP textbook
  template. Each block cross-references the specific finding elsewhere
  on this site that the formulation explains (e.g. the shortfall-penalty
  term explains why demand satisfaction holds exactly in every
  Mathematical Verification check).
- **Reproducible experiments**: 5 exact request payloads (steel RUN-0,
  steel's Module J integrated scenario, cement RUN-0, cement's Module J
  scenario, steel's iron-ore sensitivity check) with a one-click copy
  button, so any headline result on this site can be independently
  re-executed against the live deployed model.
- **Code and configuration annexure**: a real description of the
  model architecture (Pyomo/HiGHS for steel, scipy.optimize.milp for the
  other 4) and the provenance-tagging discipline in every config file.
- **Dataset exports**: JSON download for the Evidence Library, the full
  25-entry intervention registry, and the historical-calibration table —
  genuine data exports, in addition to (not instead of) the substantive
  content above.

Added to the nav under Chapter 11 alongside Glossary.

## 5.17 Chapter audit — Chapter 1 Research Overview (AUDITED + FIXED 2026-12-15)

Major gap found: the explicitly specified research title ("India's
Industrial Transition towards Net Zero 2070", subtitle "An Integrated
Assessment of Technology Pathways, Policy Interventions, Resource
Constraints and Financial Implications") had NEVER actually been
implemented anywhere on the site — confirmed by a zero-match grep. The
landing page instead used an ad-hoc title ("Decarbonising India's
Hard-to-Abate Industry") that was never corrected. This is exactly the
"creating a page ≠ completing the chapter" failure mode flagged.

Also missing entirely: an explicit Research Question, a stated list of
Research Objectives, explicit Scope boundaries (what's in/out), and —
most importantly — an explicit answer to "what is your contribution?"
The page described what the project DOES, never what is NEW about it.

Fixed: new `lib/research-overview.ts` holds the title/subtitle (centrally
configurable, as instructed — change it once, every page using it
updates), research question, 6 objectives, explicit in/out scope lists,
and a full Original Contribution statement that names 3 concrete findings
from this research as evidence (steel's negative interaction, cement's
positive synergy, the steel sensitivity correction) rather than asserting
originality abstractly. All added to `/briefing` (Chapter 1).

**Audit methodology going forward**: for each remaining chapter, check
against the explicit list the directive gave (research motivation,
literature, data, methodology, mathematical formulation where
applicable, assumptions, interactive analysis, original results,
comparison with published evidence, interpretation, policy implications,
limitations, citations) and fix genuine gaps found — not just confirm
the page builds.

## 5.18 Chapter audit — Chapter 4 Sector & Technology Assessment (AUDITED + FIXED 2026-12-15)

Found Module F's explicit "Technology Interaction Matrix" requirement
completely absent from `/briefing/framework`. Added a real version with
4 genuine cross-sector dependencies, not a generic template:
- Green hydrogen (steel ↔ fertiliser): cross-references the already-
  verified supply-cap finding from Validation & Uncertainty.
- CCUS (steel, cement, aluminium): flags that none of the 3 models
  represents shared CO2 transport/storage infrastructure as a
  cross-sector constraint — an honest, reported modelling limitation.
- Grid decarbonisation (all 5): a correlated, shared risk across every
  sector's indirect emissions, not 5 independent uncertainties.
- Scrap/secondary material (steel ↔ aluminium): explicitly flagged as
  NOT a genuine competition (physically distinct material streams),
  to avoid a false analogy a reader might otherwise draw.

## 6. Cache integrity (addresses "prevent this recurring")

Added 2026-12-14, in response to the explicit ask: "regenerating the 40
files fixes the current snapshot; prevent recurrence."

- `scripts/check_cache_freshness.py` — hashes every backend source file +
  config.yaml that can change a sector's model output, compares against a
  `_model_hash` stamp written into each canonical static file by
  `rebake_canonical.py`. Run before every deploy: reports which canonical
  files are stale (hash mismatch) vs unstamped (baked before this existed,
  i.e. the ~6,128 Lab-slider sweep files — not yet re-baked, lower priority
  since they're not what the Overview/Compare/dossier pages show by
  default; `python scripts/check_cache_freshness.py --strict` exits 1 if
  anything stamped is stale, suitable for a CI/pre-deploy gate).
- All 40 canonical files now carry `_model_hash` + `_baked_at` (UTC
  timestamp). Current hashes recorded 2026-12-14:
  steel=1483e84435f3bb84, cement=18c595054439386e,
  aluminium=6b04ad0e36761498, textile=f502af3aa075c440,
  fertiliser=f528a5fe0311a669.
- `/briefing/results` now uses `runScenario(..., { forceLive: true })`,
  which skips both the static-cache and localStorage lookups entirely —
  this is the "no silent fallback to cached results" requirement, scoped
  to the one page that explicitly claims to be live. The rest of the site
  (Compare, Overview, Lab) intentionally keeps cache-first behaviour for
  responsiveness, now with the hash check available before deploy.
- **Still open:** a visible "cached snapshot (baked <date>) vs freshly
  computed" badge in the Compare/Overview UI itself (not just the Results
  page) — a real UI change across pages that already serve production
  traffic, deferred until it can be tested properly rather than rushed.
  Also open: regenerating the ~6,128 Lab-slider sweep files (would need
  rate-limit-aware batching over a long run against Render's free tier;
  not urgent since they're not on the default page views).

---

*Last updated: 2026-12-14. Update this file after every meaningful unit of work.*
