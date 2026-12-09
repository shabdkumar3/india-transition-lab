# ITL — Consolidated Outstanding Work

*Compiled 2026-12-09, updated same day after a second, deeper pass. Pulls
together every gap flagged across `PROJECT_STATE.md` and the 5 sector
research notes into one place, plus what this session actually implemented
and verified (not just catalogued).*

---

## Done this session (2026-12-09) — implemented AND verified against real solvers

**Deployment**: fixed both the server-side (`BACKEND_URL`) and client-side
(`NEXT_PUBLIC_BACKEND_URL`) env vars pointing at dead backends; live site
verified working end-to-end in a real browser, including an actual Lab run.

**Doc correctness**: `PROJECT_STATE.md`'s stale `_v2`→`_v3` references fixed;
recorded that the steel test suite is now fully green (521/521 — the
documented 27 failures from 2026-09-01 no longer exist and were never
reported as fixed).

**Steel — 4 real model/UI changes, each tested before shipping:**
1. **Scrap collection rate slider** (INT-05, confirmed cost-saving
   intervention) — verified 0.80→0.90 gives +24.3% scrap / −10.7% CO₂,
   matching the documented RUN-5 finding exactly.
2. **Combined Policy Package preset** — runs all 3 confirmed interventions
   together (carbon price + Comprehensive CCUS + scrap) for the first time
   ever; flagged repeatedly as the top-priority untested case (ML-05/ML-07).
   Result: 2070 CO₂ −64% vs baseline (398.9→142.8 Mt).
3. **ML-01: NG supply cap** — a genuine new Pyomo constraint
   (`RES["natural_gas",t] <= cap`), mirroring the existing H₂ cap exactly.
   Disabled by default (no fabricated trajectory ships — no India-specific
   gas-availability figure for steel exists anywhere in this project).
   Verified: 521/521 tests still pass with it disabled; with a test-only
   synthetic cap enabled, NG-DRI-EAF 2050 production drops from 246.2 Mt
   (unconstrained artefact) to 26.6 Mt.
4. **ML-02: route-specific CCUS** — turned out to be a missing *UI* control,
   not a missing constraint (the model has always supported per-route
   capture rates). Added 4 route checkboxes to the Lab. Verified: BF-BOF-only
   CCUS vs all-4-routes gives meaningfully different 2050 CO₂ (660.2 vs
   255.1 Mt).

