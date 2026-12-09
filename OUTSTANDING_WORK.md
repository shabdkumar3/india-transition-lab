# ITL — Consolidated Outstanding Work

*Compiled 2026-12-09, pulling together every gap flagged (but left undone) across
`PROJECT_STATE.md` and the 5 sector research notes, so there's one place to look
instead of searching across a dozen documents. Nothing in this file is new
research — it's an index of what previous passes already found and deferred,
plus what this session did and did not get to.*

---

## Done this session (2026-12-09)

- **Deployment**: fixed both the server-side (`BACKEND_URL`) and client-side
  (`NEXT_PUBLIC_BACKEND_URL`) env vars pointing at dead backends; live site
  verified working end-to-end in a real browser.
- **Doc correctness**: `PROJECT_STATE.md`'s "current state" sections corrected
  from stale `_v2` to the actual live `_v3` backend filenames (historical
  finding note left intact).
- **Steel Lab — scrap collection rate**: INT-05 (confirmed, cost-saving
  intervention) wired into the live Lab as a real slider, verified against the
  actual Pyomo/HiGHS solver (not mocked): 0.80→0.90 gives the documented
  +24.3% scrap / −10.7% CO₂ effect.
- **Steel Lab — Combined Policy Package preset**: the 3 confirmed interventions
  (carbon price, Comprehensive CCUS, scrap acceleration) run together for the
  first time — flagged repeatedly (ML-05/ML-07) as the highest-priority
  untested case. Result: 2070 CO₂ −64% vs baseline (398.9→142.8 Mt). Verified
  live via the real solver before shipping.
- **Compare page**: added a "National Total" aggregate (5-sector combined
  CO₂, cumulative Gt 2024–2070, explicitly-labelled non-official scale
  reference).

## NOT attempted this session, on purpose

Two items were flagged as "quick fixes" in prior docs but were judged too
risky to hack in without full test-suite validation against a 3000+ line
Pyomo model used for actual policy research:

- **ML-01 — NG supply cap** (analogous to the existing `h2_supply_cap`).
  Needs a real constraint in `optimization/constraints.py` plus config
  parsing, not the "3-line fix" it was informally described as. Skipped
  rather than risk silently corrupting a result someone might cite.
- **ML-02 — Route-specific CCUS toggle** (currently CCUS applies uniformly
  to all 4 eligible routes at once). Same reasoning: a real constraint
  change, needs validation against the steel test suite (494 passing /
  27 failing already — don't want to make that 28 without running it).

---

## Per-sector intervention status (research notes' own numbering)

| Sector | INT-01 | INT-02 | INT-03 | INT-04 | INT-05 |
|---|---|---|---|---|---|
| **Steel** | CCTS carbon price — ✅ confirmed, ✅ now live (Combined Package) | Delayed H₂ cost — sensitivity (cap-binding, no effect) | Comprehensive CCUS — ✅ confirmed, ✅ now live (Combined Package) | SEC acceleration — sensitivity (adverse, efficiency paradox) | Scrap acceleration — ✅ confirmed, ✅ now live (own slider) |
| **Cement** | RDF/MSW alt-fuel ramp — proposed, **not run** | SEC/efficiency trajectory — proposed, **not run** | CCUS pilot-to-scale ramp — proposed, **not run** | CCTS-faithful intensity signal — ran (price-proxy): minimal effect, confirms CEEW's own finding | NITI 2026 roadmap demand — ran: **INFEASIBLE**, genuine finding (model capacity growth can't match roadmap demand) |
| **Aluminium** | PFC/anode-effect reduction — proposed, **not run** | Captive nuclear power — proposed, **blocked** (no cost source exists anywhere) | CCUS on captive coal power — proposed, **not run** | Scrap cap vs NITI trajectory — ran: real 32% intensity reduction, largest payoff of any override-only case | CCTS carbon signal — **screened out**, insufficient evidence |
| **Fertiliser** | Green-ammonia blending ratio — proposed, **not run** | NG-SMR vs Coal-Gasif recalibration — proposed, **not run** | Electrolyser/green-H₂ supply scale-up — proposed, **not run** | Urea subsidy pass-through asymmetry — proposed, **not run** | Zero-carbon-price sensitivity — ran: 2070 intensity 4.4× worse, flags that the model's own carbon price (uncited) is doing most of the work |
| **Textile** | Industrial heat-pump route — proposed, **not run** | Time-phased RE-procurement — proposed, **not run** | CBAM-linked carbon price (weakest-evidenced) — ran: **zero measurable effect**, confirms the weak evidence, not just thin | Thermal SEC/efficiency trajectory — proposed, **not run** | Biomass supply-cap phase-out — proposed, **not run** |

**Reading this table**: "proposed, not run" means a model code change (new
route, new constraint, or new override key) is needed before it can be
tested at all — these are real engineering tasks, not quick toggles. 14 of
the 24 total candidates across 5 sectors fall in this bucket.

---

## Standing structural gaps (unchanged by this session)

1. **Workbook population never done for any of the 4 non-steel sectors**
   (source register, scenario register, data extraction, gap register) —
   each research note has a population plan, none executed.
2. **Combined/interaction runs** beyond steel's new Combined Policy Package —
   none of the 4 non-steel sectors have ever had 2+ interventions tested
   together.
3. **Cement's demand-figure conflict**: three non-reconcilable
   NITI-attributed production figures circulate for cement, never resolved
   to one source of truth.
4. **Aluminium's nuclear-power case** is the single largest unmodelled
   lever (India's own roadmap ranks it #2 priority) but is unquantifiable
   without an external DAE/NPCIL cost disclosure — not a modelling gap,
   a missing-source gap.
5. **Textile's evidence base** is the thinnest of the 5 sectors: one of its
   two source PDFs is Pakistan-specific (used only as generic background),
   and its one real India-specific intervention showed zero effect when run.
6. **Legacy dead code**: 4 `*-frontend/` + 4 `*-transition-model/` directories
   confirmed unused, still on disk (now gitignored rather than deleted, to
   avoid an irreversible deletion of their own embedded git histories without
   a separate explicit go-ahead).

---

## If continuing, suggested next priorities (highest value first)

1. Pick ONE of the 14 "proposed, not run" cases per the model-feasibility
   notes each research file already has (lowest-risk ones are flagged as
   such in each file's §12/"Next Steps") and actually implement + validate
   it against that sector's own test coverage — don't do all 14 at once.
2. Workbook population for at least one non-steel sector, to unblock the
   long-pending source/gap registers.
3. A combined-intervention run for whichever non-steel sector has 2+
   already-executed single cases (cement has 2: INT-04 + INT-05).