**Cement — 1 hidden feature surfaced:**
- **INT-03 (CCUS pilot-scale cap)** was already fully implemented in
  `cement_backend_v3.py` (brought in via this session's backlog commit) but
  had zero UI exposure and was never reported as done anywhere. Added a
  toggle; verified it holds CCUS-Blended at exactly NITI's stated 0.67 Mt/yr
  pilot target through 2035 (vs 49.8 Mt unconstrained), converging with
  baseline by 2070 once the existing ramp logic takes over — confirms the
  research note's own hypothesis.

**Aluminium — 2 hidden features surfaced:**
- **INT-01 (PFC reduction)** and **INT-03 (CCUS on captive coal power)**
  were both already implemented in `aluminium_backend_v3.py`, again never
  exposed or reported. Added 2 toggles using the research note's own
  explicitly-labelled values (PFC: "an assumption... not a source-stated
  figure", carried verbatim into the UI tooltip; CCUS: CEEW/NITI-sourced
  85% capture from 2040). Verified: PFC trajectory moves 2050 CO₂
  60.16→53.42 Mt; CCUS gives a correctly small 60.16→60.54 Mt effect
  (it only touches one route's electricity-CO₂ term).

**Fertiliser — 1 hidden feature found, deliberately NOT wired to UI:**
- **INT-03 (Green-H₂ electrolyser supply cap)**, `h2_supply_cap_mt_nh3`, is
  already implemented and verified working (tested: a binding cap takes 2050
  Green-H₂ production from 20.3→10.2 Mt). Not given a Lab UI default,
  because doing so honestly requires an assumed electrolyser capacity
  factor to convert the research note's GW figure into Mt NH₃/yr, and the
  note does not supply one. Fabricating that assumption just to ship a
  toggle would violate this project's own provenance-gating discipline.
  **Needs a research-lead decision on capacity factor before this can get a
  UI default** — the mechanism itself needs no further engineering.

**Textile** — checked for the same pattern (`recycled_cap_pct`,
`recycled_cap_mult`); found `recycled_cap_pct` is parsed but never actually
consumed anywhere (dead parameter, only `rec_cap_mult` has any effect) —
flagged below as a minor cleanup item, not wired to anything.

---

## What this means for the per-sector intervention table

The "14 of 24 proposed, not run" framing from the first pass of this
document (below) is now **stale for 4 of those 14** — cement INT-03,
aluminium INT-01 and INT-03 turned out to already be implemented (just
unreported), and fertiliser INT-03 is implemented-but-undeployed pending one
sourcing decision. Updated count: **10 of 24 genuinely need new model code**,
not 14.

| Sector | INT-01 | INT-02 | INT-03 | INT-04 | INT-05 |
|---|---|---|---|---|---|
| **Steel** | CCTS carbon price — ✅ confirmed, ✅ live (Combined Package) | Delayed H₂ cost — sensitivity, no effect | Comprehensive CCUS — ✅ confirmed, ✅ live (Combined Package) | SEC acceleration — sensitivity, adverse | Scrap acceleration — ✅ confirmed, ✅ live (own slider) |
| **Cement** | RDF/MSW alt-fuel ramp — proposed, **not run** | SEC/efficiency trajectory — proposed, **not run** | CCUS pilot ramp — ✅ **implemented + live this session** | CCTS intensity signal — ran, minimal effect | NITI roadmap demand — ran, **INFEASIBLE** (genuine finding) |
| **Aluminium** | PFC reduction — ✅ **implemented + live this session** | Captive nuclear — proposed, **blocked** (no cost source anywhere) | CCUS captive coal — ✅ **implemented + live this session** | Scrap cap vs NITI trajectory — ran, real 32% reduction | CCTS signal — **screened out**, insufficient evidence |
| **Fertiliser** | Green-ammonia blending ratio — proposed, **not run** | NG-SMR vs Coal-Gasif — proposed, **not run** | Green-H₂ supply cap — ✅ **implemented, verified, blocked only on a CF sourcing decision** | Urea subsidy asymmetry — proposed, **not run** | Zero-carbon-price sensitivity — ran, 4.4× worse |
| **Textile** | Industrial heat-pump route — proposed, **not run** | Time-phased RE-procurement — proposed, **not run** | CBAM carbon price — ran, **zero effect** | Thermal SEC trajectory — proposed, **not run** | Biomass cap phase-out — proposed, **not run** |

---

## Standing structural gaps (still open)

1. **Workbook population** never done for any of the 4 non-steel sectors.
2. **Combined/interaction runs** beyond steel's Combined Policy Package —
   none of the 4 non-steel sectors have had 2+ interventions tested together
   (cement is the best-positioned: both its live INT-03 and already-run
   INT-04/05 could be combined in a future pass).
3. **Cement's demand-figure conflict**: 3 non-reconcilable NITI-attributed
   production figures, never resolved to one source of truth.
4. **Aluminium's nuclear-power case**: largest unmodelled lever, blocked on
   a missing DAE/NPCIL cost disclosure, not a modelling gap.
5. **Fertiliser's Green-H₂ cap**: implemented, needs one sourcing decision
   (electrolyser capacity factor) before it gets a UI default.
6. **Textile's evidence base** is the thinnest of the 5 sectors.
7. **Legacy dead code**: 4 `*-frontend/` + 4 `*-transition-model/`
   directories, gitignored not deleted (their own embedded git repos).
8. **Minor**: `recycled_cap_pct` in `textile_backend_v3.py` is parsed but
   never consumed — dead parameter, not wired to anything, flagged for a
   future cleanup pass (only `recycled_cap_mult` actually has effect).

---

## 10 remaining "proposed, not run" cases (need real new model code)

Cement INT-01/02; Aluminium INT-02 (blocked on sourcing, not engineering);
Fertiliser INT-01/02/04; Textile INT-01/02/04/05.

## If continuing, suggested next priorities (highest value first)

1. **Fertiliser's Green-H₂ cap** just needs ONE decision (capacity factor)
   from the research lead — lowest-effort item left, mechanism already done.
2. A combined run for cement (INT-03 pilot cap + INT-04 CCTS price + INT-05
   demand sensitivity together) — all 3 already individually live/run.
3. Pick one of the remaining 10 "not run" cases per each file's own §12
   risk-ranking and implement properly (this session's own experience: 3 of
   the last 4 "not run" items were actually already done — always check
   the live code first, not just the research note, before assuming new
   engineering is needed).
