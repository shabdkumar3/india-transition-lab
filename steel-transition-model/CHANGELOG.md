# Changelog & Scientific Audit Log

All structural and scientific changes to the model specification are recorded in this log.

---

## [PHASE 25M — DRI-vs-SCRAP CATEGORY GUARDRAIL ("100% scrap" is Scrap-EAF only)] - 2026-08-17

**Scope:** scientific-correction audit of the "100% scrap DRI pathway" category
error. No baseline, MILP, Vol.4, M1, or freeze-registry changes. Official Mode A
remains exactly 506,663.08615429624 M USD (OPTIMAL); suite now 521 tests
(+5 guardrails).

**Audit outcome (all 10 requested checks):**
1. Every "100% scrap" occurrence in the repo is Scrap-EAF-scoped (model corner,
   NITI 100% Scrap-EAF CAPEX row, Xylia 1.05 pure-scrap EAF route, physical-
   feasibility bound). No DRI-route row carries a 100% scrap claim.
2. COAL_DRI_* charge-mix parameters: SCENARIO_ALTERNATIVES with FROZEN withheld
   (SC-16); Coal-DRI-EAF charge DEFERRED; GSI EAF aggregate (49% HM/28% CDRI/
   11% GDRI/13% scrap) explicitly NOT treated as a standalone DRI route.
3. CDRI_COAL_INTENSITY_SCEN: scenario range only (0.44-0.88, DRI share 0.40-0.80
   x 1.1 t coal/t DRI) — never a 1.0 DRI share; model input stays EXTERNAL_PENDING.
4. INTENSITY_NON_COKING_COAL_COAL_DRI_EAF/IF: EXTERNAL_PENDING, values invalidated.
5. No formula converts national scrap availability into DRI-EAF capacity — the
   SCRAP_EAF_MAX_FEASIBLE bound is Scrap-EAF-scoped and now explicitly labelled
   THEORETICAL ARITHMETIC BOUND.
6. TATA_LUDHIANA_EAF_CAPEX is not used in any DRI context (absent from charge/
   economics evidence files, configs, webapp, frontend). Ledger/master-evidence
   notes tightened: "Project-specific evidence for Scrap-EAF only; provides NO
   evidence for Coal-DRI-EAF or H2-DRI-EAF metallic charge ratios; must NOT be
   used to infer a 100% scrap DRI pathway."
7. SC-16 verified accurate; category rule added to its treatment and to the
   contradiction-handling rules (#6).
8. Route-economics + resource-intensity matrices: DRI routes carry documented
   co-charges (0.15-0.2 t/t, NITI Vol.4), never 100% scrap; Scrap-EAF intensity
   remains the sole null.
9. Frontend verified clean: all DRI route copy is ore-based; Scrap-EAF alone
   carries the 100% scrap description; scrap page keeps charge-share vs t/t
   separation.
10. New guardrail tests (tests/test_data_closure.py §8, +5): DRI charge-evidence
    rows must keep DRI share > 0 and scrap share < 1.0; no 100% scrap claim on
    DRI rows; Ludhiana evidence confined to Scrap-EAF files with disclaimer;
    ledger notes carry the Scrap-EAF-only rule; feasibility bound labelled
    theoretical and Scrap-EAF-only.

No new DRI scrap percentage was invented; unresolved charge boundaries remain
EXTERNAL_PENDING / SCENARIO_ALTERNATIVES exactly as designed.

---

## [PHASE 25L — REBUILD COMPLETION: SAVED SCENARIOS, COMPARE FILTERS, RUN STAGES] - 2026-08-17

**Scope:** closes the remaining spec gaps from the scratch rebuild. No scientific
inputs, MILP, Vol.4, baseline.yaml, M1, or freeze-registry changes. Official Mode A
remains exactly 506,663.08615429624 M USD (OPTIMAL); backend 516 tests; frontend
now 77 tests.

- **Saved scenarios (`lib/saved-scenarios.ts`):** localStorage persistence of
  named scenario states as share links; `savedScenarioUrl()` round-trips through
  the URL override state (tested). Scenario Lab gained a "Save this scenario"
  name input + save button and a saved list with Open (restores every lever) /
  Delete. Save flow verified in-browser (saved URL reproduces exact lever state).
- **Compare filters:** search box (matches run label/id) + scenario filter
  (Mode A / CPS / NZS / Custom) with a live "N runs match" counter; applied to
  both pickers. Verified: 714 runs filtered to 532 with "mode_a_baseline".
- **Staged run status:** the lab Run button now shows Queued → Running → Solving
  → Complete via `pollRun`'s onUpdate callback, with a calm "Queued → running →
  solving" helper line; failures show Failed + the error. No fake progress.
- Baseline-selection hardening (`pickBaselineRun`, Phase 25K) re-verified live:
  Overview shows the official Mode A baseline (506,663.09 M USD) even with
  recorded web/uncertainty runs present.

---

## [PHASE 25K — SCRATCH FRONTEND REBUILD: PREMIUM DESIGN + SCENARIO-FIRST LAB] - 2026-08-17

**Scope:** full frontend rebuild (design system, scenario-first workflow, semantic
value layer). No scientific inputs, MILP equations, Vol.4 content, baseline.yaml,
M1 estimator, or freeze registry were modified. Official Mode A remains exactly
506,663.08615429624 M USD (OPTIMAL); data hash unchanged; backend suite 516 tests;
frontend suite now 72 tests; production build passes (23 routes).

**Design system:** new editorial palette (paper/ink/steel/teal/copper) in
`tailwind.config.ts` and `app/globals.css` — large display type, generous
whitespace, restrained borders, technology-consistent colors.

**Semantic value layer (`lib/format.ts`, `components/ui.tsx`):**
- `classifyValue()` classifies every backend value as REAL_VALUE / REAL_ZERO /
  NOT_AVAILABLE / NOT_REPRESENTED / SCENARIO_ONLY / ESTIMATED; ~0 never renders
  as 0 when the meaning is missing. `fmtSemantic()` binds units only to real
  values. Negative zero normalized.
- `Value` component with `missing` prop (plain-language label); applied on
  Overview, Resources, Compare, and Scenario Lab result metrics.

**Scenario-first architecture:**
- `lib/scenario-context.tsx`: scenario + year + lab overrides live in the URL
  (`?scenario=nzs&year=2050&scrap=SCRAP_HIGH&dr=6&dyn=1`), persist across pages,
  survive refresh/new-tab, and are shareable. New `setOverrides` batch setter;
  pure `buildSearchParams`/`parseOverrides` exported and unit-tested.
- `lib/lab.ts`: pure lever→payload mapping. Non-baseline scrap/DRI levers route
  through the uncertainty-study diagnostic path; otherwise a custom Mode B run
  with whitelisted overrides (mode, discount_rate with provenance, dynamic
  scrap, deployment, enabled_routes). Pending routes are always blocked on the
  plain path. `leversToOverrides`/`overridesToLevers` make lab state round-trip
  through share links (tested).

**Pages rebuilt:** Overview (editorial hero, 4 hero KPIs + compact strip, single
pathway chart with Share/Production/Capacity toggle, "Why this happens"
explainer, CSV/JSON export), Scenario Lab (3-column: presets + levers | result |
interpretation; honest "Not available in this model" section), Compare, Pathways,
Technologies (2-col cards with shares), Economics (masked cost bars — missing =
"Not enough data", never zero), Resources (4 cards + vulnerability panel),
Scrap (feasibility envelope 22.7/27.3/30.3 Mt, plain-language factor),
Hydrogen (emerging-pathway framing), Emissions, Assumptions, Benchmarks,
Model Health (technical terms confined here).

**Run-selection fix (`lib/runs.ts`):** `pickBaselineRun()` prefers the official
`mode_a_baseline` recorded run — web/uncertainty runs can also be recorded, so
"any recorded run" is not a safe baseline fallback. `pickRunForScenario()`
routes Mode A to the official baseline; applied on Overview, Lab, Economics,
Energy, Hydrogen, Technologies. Run labels use plain language ("Recorded · …").

**Lab URL-state sync:** lever changes write non-default overrides into the URL
(no setState-during-render); a fresh link restores all levers exactly (verified
in-browser: NZS/2060/High scrap/CEEW DRI/6%/dynamic scrap all restore).

**Verified end-to-end:** NZS + High scrap run → OPTIMAL @ 1,406,477.75 M USD
(real backend solve), baseline comparison table renders with correct deltas and
"Not represented" H2 semantics; React console clean of render warnings.

---

## [PHASE 25J — FULL-PRODUCT FRONTEND QA: SEMANTICS, UNITS, RUN PICKERS] - 2026-08-17

**Scope:** frontend QA + UX correction only. No scientific inputs, MILP equations,
Vol.4 content, baseline.yaml, M1 estimator, or freeze registry were modified.
Official Mode A remains exactly 506,663.08615429624 M USD (OPTIMAL); data hash
unchanged; backend suite now 516 tests.

**Centralized missing-value semantics (no misleading zeros):**
- Added `displayValue()` / `isMissing()` in `frontend/lib/format.ts`: null/NaN → em
  dash, ~0 → semantic label ("Not represented"/"Not available"), real values →
  formatted number. Negative zero is normalized everywhere via `nz()`.
- Overview: Scrap demand 0 (unresolved intensity) now renders "Not available";
  H2 demand 0 (route not represented) renders "Not represented"; duplicate-unit
  bugs fixed (e.g. "33.36 Mt Mt" → "33.36 Mt").
- Pathway / Emissions: KPI unit duplication removed; H2 KPI hides the unit when
  the route is not represented.
- Compare + Scenario Lab: Scrap/H2 headline metrics render "Not available" /
  "Not represented" instead of "0.00 Mt" when the value is a data condition.
- Energy/Resources: scrap and hydrogen cards use the same semantics.

**Run pickers (Compare, Pathway, Emissions):**
- New `RunPicker` component + `lib/runs.ts` helpers: recorded runs are grouped by
  scenario (newest first, capped per scenario) followed by the most recent web
  runs — no more flat ~665-entry dropdowns.
- Pathway/Emissions auto-align to the scenario context (pick the scenario's
  recorded run when the URL scenario changes) without fighting an explicit
  manual pick.

**Stale counts fixed (dynamic, not hard-coded):**
- Model Health `test_count` was hard-coded to 510; now the pytest session hook in
  `conftest.py` records the collected count to `webapp/app/validation_state.json`
  and `frozen_store.load_health_detail()` reads it (verified 516).
- Data hash now read from the newest recorded run manifest instead of a literal.

**Tests:** frontend suite 45 tests (added displayValue/isMissing semantics and
run-grouping/picker tests); production build passes (23 routes); backend 516
pytest + `import steel_model` + baseline run all green.

---

## [PHASE 25I — FRONTEND REFINEMENT: SIMPLIFY + SCENARIO LAB] - 2026-08-17

### 1. Scope
- UX/product refinement of the existing frontend. **No scientific backend
  logic, MILP, baseline.yaml, Vol.4, freeze registry, or M1 estimator
  changes.** Official baseline remains invariant at
  506,663.08615429624 M USD; data hash unchanged (d8b92675…).

### 2. Scenario-first product
- **ScenarioContext** (`lib/scenario-context.tsx`): URL-synced scenario +
  year selection (`?scenario=nzs&year=2050`) that persists across pages and
  is shareable via a one-click “Copy scenario link”.
- **Scenario Lab** (`/lab`): plug-and-play workspace with one-click presets
  (Baseline / High scrap / Low scrap / CEEW DRI / Cheaper–Expensive capital /
  Fast deployment / Dynamic scrap), levers for scrap intensity (1.00/1.15),
  Coal-DRI charge ratio (IBM 0.40 / CEEW 0.875), fleet scenario, discount
  rate, dynamic scrap, deployment dynamics and technology availability.
  RUN SCENARIO queues a real backend MILP job via the whitelisted override
  surface (`/api/runs`), polls it, and renders custom-vs-baseline results
  with delta arrows. No fabricated levers: only backend-supported overrides
  are exposed.
- **Compare** (`/compare`): pick two runs, see headline metrics and the
  technology-mix delta table.

### 3. Visual refinement
- **Overview**: editorial hero (“India Steel Transition”), prominent
  scenario/year selectors, 4 hero KPIs (cost, CO₂, electricity, technology
  mix) + compact secondary strip (scrap, H₂, investment, production), a
  single central pathway chart with Share/Production/Capacity toggle,
  “Why this happens” explainer with See-assumptions links, calm one-line
  model-status note, and CSV/JSON export.
- **Navigation regrouped**: Explore / Scenario Lab / System / Evidence.
- **Technologies**: light 2-column cards with 2030/2050/2070 shares and a
  progressive “Learn more” detail.
- **Scrap**: “Is there enough scrap?” — supply-vs-requirement chart,
  illustrative 1.10 t/t factor with a “Why the 1.10 factor?” disclosure.
- **Hydrogen**: “An emerging pathway” hero, H₂ demand vs awarded-supply
  chart, one concise status note with “Learn why”.
- **Economics**: single cost-by-technology bar chart; incomplete routes show
  no bar and “Not enough data” instead of fake zeros.
- **Resources**: four resource cards + a “what could constrain the pathway?”
  vulnerability panel.

### 4. Language rule (progressive disclosure)
- Default UI uses plain language: “From published data”, “Estimated”,
  “Scenario”, “Proposal”, “Not enough data” (`friendlyStatus`). Internal
  registry terms (FROZEN_EXTERNAL, CANDIDATE_DERIVED, EXTERNAL_PENDING,
  PROJECT_PROPOSAL) appear only on Assumptions and Model Health.
- No-fabrication contract retained: missing values never render as zero;
  incomplete routes are never declared competitive/uncompetitive.

### 5. Validation
- Backend: 516 tests pass; import OK; Mode A OPTIMAL at
  506,663.08615429624 M USD, data hash unchanged.
- Frontend: `tsc --noEmit` clean; production build passes (23 routes);
  34 vitest tests pass.
- End-to-end: Scenario Lab custom run and uncertainty-study run both solve to
  OPTIMAL through the real backend; scenario state verified to persist via
  URL across pages.

---

## [PHASE 25H — FRONTEND PRODUCTIZATION] - 2026-08-17

### 1. Scope
- **Frontend productization only.** Read-only API exposure + new screens.
  No scientific logic, MILP, baseline.yaml, Vol.4, freeze registry, or M1
  estimator changes. Official baseline remains invariant at
  506,663.08615429624 M USD; data hash unchanged (d8b92675…).

### 2. Backend (read-only exposure)
- New `webapp/app/frozen_store.py` — read-only loader for the frozen Phase 25
  registries (route completeness, route economics, scrap series/evidence,
  hydrogen evidence, model health). Missing values pass through as None /
  literal status strings; never coerced to zero.
- New endpoints (GET-only): `/api/routes`, `/api/route-economics`,
  `/api/scrap`, `/api/hydrogen`, `/api/health/detail`, `/api/frozen-registry`.
- New guardrail tests `tests/test_frozen_api.py` (6 tests): GET-only,
  six-route completeness, frozen baseline, no silent-zero in scrap series,
  H2 boundary labels, bundle consistency.

### 3. Frontend (Next.js 15 + Recharts)
- New shared components: `CompletenessBadge`, `HealthBanner`, `RouteCard`,
  `InterpretationPanel`, `lib/export.ts` (CSV/JSON export).
- New pages: **TECHNOLOGIES** (6 route cards with completeness badges),
  **SCRAP** (official availability series, 1.10 t/t feasibility envelope,
  provenance tags), **HYDROGEN** (India pilot status, evidence table, CAPEX
  boundary reconciliation), **MODEL HEALTH** (tests/baseline/hash/parameter
  counts/route completeness).
- **OVERVIEW rewritten**: scenario + year selectors, 7 KPI cards, hero
  technology-pathway chart, evidence-backed drivers, model-health banner.
- Sidebar restructured to the 12-screen product navigation (primary) +
  analysis tools (secondary).
- Accessibility: `:focus-visible` outlines, `prefers-reduced-motion` support,
  ARIA labels, color-safe badges with text labels (never alarmist red for
  normal scientific caveats).
- New frontend tests `tests/product.test.tsx` (10 tests).

### 4. No-fabrication contract (frontend)
- Missing / EXTERNAL_PENDING / CANDIDATE values render as their literal
  status; never as fake zero (guardrail-tested).
- Incomplete routes are labelled DATA-LIMITED, never "competitive /
  uncompetitive"; H2 not represented is shown as "not represented in current
  economics", not "unattractive".
- CAPEX boundaries (electrolyser incl./excl.) are labelled, never
  double-counted.

### 5. Validation
- Backend: 516 tests pass (510 + 6 new); import OK; Mode A OPTIMAL at
  506,663.08615429624 M USD, data hash unchanged.
- Frontend: `tsc --noEmit` clean; production build passes (21 routes);
  32 vitest tests pass.

---

## [PHASE 25G — FINAL ONE-SHOT COMPLETION] - 2026-08-17

### 1. Scope
- Final one-shot evidence completion. **No parameter promoted to FROZEN;
  official baseline unchanged** (506,663.08615429624 M USD invariant). No
  MILP, Vol.4, frontend, web app, or M1-estimator changes.

### 2. Evidence integrated (verified)
- **GSI 2025 PDF downloaded + page-verified** (`gsi_greening_steel_2025.pdf`,
  extract `mos_gsi_2025.txt`): EAF SEC 420–775 (avg ~480) kWh/t; **EIF SEC
  avg ~680 (range 580–800) kWh/t** (p.119); EAF scrap utilisation limited
  to 40–80%.
- **CEEW 2023 material-balance conversion factors** (1 t crude steel =
  1.25 coal-DRI / 1.10 gas-DRI / 1.10 scrap / 1.10 hot metal) as
  DERIVED_METHODOLOGY_ANCHOR; 1.10 t scrap/t = CANDIDATE_DERIVED for the
  Scrap-EAF model slot.
- **Gensol/Matrix 50 TPD 100% green-H2 DRI pilot** (Rs 321 crore, 50% govt
  support) — INDIA_H2_PILOT_CAPEX / PROJECT_SPECIFIC_EXTERNAL.
- **Global plant-level CAPEX cross-check (2025):** Scrap-EAF ~581 / BF-BOF
  ~561 / DRI-EAF ~501 USD/t; scrap feed ~400 USD/t — GLOBAL_CROSSCHECK.
- **TERI SNAPFI:** USD 9.3094bn BAT retrofit across 223 DRI plants;
  USD 220m per ~1 Mt coal→NG conversion — RETROFIT_CAPEX.

### 3. Updated
- Ledger 76 → 81 rows (CSV/YAML in sync); master evidence data 16 → 21 rows;
  `SCRAP_EAF_EVIDENCE.csv` → 17 rows; `H2_DRI_ECONOMICS_EVIDENCE.csv` → 20
  rows; `COAL_DRI_ECONOMICS_EVIDENCE.csv` → 18 rows;
  `SCRAP_AVAILABILITY_SERIES.csv` += 3 x 1.10-derived ceilings
  (22.73 / 27.27 / 30.33 Mt steel-equivalent, CANDIDATE_DERIVED).
- Source manifest += GENSOL-MATRIX-H2PILOT-2024, CEEW-2023-CONVERSION-
  METHODOLOGY, GLOBAL-PLANT-LEVEL-CAPEX-2025 (29 → 32 sources); GSI entry
  filename/extract now populated.
- Reports: FINAL_BACKEND_CLOSURE_REPORT.md, FINAL_SCRAP_AUDIT.md (§7),
  H2_DRI_ECONOMICS_FINAL_REPORT.md (§6c), DATA_CLOSURE_GAPS.md §1.13.
- Tests: `tests/test_backend_guardrails.py` +4 (32 in module): CEEW anchor
  not frozen, GENSOL pilot classification, GSI EAF/EIF SEC ranges, 1.10
  derived ceilings present.

### 4. Validation
- 510 tests pass; `import steel_model` OK; official Mode A baseline =
  506,663.08615429624 M USD (OPTIMAL, invariant; data hash unchanged).

---

## [PHASE 25F — FINAL CLOSURE + FREEZE] - 2026-08-16

### 1. Scope
- Final closure pass. **No parameter promoted to FROZEN; official baseline
  unchanged** (506,663.08615429624 M USD invariant). No MILP, Vol.4,
  frontend, web app, or M1-estimator changes.
- **H2_STATUS closed:** MoS/MNRE green-hydrogen steel pilots — Rs 455 crore
  till FY2029-30, 7 pilots (2 Scheme A 100% H2 DRI / 2 Scheme B H2 BF
  injection / 3 Scheme C partial shaft substitution); H2 green steel NOT yet
  commercially viable in India (PIB PRID 2113589). Pilot capacity excluded
  from existing fleet.
- **MNRE supply context:** NGHM SIGHT awarded green-H2 production 412,000
  t/yr (cumulative 862,000 t/yr per PIB PRID 2204464, Dec 2025) — supply-side
  context only.

### 2. New / updated
- `FINAL_ROUTE_ECONOMIC_COMPLETENESS.csv` — 6 routes, all economically_complete
  = FALSE with exact missing components.
- Ledger 74 → 76 rows (H2_INDIA_PILOT_STATUS_2024, H2_INDIA_MNRE_SUPPLY_2024).
- Master evidence data 14 → 16 rows; `H2_DRI_ECONOMICS_EVIDENCE.csv` → 19 rows.
- Source manifest += `MOS-H2-PILOTS-2024`, `MNRE-NGHM-SIGHT`.
- Reports: FINAL_BACKEND_CLOSURE_REPORT.md, FINAL_BACKEND_READINESS.md,
  H2_DRI_ECONOMICS_FINAL_REPORT.md (6b/6c), FINAL_FLEET_AUDIT.md,
  DATA_CLOSURE_GAPS.md §1.12.
- Tests: `tests/test_backend_guardrails.py` +3 (28 in module): H2 status is
  EMERGING/PILOT/NOT_YET_COMMERCIAL, pilots not in fleet, completeness matrix
  honest.

### 3. Validation
- 506 tests pass; `import steel_model` OK; official Mode A baseline =
  506,663.08615429624 M USD (OPTIMAL, invariant; data hash unchanged).

---

## [PHASE 25E — FINAL EVIDENCE PACK & INTEGRATION] - 2026-08-16

### 1. Scope
- Final evidence-pack integration. **No parameter promoted to FROZEN; official
  baseline unchanged** (506,663.08615429624 M USD invariant). No MILP, Vol.4,
  frontend, web app, or M1-estimator changes.
- M1 final compatibility test performed: **PAIRED_DATASET_READY upgraded to
  TRUE** (15/15 Nature SD pairs compatible); **M1_READY stays FALSE (NOT_FITTED)**.
- New primary source downloaded + page-verified: IEA *The Future of Hydrogen*
  Assumptions Annex 2019 (Steel + Hydrogen tables). MoC FY2023-24 coal import
  benchmarks verified (PIB/DGCIS).

### 2. Evidence integrated
- **IEA-FOH 2019 (Steel table):** H2-DRI-EAF CAPEX 945/855/755 USD/t incl.
  electrolyser, OPEX 16/18/20%, electricity 14.7/13.9/13.2 GJ/t, biomass
  1.9 GJ/t, H2 47–68 kg/t DRI, 95% DRI charge, 25-yr life, 95% availability;
  BF-BOF 600/23%; NG-DRI-EAF 590/25%; water electrolysis 900/700/450 USD/kWe.
  EXTERNAL_CROSSCHECK only (no electrolyser double-count — tested).
- **MoC/DGCIS FY2023-24:** coking 58.81 Mt (~USD 272/t), non-coking 205.72 Mt
  (~USD 104/t) import benchmarks (IMPORT_BENCHMARK; SC-21).
- **Scrap:** official series (25.58→33.36 Mt consumption; domestic 25–30 Mt/yr;
  imports 4.74–9.91 Mt/yr), SSR Policy 2019 70–80 MTPA (SCENARIO), EAF SEC
  420–775 kWh/t, EAF scrap charge share 40–80%, Tata Ludhiana derived
  ₹4,267 crore/Mtpa → `SCRAP_AVAILABILITY_SERIES.csv` + `SCRAP_EAF_EVIDENCE.csv`.

### 3. New machine-readable files
- `M1_FINAL_DATASET.csv` (18 rows, per-pair compatibility verdicts)
- `M1_FINAL_AUDIT.csv` (COST/DEPLOYMENT/PAIRED=TRUE; M1_READY/FITTED=FALSE)
- `SCRAP_AVAILABILITY_SERIES.csv` (official + policy + derived ceiling)
- `FINAL_MASTER_EVIDENCE_DATA.csv/.yaml` (14 rows, fully provenanced)

### 4. Updated
- `FINAL_EVIDENCE_LEDGER.csv/.yaml` (61→74 rows), `H2_DRI_ECONOMICS_EVIDENCE.csv`
  (+5), `COAL_DRI_ECONOMICS_EVIDENCE.csv` (+4), `SCRAP_EAF_EVIDENCE.csv` (+5),
  `FINAL_ROUTE_ECONOMICS_MATRIX.csv` (+3 EXTERNAL_CROSSCHECK),
  `FINAL_RESOURCE_INTENSITY_MATRIX.csv` (+4), `source_manifest.yaml`
  (+IEA-FOH-2019, +MOC-IMPORTS-FY2024).
- Reports: `FINAL_BACKEND_CLOSURE_REPORT.md` (final decision table),
  `FINAL_BACKEND_READINESS.md`, `FINAL_M1_AUDIT.md`, `FINAL_SCRAP_AUDIT.md`,
  `FINAL_RESOURCE_AUDIT.md`, `FINAL_ROUTE_ECONOMICS_AUDIT.md`,
  `SOURCE_CONTRADICTIONS_FINAL.md` (SC-20, SC-21; SC-19 updated),
  `DATA_CLOSURE_GAPS.md` (§1.11).
- Tests: `tests/test_backend_guardrails.py` +8 (25 total in module).

### 5. Validation
- 503 tests pass; `import steel_model` OK; official Mode A baseline =
  506,663.08615429624 M USD (OPTIMAL, invariant; data hash unchanged).

---

## [PHASE 25D-FINAL — INTEGRATION & FREEZE] - 2026-08-16

### 1. Scope
- Final integration and parameter freeze. Promoted H2-DRI-EAF plant CAPEX to CANDIDATE status in the freeze registry, parameter inventory, and readiness matrix based on newly acquired NITI, TERI, and Berkeley evidence.
- Registered newly acquired primary-source evidence across all databases and ledgers.
- Adjusted counts: 18 CANDIDATE / 17 EXTERNAL_PENDING.
- No baseline.yaml, MILP equations, frontend, or web app changes. Baseline invariance confirmed: 506,663.08615429624 M USD.

### 2. Evidence Integrated
- **CEEW 2023 Energy Efficiency CAPEX:** Corrected the USD 362 million misattribution to `CEEW_2023_COAL_DRI_EAF_EE_CAPEX` under status `CANDIDATE_EXTERNAL` (retrofit/abatement CAPEX, not greenfield).
- **H2-DRI-EAF Greenfield CAPEX:** Registered TERI 2024 scenario CAPEX (~USD 1.48bn) and Berkeley IECC 2026 baseline CAPEX (~USD 670/tpy).
- **Tata Steel Ludhiana EAF Project:** Registered the 0.75 MTPA, 100% scrap EAF investment (₹3,200 crore / ~514 USD/t capacity) commissioned March 2026 as a localized project CAPEX anchor (CANDIDATE_EXTERNAL).
- **Ministry of Steel Rajya Sabha Answer:** Registered the 27 March 2026 answer detailing scrap consumption (33.36 Mt FY24) and national EAF capacity (43.99 Mt FY26).

### 3. Verification & Validation
- Update `test_data_closure.py` to assert `CANDIDATE_EXTERNAL` for `CAPEX_ANNUALISED_H2_DRI_EAF_PLANT`.
- All 495 tests pass successfully.
- Baseline solves optimally to exactly `506,663.08615429624 M USD`.

---

## [PHASE 25D-FINAL — EVIDENCE ACQUISITION PASS] - 2026-08-16

### 1. Scope
- Final primary-source evidence acquisition pass (after the Phase 25D audit
  deliverables). No MILP, Vol.4, baseline.yaml, frontend, web-app, or M1
  estimator change. **No parameter promoted to FROZEN** (freeze registry
  unchanged at 24 records).

### 2. M1 boundary audit — blocker RESOLVED
- Downloaded and verified the actual sources: Zenodo 16417026 V2.0
  (coding-friendly cost database V1.0) and Buehler & Moest 2024 IJHE
  supplementary database (SI-1 Data Model, 549 CAPEX entries with
  Stack/System/Plant tags).
- All 15 Nature Scientific Data rows verified EXACT (4 dp) against the
  database `Actual_CAPEX_mean` rows; boundary confirmed SYSTEM-level
  (>=1 MWe, USD/kW, USD 2024) via the paper methods + authors' Appl. Energy
  2025 CAPEX definition + Buehler cross-check.
- M1 CSV: 15 Nature rows base_year corrected to 2024, system boundary note
  verified, confidence HIGH. `M1_BOUNDARY_AUDIT.csv` created (18 rows).
- M1 remains DEFERRED/NOT_FITTED: IEEE ISGT Asia 2023 companion gated;
  IEA capacity-vintage break at 2020 (SC-14); base-year harmonisation of the
  3 IEA/IRENA rows needed if included in a future fit.

### 3. Scrap availability — QUANTIFIED
- MoS GSI Report 2025 (downloaded): scrap consumption 33.36 MT FY24 (Table
  1.1 p.30), domestic availability 25-30 MT/yr, imports 4.74-9.91 MT/yr
  (Fig 1.7), 21% of crude steel via scrap route (sec 7.4.2), recycling
  policy 2030 scenario 70-80 MTPA.
- Derived (documented): 100% Scrap-EAF NOT physically feasible (needs ~151 MT
  scrap); max scrap-route output ~28-38 Mt/yr (~20-26% of current
  production). `SCRAP_EAF_EVIDENCE.csv` created.

### 4. India fuel prices — QUANTIFIED cross-checks
- PNGRB 2024 (p.17, downloaded): APM gas 7.3 to LNG 13 USD/mmBtu;
  1 t DRI ~1100 kg coal or 280 scm NG. CERC 2023-24: IEX open-access
  ~3.76 INR/kWh (~45 USD/MWh) to industrial 7-10 INR/kWh. Recorded as
  EXTERNAL_CROSSCHECK scenario candidates (not promoted).
- Coal-DRI coal intensity derivable as 0.44-0.88 t/t SCENARIO range (charge
  share x 1.1 t coal/t DRI); model input stays EXTERNAL_PENDING.

### 5. Coal-DRI / H2-DRI economics — boundary-labelled evidence
- GSI Table 1.2(b): national EAF aggregate feed 49% hot metal / 28% coal DRI
  / 11% gas DRI / 13% scrap — supports Coal-DRI-EAF DEFERRED (Indian EAFs
  are ISP-integrated, not standalone Coal-DRI-EAF).
- Berkeley IECC 2026: India H2-DRI-EAF LCOS ~USD 562/t (2030), H2 ~3 USD/kg
  — EXTERNAL_CROSSCHECK. CEEW/TERI retrofit figures classified
  RETROFIT_CAPEX (never greenfield route CAPEX).
- Evidence CSVs: `SCRAP_EAF_EVIDENCE.csv`, `COAL_DRI_CHARGE_EVIDENCE.csv`,
  `H2_DRI_ECONOMICS_EVIDENCE.csv`, `COAL_DRI_ECONOMICS_EVIDENCE.csv`,
  `M1_BOUNDARY_AUDIT.csv`.

### 6. Guardrail tests strengthened
- +4 tests in `tests/test_backend_guardrails.py` (now 17): Nature rows match
  frozen DB values + base_year 2024; M1 boundary audit CSV completeness;
  objective inputs no silent None->0; missing CAPEX for an enabled route
  raises instead of defaulting to zero.

### 7. Validation
- Full suite: 495 passed (491 + 4 new).
- `import steel_model` OK. Official Mode A baseline: OPTIMAL,
  506,663.08615429624 M USD (invariant).

---

## [PHASE 25D — FINAL BACKEND CLOSURE + DATA ACQUISITION] - 2026-08-16

### 1. Scope
- Final backend audit-and-guardrail phase; continued from the Phase 25C
  checkpoint (478 tests, JPC fleet closure intact, baseline
  506,663.08615429624 M USD).
- **No parameter promoted to FROZEN in Phase 25D** — freeze registry unchanged
  at 24 records. No changes to baseline.yaml, MILP equations, Vol.4, frontend,
  web app, or the M1 estimator.

### 2. New machine-readable deliverables
- `FINAL_BACKEND_PARAMETER_INVENTORY.csv/.yaml` — 99 parameters, full
  provenance fields (source/unit/currency/base-year/boundary/population/
  provenance/confidence).
- `FINAL_PARAMETER_READINESS_MATRIX.csv/.json` — 99 parameters, six-bucket
  readiness (56 FROZEN / 18 CANDIDATE / 8 PROJECT_PROPOSAL /
  17 EXTERNAL_PENDING).
- `FINAL_ROUTE_ECONOMICS_MATRIX.csv` (14 rows) and
  `FINAL_RESOURCE_INTENSITY_MATRIX.csv` (42 rows).
- `tests/test_backend_guardrails.py` — **13 new guardrail tests**: M1 pairing
  discipline (tech cost paired only with tech capacity, anchor equality 1e-6),
  inventory completeness, pending-stays-null (no silent None→0), priced-
  parameter currency/base-year, readiness taxonomy consistency, and official-
  baseline immutability snapshots (economics + resource prices).

### 3. New audit reports
- `FINAL_ROUTE_ECONOMICS_AUDIT.md`, `FINAL_RESOURCE_AUDIT.md`,
  `FINAL_SCRAP_AUDIT.md`, `FINAL_FLEET_AUDIT.md`, `FINAL_M1_AUDIT.md`,
  `FINAL_MODE_POLICY_AUDIT.md`, `FINAL_BACKEND_READINESS.md`,
  `FINAL_BACKEND_CLOSURE_REPORT.md`.

### 4. Scientific status (unchanged conclusions, now machine-enforced)
- No route is ECONOMICALLY_COMPLETE; 3 enabled routes PARTIALLY_COMPLETE.
- Scrap-EAF: 1.05 t/t FROZEN evidence, model input EXTERNAL_PENDING;
  availability explicitly unconstrained and flagged.
- M1: DEFERRED / NOT FITTED (COST=TRUE, DEPLOYMENT=TRUE,
  PAIRED=CONDITIONAL — per-row cost-boundary audit is the blocker).
- Coal-DRI charge: SCENARIO_ALTERNATIVES (IF) / DEFERRED (EAF).
- Coal-DRI-EAF: PARTIALLY_CLOSED (CAPEX candidate) / DEFERRED (full plant).
- H2-DRI-EAF: EXTERNAL_PENDING (boundary-labelled cross-checks only).
- Overall backend status: **BACKEND_READY_WITH_SCIENTIFIC_CAVEATS**.

### 5. Validation
- `python -m pytest -q` → **491 passed** (478 + 13 new).
- `python -c "import steel_model"` → OK.
- Official Mode A baseline → **OPTIMAL, 506,663.08615429624 M USD** (invariant).

---

## [PHASE 25C — FINAL SCIENTIFIC DATA CLOSURE] - 2026-08-16

### 1. Scope
- Final evidence-hunt phase; continued from the Phase 25B checkpoint
  (478 tests, JPC fleet closure intact, baseline 506,663.08615429624 M USD).
- No MILP equations, Vol.4, baseline.yaml, frontend, web-app, or M1 estimator
  changes. **No parameter promoted to FROZEN in Phase 25C** — freeze registry
  unchanged at 24 records.

### 2. Evidence verified and integrated
- **M1 / GAP 4 — pre-2020 deployment CLOSED.** Official IEA GHR 2021 chart
  "Global installed electrolysis capacity by technology, 2015-2020" data CSV
  extracted verbatim from the IEA chart page (no pixel-reading): ALK 133.77 ->
  175.76 MW, PEM 18.89 -> 89.26 MW, SOEC 0 -> 0.79 MW, Unknown 7.03 -> 21.12 MW
  (2015-2020); internally consistent with GHR 2021 p.116 (290 MW, 61% ALK,
  31% PEM, SOEC 0.8 MW) and p.117 CAPEX (ALK 1,000-1,400 / PEM 1,750 USD/kW).
  25 deployment anchors added -> `electrolyser_cost_deployment.csv` now 60 rows
  (18 cost + 42 deployment), all M1_ANCHOR_ONLY. 15 Nature SD point pairs now
  formed (numeric threshold met). Readiness: COST=TRUE, DEPLOYMENT=TRUE,
  PAIRED=CONDITIONAL (cost boundary unverified; IEA vintage break, SC-14),
  **M1 remains DEFERRED / NOT_READY — not fitted.**
- **Gap 2 (Coal-DRI charge) — official national IF reference identified.**
  MoS GSI Report 2025 p.30: standalone IF charge mix 59% DRI / 41% scrap
  (2023-24); gas DRI-EAF 85/15 (p.181, NG route); NSP 2017 policy scenario
  recorded (DR-EAF 63/35/2, DR-IF 80/20). FROZEN withheld (IBM ~40% DRI
  conflict, SC-16). Coal-DRI-EAF charge stays DEFERRED.
- **Gap 2/3 (Coal-DRI-EAF economics) — PARTIALLY CLOSED at CAPEX level.**
  NITI Aayog Vol.9 Annexure-2 p.75 page-verified (full official PDF):
  Coal-DRI-EAF 69,750; Coal-DRI-IF 10,000; 100% Scrap-EAF 6,000 INR million/Mt
  (2025 prices) as CANDIDATE_EXTERNAL; GSI SEC 7.0 Gcal/tcs (Fig ES5, p.7);
  FOM/VOM/lifetime still EXTERNAL_PENDING. USD 362m EE lead reconfirmed
  INVALIDATED (SC-13).
- **Gap 3 (H2-DRI-EAF economics) — CAPEX decomposition verified.** Nature
  Comms 2025 (Johnson et al.): EUR 716/tCS (100% DRI) incl. EAF + electrolyser
  (0.585 EUR/W) + shaft (308 EUR/tCS), EUR 2022, 20-yr lifetime
  (page-verified, PMC12518805); DIW 2024 (Huettel & Lehner DP 2082) medians
  EUR 592/886/t (attribution corrected — the brief's "2026 JRC" is actually
  DIW 2024, SC-15); NITI Aayog H2-DRI-EAF 69,750 row VERIFIED in the full
  document (SC-12 corrected). All CANDIDATE_EXTERNAL / cross-check only.
  FOM/VOM still EXTERNAL_PENDING. M1 interface unchanged.
- **Source manifest +3 sources (IEA-GHR-2021-ELECTROLYSER-CHART,
  NATURE-COMMS-2025-GREEN-STEEL, DIW-2024-GREEN-STEEL-CAPEX, GSI-2025-
  GREENING-STEEL; +4 total) and NITI entry corrected to the full table.**
  Evidence ledger expanded 24 -> 40 items (CSV + YAML regenerated from a
  single source). Closure matrix regenerated (phase 25C; +18 evidence rows;
  test updated). SOURCE_CONTRADICTIONS_FINAL.md: SC-12 RESOLVED, SC-13
  strengthened, +SC-14/15/16.

### 3. Validation
- 478+ tests pass (incl. updated closure-matrix phase assertion);
  `import steel_model` OK; official Mode A baseline invariant at
  **506,663.08615429624 M USD**.

---

## [PHASE 25B — EVIDENCE-BASED CLOSURE (FOUR REMAINING SCIENTIFIC GAPS)] - 2026-08-16

### 1. Scope
- Continued from the Phase 25 checkpoint; Phase 24A fleet closure untouched.
- Re-verified the four remaining gaps with broad web research; built
  evidence reports, an evidence ledger, and updated matrices.
- No MILP equations, Vol.4, baseline.yaml, frontend, or web-app changes.
- **No parameter promoted to FROZEN in Phase 25B.** Official baseline remains
  immutable (506,663.08615429624 M USD).

### 2. Outcome
- **Gap 1 (Coal-DRI charge): SCENARIO_ALTERNATIVES (retained).** Four evidence
  classes re-confirmed (IBM national avg ~40% DRI; CEEW 2024 cluster ~12.5%
  scrap; BigMint FY2025 59% DRI; technical lit 70-80% DRI) -> different
  populations, no single point promotable. Coal-DRI-EAF charge DEFERRED (IF
  data NOT borrowed). See COAL_DRI_CHARGE_RECONCILIATION.md.
- **Gap 2 (Coal-DRI-EAF economics): PARTIALLY_CLOSED at CAPEX-anchor level /
  FULL-PLANT DEFERRED.** NEW: NITI Aayog 2026 "Financing Needs" (Vol. 9, Feb
  2026) Coal-based DRI-EAF capital cost 69,750 INR million/Mt (2025 prices;
  ~840 USD/t) + BF-BOF 73,385 recorded as CANDIDATE anchors (NOT frozen;
  boundary not page-verified). Brief's "USD 362m CEEW" lead INVALIDATED (does
  not appear in any CEEW steel report; SC-13). CEEW report corrected to 2023.
- **Gap 3 (H2-DRI-EAF economics): EXTERNAL_PENDING (retained).** Claimed H2-DRI-
  EAF 69,750 INR/Mt from NITI Aayog NOT verified (only BF-BOF/Coal-DRI-EAF/
  NG-DRI-EAF rows located; SC-12). No single 2024-2025 component-level study
  located; uncited ranges only. IEA GHR 2024 boundary corroborates frozen
  452 USD/kWe.
- **Gap 4 (M1 dataset): deployment side materially strengthened, STILL
  DEFERRED/NOT_READY.** Verified IEA cumulative installed electrolysis
  capacity (year-end): total 0.33/0.57/0.70/1.39 GW (2020-2023) + ~2.0 GW
  (2024); technology split 2020-2023 (ALK 200/370/400/840 MW; PEM 110/150/240/
  300 MW; Other 20/50/60/250 MW) sums match totals exactly. 17 deployment
  anchors added to data/external/m1/electrolyser_cost_deployment.csv (18 -> 35
  rows); 7 technology-compatible cost-capacity pairs now recorded
  (ALK 2020-22, PEM 2020-23). COST_DATASET_READY=TRUE, DEPLOYMENT=PARTIAL,
  PAIRED=FALSE (7 < 15). M1 NOT fitted; use_m1_electrolyser_learning=false.

### 3. Evidence artifacts created/updated
- New: PHASE25B_FINAL_CLOSURE_REPORT.md, M1_DEPLOYMENT_EVIDENCE_REPORT.md,
  H2_DRI_ECONOMICS_EVIDENCE_REPORT.md, COAL_DRI_ECONOMICS_EVIDENCE_REPORT.md,
  COAL_DRI_CHARGE_RECONCILIATION.md, FINAL_EVIDENCE_LEDGER.csv/.yaml.
- Updated: data/external/m1/electrolyser_cost_deployment.csv (+13 IEA
  deployment anchors, 7 paired capacity values), data/external/m1/README.md,
  data/external/source_manifest.yaml (+3 sources: IEA-GHR-2024-ELECTROLYSER-
  DEPLOYMENT, NITI-AAYOG-2026-FINANCING-NEEDS, CEEW-2023-NETZERO-STEEL),
  SOURCE_CONTRADICTIONS_FINAL.md (SC-12, SC-13),
  DATA_CLOSURE_GAPS.md (1.9/1.10), FINAL_PARAMETER_CLOSURE_MATRIX.csv/.json
  (12 new Phase 25B evidence rows), data/completeness matrices (learning notes
  synchronized).

### 4. Verification
- Full suite: **478 passed**; `import steel_model` OK.
- Official Mode A baseline invariant at **506,663.08615429624 M USD**.

---

## [PHASE 25 — DEEP EVIDENCE ACQUISITION II (FOUR REMAINING SCIENTIFIC GAPS)] - 2026-08-16

### 1. Scope
- Re-assessed the four remaining scientific gaps (Coal-DRI charge, Coal-DRI-EAF
  economics, H2-DRI-EAF full economics, M1 dataset) with broad new research.
- No MILP equations, Vol.4, baseline.yaml, frontend, or web-app changes.
- Phase 24A fleet closure verified and left untouched.

### 2. Outcome
- **Coal-DRI charge: SCENARIO_ALTERNATIVES (retained).** CEEW 2024 cluster
  survey (~12.5% scrap avg, 30 plants, Bellary/Raipur/Raigarh) page-located and
  recorded as one evidence class; IBM (~40% DRI national avg), BigMint (59%
  DRI) and technical literature (70-80% DRI) retained. Different populations ->
  no single route-specific point promotable. Coal-DRI-EAF stays DEFERRED.
- **Coal-DRI-EAF economics: DEFERRED (retained).** CEEW 2024 DRI-plant-level
  intensities (ore 1.4-2.0, coal 0.9-1.6 t/t DRI, power 55-65 kWh/t DRI; p.6 /
  Figs 5,7,9) are per-tonne-DRI not route-level crude steel; full-plant
  CAPEX/FOM/VOM only from uncited commercial ranges -> NOT promotable.
- **H2-DRI-EAF full economics: EXTERNAL_PENDING (retained).** Vogl 2018 abstract
  verified verbatim (Lund portal): NO CAPEX figure in the abstract; the ~574
  EUR/t CAPEX in secondary summaries is full-text-only (gated) -> documented as
  SC-10, no promotion. Phase 23 frozen records unchanged.
- **M1 dataset: cost side strengthened, STILL NOT_READY.** New open-access
  peer-reviewed historical electrolyser CAPEX series (Vatankhah Ghadim et al.
  2025, Scientific Data, DOI 10.1038/s41597-025-05951-4; Zenodo 16417026)
  verified; 15 annual mean observations (alkaline 2015-2022, PEM 2015-2023,
  USD/kW, system-level) added to data/external/m1/electrolyser_cost_deployment.csv
  as M1_ANCHOR_ONLY rows (documented as SC-11). M1 remains DEFERRED/NOT_READY
  because the paired cumulative installed capacity (GW) deployment series is
  still absent. No synthetic data; M1 not fitted.

### 3. Files changed
- data/external/m1/electrolyser_cost_deployment.csv (3 -> 18 anchor rows)
- data/external/m1/README.md (Phase 25 section; data dictionary extended)
- data/external/m1/raw/ (Nature SD 2025 xlsx downloads, primary evidence)
- data/external/source_manifest.yaml (+NATURE-SD-2025-ELECTROLYSER)
- SOURCE_CONTRADICTIONS_FINAL.md (+SC-10, SC-11)
- DATA_CLOSURE_GAPS.md (1.7/1.8 Phase 25 status)
- PARAMETER_FREEZE_CHANGELOG.md (Phase 25 entry)
- FINAL_SCIENTIFIC_CLOSURE_REPORT.md (Phase 25 addendum)

### 4. Verification
- Full suite passes; import works; official Mode A baseline invariant at
  506,663.08615429624 M USD; Phase 24A JPC reconciliation untouched.

---

## [PHASE 24A — JPC FLEET CLOSURE (ROUTE-LEVEL NATIONAL CAPACITY/PRODUCTION)] - 2026-08-16

### 1. Scope
- Recovered the JPC-sourced route-level fleet tables inside the stored Ministry
  of Steel Annual Report 2025-26 extract (data/external/extracted/mos_ar_2025_26.txt,
  Annexure IV p.182 / Annexure V p.183, Source: JPC) and closed the route-level
  national fleet split as far as the source allows.
- No MILP equations, Vol.4, baseline.yaml, frontend, or web-app changes.

### 2. Closure outcomes
- **Route-level national PRODUCTION: CLOSED / FROZEN_EXTERNAL** — BOF 62.488 Mt
  (41.1%) / EAF 31.612 Mt (20.8%) / IF 58.080 Mt (38.2%); grand total
  152.180 Mt (Annexure V, Source: JPC).
- **Route-level national CAPACITY: SUBSTANTIALLY CLOSED** — producer rows of
  Annexure IV reconstruct EXACTLY to the 200.333 Mt grand total:
  BOF identifiable 34.109 (SAIL+RINL+NMDC+OTHER BOF) + NG-DRI-EAF 9.600 (AM/NS)
  + EAF-OTHER 9.323 + IF 81.920 (full IF fleet) + mixed producers 65.381
  (TSL 21.581 + JSW 34.200 + JSPL 9.600).
- **OTHER-EAF 9.323 Mt bucket added** to the fleet register — fixes the earlier
  register sum (191.01 Mt) to the exact 200.333 Mt.
- **FY2023-24 OTHER-IF row (68,797 kt = 68.8 Mt) matches the Phase-20 frozen IF
  aggregate** — internal consistency verified.
- **Producer-level reconciliation gap RESOLVED**: the 105.954 Mt Phase-20 gap is
  fully accounted by the Annexure IV producer rows (producer-level gap 0.0 Mt).

### 3. Retained sub-gaps (no fabrication)
- Mixed-producer internal route split (65.381 Mt) — JPC publishes TSL/JSW/JSPL
  as single producer rows without BOF/EAF split.
- EAF feedstock split (NG-DRI vs Coal-DRI vs scrap within 18.923 Mt) — Annexure
  IV does not split EAF by feedstock.
- Plant-level commissioning vintages — JPC capacity tables carry no
  commissioning years (vintages remain PARTIALLY CLOSED / SOURCE-LIMITED).
- State-wise capacity split — JPC state tables (pp.42/65/67/73/75) remain
  subscription-gated.

### 4. Artifacts
- `FINAL_JPC_FLEET_CLOSURE_REPORT.md`, `FINAL_FLEET_COVERAGE_REPORT.md` (new).
- `data/external/assets/JPC_ROUTE_CAPACITY_2024_25.csv`,
  `data/external/assets/JPC_STATE_CAPACITY_2024_25.csv` (CSV rewritten without
  '#' comment lines so DictReader parses cleanly).
- `india_steel_fleet_register.yaml` `jpc_route_capacity_fy2024_25` block;
  `FINAL_PARAMETER_CLOSURE_MATRIX.csv/.json` and
  `data/completeness/PARAMETER_COMPLETENESS_MATRIX.csv/.json` regenerated.

### 5. Verification
- Full suite: **478 tests pass**; `import steel_model` OK.
- Official Mode A baseline invariant: **506,663.08615429624 M USD**.
- New regression tests pin the JPC closure block, route CSVs, reconciliation
  (200.333 / 152.180 Mt exact), and the Annexure-V extract evidence.


## [PHASE 23 — FINAL SCIENTIFIC CLOSURE / DEEP EVIDENCE ACQUISITION] - 2026-08-15

### 1. Scope
- Broad multi-round evidence acquisition across all five remaining UI-flagged gaps
  (route-level fleet, Coal-DRI charge, Coal-DRI-EAF economics, H2-DRI full
  economics, M1 dataset) under Rule Zero.
- No MILP equations, Vol.4, baseline.yaml, or frontend changes.

### 2. Gap outcomes
- **GAP 1 (fleet): PARTIAL.** JPC FY2025-26 projection ~220.33 MTPA recorded as
  PROJECT_PROPOSAL context (fleet register); route-level crude split confirmed
  NOT published publicly by MoS/JPC → GAP retained, reconciliation gap 105.954 Mt
  reported as-is.
- **GAP 2 (Coal-DRI charge): SCENARIO_ALTERNATIVES retained.** Four evidence
  classes documented (IBM ~40% DRI national avg; CEEW ~12.5% scrap cluster;
  BigMint FY2025 IF 59% DRI; technical literature 70-80% DRI). Different
  populations → no single promotable point value. Coal-DRI-EAF stays DEFERRED.
- **GAP 3 (Coal-DRI-EAF economics): DEFERRED retained.** No page-verified
  full-plant economics beyond existing CEEW SME Steel 2026 EXTERNAL records.
- **GAP 4 (H2-DRI economics): PARTIALLY CLOSED.** +4 FROZEN_EXTERNAL records
  (electrolyser bounds 285/1067 USD/kWe IEA p.108; India levelised cost
  500-860 USD/t IEA Box 3.2 p.135; Vogl 2018 3.48 MWh/t and 361-640 EUR/t,
  abstract p.736). Vogl component split EXTERNAL only (page not verified).
  Full-plant CAPEX decomposition stays EXTERNAL_PENDING; route NOT_REPRESENTED.
- **GAP 5 (M1): DEFERRED / NOT_READY.** data/external/m1/ created with verified
  anchors only; no >=15-observation qualifying public series exists. M1
  untrained and disabled.

### 3. Data / registry changes
- data/external/external_parameter_freeze.yaml + .csv: 19 → **24 records**
  (+5 H2-DRI records).
- Root mirrors regenerated: FINAL_EXTERNAL_PARAMETER_FREEZE.yaml/.csv/.md (24).
- data/external/assets/india_steel_fleet_register.yaml: JPC FY2025-26 projection
  context block.
- data/external/source_manifest.yaml: +Vogl-2018, +IRENA-2020, +Schmidt-2017.
- data/external/m1/: README + electrolyser_cost_deployment.csv (M1_ANCHOR_ONLY).
- src/steel_model/audit/completeness.py: H2-DRI econ note (Phase 23 evidence) +
  REGISTRY_ECON_CLAIMS aligned (Coal-DRI EXTERNAL/MEDIUM; H2 EXTERNAL_PENDING/LOW).
- PARAMETER_COMPLETENESS_MATRIX.csv/.json regenerated.
- scripts/regenerate_freeze_md.py: new root-.md mirror generator.

### 4. Verification
- Official Mode A baseline remains **506,663.08615429624 M USD** (invariant,
  re-verified in every run).
- 5 runs executed: official Mode A, candidate data-closed Mode A (1,692,977.79),
  CPS Mode B, NZS Mode B, and the uncertainty study (24 scenarios + controls,
  all feasible).
- Test suite: **474 passed** (incl. new test_phase23_h2dri_promotions_are_page_verified).
- `import steel_model` OK.
- New deliverables: FINAL_SCIENTIFIC_CLOSURE_REPORT.md, SOURCE_CONTRADICTIONS_FINAL.md
  (SC-06..SC-09 added), DATA_CLOSURE_GAPS.md (Phase 23 update).

---

## [PHASE 22 — Final 3-Gap Scientific Research] - 2026-08-15

### 1. Scope
- Investigated the three remaining high-value scientific gaps (Gap 1: existing fleet/route split, Gap 2: Coal-DRI charge mix reconciliation, Gap 3: full H2-DRI-EAF economics).
- Executed under the strict evidence discipline of **Rule Zero**.
- Baseline invariant re-verified; no MILP, Vol.4, or frontend changes.

### 2. Gap Findings & Decisions
- **GAP 1 (Existing fleet / route split): UNRESOLVED / EXTERNAL_PENDING.** Re-verified that detailed route capacities and plant vintages are gated in paid JPC portals. Kept route-wise capacity at 0.0 to prevent silent data leakage. Reconciliation gap of 105.954 MTPA and aggregate contexts recorded.
- **GAP 2 (Coal-DRI charge mix): SCENARIO_ALTERNATIVES.** Reconciled the IBM (40% DRI) and CEEW (61% weighted average) induction furnace charge mixes, demonstrating they represent different scopes (national average of all units vs. DRI-IF route specific). Kept as scenario alternatives. Coal-DRI-EAF remains **DEFERRED** due to lack of EAF-specific Indian point value.
- **GAP 3 (Full H2-DRI-EAF economics): UNRESOLVED / EXTERNAL_PENDING.** Confirm thatDRI shaft, EAF, and BOP/EPC costs cannot be verified from a primary source, so `CAPEX_ANNUALISED_H2_DRI_EAF_PLANT` and `OPEX_FIXED_H2_DRI_EAF_PLANT` stay null. The route remains **NOT_REPRESENTED**.

### 3. Verification
- Official Mode A baseline remains **506,663.08615429624 M USD**.
- Test suite passes cleanly with **473 / 473 passed**.
- All scenario runs are fully reproducible and verified.

---

## [PHASE 21 — Final External Data Acquisition] - 2026-08-15

### 1. Scope

Final external data acquisition pass. Seven parallel research tasks executed across all
remaining scientific gaps (Gaps 1–8). No MILP, Vol.4, or frontend changes.

### 2. New Parameters Promoted

- **GRID_EMISSION_FACTOR_INDIA_2024**: 0.727 tCO2/MWh promoted to **FROZEN_EXTERNAL**
  (Source: CEA CO2 Baseline Database for the Indian Power Sector, Version 20.0, Dec 2024;
  FY2023-24 weighted average Combined Margin; Central Electricity Authority, Government of India).
  Purpose: anchors Mode B NZS green electricity pathway. Does NOT enter Mode A MILP objective.

### 3. Parameters Confirmed Unchanged

- `INTENSITY_SCRAP_SCRAP_EAF`: 1.05 t/t FROZEN_EXTERNAL — independent research confirms
  defensibility. IEA Roadmap 2020 range 1.05–1.20 t/t corroborates. Uncertainty 1.00–1.15 retained.
- `INTENSITY_COKING_COAL_BF_BOF`: 0.89 t/t EXTERNAL — IMC-2021 confirmed defensible.
  Coke rate (450–550 kg/THM) corroborating via coking yield conversion.
- `CAPEX_ELECTROLYSER_H2DRI`: 452 USD/kWe FROZEN_EXTERNAL — confirmed unchanged.
- `OPEX_ELECTROLYSER_H2DRI`: 7 USD/kWe FROZEN_EXTERNAL — confirmed unchanged.

### 4. Parameters Confirmed EXTERNAL_PENDING (no promotions possible)

- Coal-DRI-IF coal/ore intensities: DRI charge ratio remains SCENARIO_ALTERNATIVES
  (IBM 0.40 vs market 0.59–0.70). BigMint FY2025 data added as context (commercial, not primary).
- Coal-DRI-EAF coal/ore intensities: DEFERRED. No EAF-specific Indian charge ratio in primary source.
- H2-DRI-EAF full-plant CAPEX/FOM: NOT_REPRESENTED. Literature range 600–1200 USD/t found
  but no primary-source value with matching system boundary.

### 5. M1 Status Confirmed DEFERRED

Historical electrolyser cost+capacity paired dataset insufficient for learning curve fitting.
BNEF dataset paywalled. IRENA/IEA data has boundary inconsistency across years.

### 6. Fleet Context Updates

Phase 21 research identified two major 2024 BF-BOF capacity additions (context only):
- Tata Steel Kalinganagar Phase II: +5 Mt BF-BOF (commissioned September 2024)
- JSW Vijayanagar: +4.5 Mt BF-BOF (2024)
Existing fleet in model remains 0.0 (documented gap). Fleet register updated with notes.

### 7. DRI Charge Ratio — New Evidence (not promotable)

BigMint FY2025 commercial data added to fleet register as SCENARIO_ALTERNATIVES context:
- IF: 59% DRI / 37% scrap / 4% HM
- EAF: 37% DRI / 10% scrap / 53% HM
BigMint is a commercial price agency, not a primary source. Not promotable.

### 8. Grid / Electricity Parameters

- Grid emission factor 0.727 tCO2/MWh (CEA 2024): FROZEN_EXTERNAL (see Section 2)
- Industrial electricity price ~93 USD/MWh (CPI India): SCENARIO_NOTE only
  (model uses IEA 2020 central value 45 USD/MWh, labeled EXTERNAL)

### 9. Verification

- Official Mode A baseline: **506,663.08615429624 M USD** — EXACT MATCH (diff: 0.0)
- Test suite: **473/473 passing**
- `import steel_model`: verified

---

## [PHASE 20 — Final Scientific Data Resolution] - 2026-08-15

### 1. Scope
- Closed (or conclusively documented) the four remaining empirical gaps:
  fleet/route split, Scrap-EAF scrap intensity, Coal-DRI charge ratio,
  H2-DRI-EAF full-plant economics. **No MILP, Vol.4, or frontend changes.**

### 2. Data closure
- **GAP 2 CLOSED**: Scrap-EAF scrap intensity **1.05 t/t promoted to
  FROZEN_EXTERNAL** (Xylia et al. 2018, Energy Efficiency 11(5), Table 2
  p. 1063; IEA Roadmap 2020 Ch. 1 corroboration). worldsteel 0.88/0.71
  rejected (BLENDED route, boundary mismatch). Entry via Phase-20 candidate
  override only; shared registry stays null (baseline invariant).
- **GAP 4 PARTIAL**: electrolyser component FROZEN (452 USD/kWe CAPEX +
  7 USD/kWe/yr OPEX, IEA Roadmap p. 108); H2 full-plant records demoted to
  EXTERNAL_PENDING/null (the $685=158+527 decomposition is not verifiable
  in the stored extract). M1 stays DEFERRED; may scale only the electrolyser.
- **GAP 1 PARTIAL**: fleet register updated (JSW 34.2 MTPA aggregate,
  FROZEN_EXTERNAL; GSI/MoS Sept-2024 publication title resolved; fleet
  aggregation 60.176 + 34.2 = 94.376 known; reconciliation gap 105.954 Mt
  reported). Route-level split remains a documented GAP.
- **GAP 3 UNRESOLVED**: IBM (0.40) vs CEEW (0.875) IF charge conflict
  preserved as SCENARIO_ALTERNATIVES; Coal-DRI-EAF DEFERRED (no
  EAF-specific charge ratio).

### 3. Deliverables
- `FINAL_EXTERNAL_PARAMETER_FREEZE.yaml/.csv/.md` (root; sync-pinned to
  `data/external/external_parameter_freeze.yaml`),
  `SOURCE_CONTRADICTIONS_FINAL.md`, `FINAL_DATA_RESOLUTION_REPORT.md`,
  `FINAL_MODEL_INTERPRETABILITY_REPORT.md`,
  `PARAMETER_COMPLETENESS_MATRIX.csv/.json` regenerated (Scrap-EAF is the
  first route with COMPLETE economics + resources).

### 4. Runs (all execute)
- Official Mode A = **506,663.08615429624 M USD (invariant)**; candidate
  data-closed Mode A (1,692,977.79); CPS/NZS Mode B controls reproduce the
  baseline; uncertainty study (24 scenarios + controls, all feasible):
  BF-BOF ROBUST, Coal-DRI-IF CONDITIONALLY_ROBUST, others UNRESOLVED.

### 5. Tests
- 473 tests pass (`python -m pytest -q`); `import steel_model` OK; new
  Phase-20 regression tests; two guardrail tests updated deliberately.

---

## [STEP 18 — Web Application / Productization] - 2026-08-15

### 1. Scope
- Built the **India Steel Transition Lab** web application: an interface over
  the existing `steel_model` engine. **No scientific logic in the web stack**;
  the MILP, Vol.4 assumptions, frozen parameters, and the official baseline
  (`506,663.08615429624 M USD`) are untouched.

### 2. Additions
- `webapp/` — FastAPI backend: endpoints, Pydantic schemas, scenario registry
  + validation gates (M1 DEFERRED gate, EXTERNAL_PENDING route gate, unknown
  override rejection, uncertainty-dimension gate), read-only data store,
  threading run manager (QUEUED→RUNNING→OPTIMAL/FEASIBLE/INFEASIBLE/FAILED),
  endpoint tests (27).
- `frontend/` — Next.js 15 + TypeScript + Tailwind + Recharts UI (15 routes),
  run-state context, shared components, vitest tests (22), clean production
  build.
- Docs: WEB_APP_ARCHITECTURE.md, API_SPEC.md, UI_SPEC.md, DEPLOYMENT_GUIDE.md,
  PRODUCTIZATION_VALIDATION.md, STEP18_WEBAPP_COMPLETION_REPORT.md; this log
  and ARCHITECTURE.md updated.

### 3. Validation
- `python -m pytest -q` — research suite green (baseline invariant).
- Backend API tests green; a fresh Mode A run through the API solves OPTIMAL
  at exactly `506,663.08615429624 M USD`.
- Frontend build + vitest green.

### 4. Science unchanged
- M1 remains DEFERRED; route-level fleet split remains incomplete; H2-DRI-EAF
  economics and Scrap-EAF scrap intensity remain unresolved/scenario-bounded.
  The web app reports these honestly (PENDING badges, null values, no
  probability language).

---

## [Final Targeted Data Closure (Round 3)] - 2026-08-14

### 1. RULE ZERO Verdicts
- **BF-BOF/coking_coal — PROMOTED to 0.89 t/t** (IMC-2021, Ministry of Coal: 161 Mt
  coking coal / 181 Mt BF-route steel by FY2030 = 0.889, Table 1 pp.10-11). Supersedes
  the INVALIDATED 0.65 SEC single-fuel shortcut. Enters the model via the candidate
  config's `intensity_overrides` (BF-BOF/coking_coal = 0.89, EXTERNAL) — the shared
  registry stays null so the official baseline is byte-for-byte invariant.
- **Scrap-EAF/scrap — KEPT EXTERNAL_PENDING.** worldsteel 0.88/0.71 are the BLENDED
  recycled-EAF route (scrap + DRI/hot metal), boundary mismatch for the pure-scrap
  route; pure-scrap needs >= 1.0. Prior 1.1 INVALIDATED (uncited reciprocal).
- **Coal-DRI charge ratio — KEPT EXTERNAL_PENDING** (IBM IMYB 2022 ~40% DRI in IF
  charge vs CEEW 2024 ~12.5% scrap; conflict). 0.61/0.80 NOT promoted; prior 1.2/0.92
  coal and 1.2/0.92 iron-ore derivations INVALIDATED (CEEW values are per-tonne-DRI).
- **Route-level fleet — AGGREGATES CLOSED** (GSI/MoS Sept-2024: BF hot-metal 95.8 /
  EAF 36.61 / IF 68.8 Mt; FROZEN context); plant-level promotions (SAIL 19.676 per-plant
  via Rajya Sabha 27.03.2026 AU3982 + CAG-2025; RINL 7.3; Tata India 20.6; JSPL 9.6;
  NMDC 3.0). Route-level SPLIT stays a GAP — `existing_capacity_per_route_mt` remains 0
  (no fabrication; loader flag `existing_capacity_data_available = False`).

### 2. Files Changed
- `data/external/parameters/external_parameters.yaml`, `source_manifest.yaml` — IMC-2021,
  CAG-2025, WSA, IBM-IMYB-2022, MOS-GSI-2024 added; JPC gated; coking coal promoted;
  scrap/DRI coal → EXTERNAL_PENDING.
- `data/external/external_parameter_freeze.yaml` + `.csv` — coking coal 0.65→0.89 (IMC);
  scrap 1.1 and coal-DRI 1.2/0.92 + iron-ore 1.2/0.92 → null EXTERNAL_PENDING (INVALIDATED).
- `configs/resources/steel_intensities.yaml` — annotation-only (values stay null;
  official baseline invariance preserved).
- `data/external/assets/india_steel_fleet_register.yaml` + `.csv` — Round 3 promotions,
  aggregate capacities, DRI charge-ratio audit record.
- `configs/optimization/baseline_data_closed.yaml` — **rewritten** as clone of official
  baseline + `intensity_overrides` BF-BOF/coking_coal=0.89 (3 routes, existing capacity 0).
- `configs/runs/mode_a_data_closed.yaml` — **rewritten**: dropped stale
  `intensities_path`, `allow_external_pending`, and 6-route `diagnostic_overrides`.
- `tests/test_data_closure.py` — new (12 tests: registry invariance, override resolution,
  freeze files, fleet register, invalidation guard).

### 3. Runs (2026-08-14) & Finding
- `mode_a_baseline` (official, `d1084149`), `mode_a_data_closed` (`7fe99c61`),
  `mode_b_policy_cps` (`2e5a9924`), `mode_b_policy_nzs` (`8bf4d29c`) all OPTIMAL,
  objective **506,663.0862 M USD**, mix cornered 100% Scrap-EAF. All share data hash
  `d8b92675...` (candidate reads shared registry, not the stale data_closed registry).
- **Finding:** the coking coal promotion is correct but inert in the current costed
  space — BF-BOF production is 0 in every period, so the injected coal cost term never
  activates. Its effect would appear if BF-BOF entered the optimal mix. Coal-DRI
  routes remain outside the costed space (no frozen economics), so their closure
  actions have no numeric effect until economically enabled.

### 4. Verification & HARD STOP
- `python -m pytest -q` → **426 passed** (414 + 12 new); `import steel_model` OK.
- Official baseline objective invariant: 506,663.0862 M USD.
- **HARD STOP** — final targeted data closure complete. Unresolved gaps recorded in
  `DATA_CLOSURE_GAPS.md` (JPC gated, EAF feedstock split, IBM-vs-CEEW charge-ratio
  conflict). No further source acquisition, no ML, no web app, no MILP equation changes.

---

## [Economic Integration Audit] - 2026-08-14

### 1. Finding
The cornered 100% Scrap-EAF result is NOT caused by zero-cost BF-BOF/NG-DRI-EAF
(earlier report statement was directionally wrong). Full trace shows:
- BF-BOF effective cost **223.75 USD/t**, NG-DRI-EAF **334.60 USD/t**,
  Scrap-EAF **61.00 USD/t**.
- Scrap-EAF wins because its **scrap cost term is absent**: scrap intensity is
  `None` (EXTERNAL_PENDING), explicitly allowed via
  `provenance_gating.pending_intensity_allowances: ["Scrap-EAF/scrap"]`, and
  `constraints.py:129` maps `None -> 0.0`. With scrap at 250 USD/t the missing
  term is ~250 USD/t.
- This is a legitimate data-completeness limitation (pre-existing in Mode A),
  NOT a software bug zeroing valid coefficients. All valid V4/EXTERNAL/DERIVED
  values reach the objective. The `None->0` resolution is explicit and flagged.

### 2. Fix (integration gap)
Run artifacts (`results.json`) were dropping `economically_complete`,
`scrap_intensity_status`, and `interpretation` (serialised as null). Added
`economically_complete` and `interpretation` to `RunResultSchema`
(`src/steel_model/run_schemas.py`) and populated them in
`src/steel_model/run.py`. Every run now exports `economically_complete:
{Scrap-EAF: false}` and the "scrap cost term absent — data limitation, NOT a
cost conclusion" caveat; `total_cost` remains masked (`None`) while economics
are incomplete.

### 3. Deliverable
- Created [`ECONOMIC_INTEGRATION_AUDIT.md`](file:///D:/niti/steel-transition-model/ECONOMIC_INTEGRATION_AUDIT.md):
  route cost trace (tech card → registry → config → loader → objective →
  MILP coefficient), A–H root-cause checklist, Mode A vs CPS vs NZS coefficient
  comparison, provenance-rule verification, Scrap-EAF audit, economic
  completeness matrix, Mode B correctness check, regression, and scientific
  interpretability verdict.
- Regression: **414 tests pass**; Mode A objective byte-for-byte invariant
  **506,663.0862 M USD**; CPS and NZS Mode B both OPTIMAL.
- No invented economics, no Vol.4 changes, no new policy constraints, no M1
  changes.

---

## [Step 17B Mode B Policy Approval Gates] - 2026-08-14

### 1. Approval Decisions (frozen)
- **Gate A — APPROVED**: "no new capacity after year X" is implemented as `NCAP[i,t] = 0 for t > X` in variable bounds (`build_bounds`); existing capacity keeps operating until documented retirement.
- **Gate B — NOT APPROVED**: no Coal-DRI-EAF cutoff is imposed (Vol.4 names only Coal-DRI-IF). `load_baseline_inputs` raises a `ValueError` if a `Coal-DRI-EAF` cutoff is ever added to `mode_b_policy.ncap_cutoff_years` (fail-loud).
- **Gate C — APPROVED (Interpretation A)**: Vol.4 NZS scrap waypoints (20% 2025 / 30% 2050 / 40% 2070) are **post-solve diagnostics** (MATCH/BELOW/ABOVE), never MILP floors.
- **Gate F — APPROVED (staged)**: CPS = H2-DRI-EAF available from 2035, Coal-DRI-IF new-capacity cutoff after 2030; NZS = H2-DRI-EAF available from 2030, Coal-DRI-IF cutoff after 2030, NG-DRI-EAF cutoff after 2040, BF-BOF cutoff after 2060. Carbon price, emissions cap, Coal-DRI-EAF cutoff, hard scrap floor NOT added; green-electricity numeric parameters remain EXTERNAL_PENDING.
- Frozen in [`MODE_B_APPROVAL_GATES.md`](file:///D:/niti/steel-transition-model/MODE_B_APPROVAL_GATES.md) and `configs/policy/mode_b_policy.yaml` (status ACTIVATED, `approval_gates_cleared: 3`).

### 2. Deliverables
- Fixed `src/steel_model/optimization/model.py`: defined `ncap_cutoff_years`/`mode_b_label` (previously NameError), added `BaselineInputs` fields `route_availability_start_years`, `scrap_waypoints`, `explicit_non_rules`, `mode_b_policy_record`, and a `mode_b_policy` parsing block (Gates A/C/F) with Gate B enforcement; wired `ncap_cutoff_years` into `_solve_once` -> `build_bounds`.
- Created [`configs/optimization/mode_b_policy.yaml`](file:///D:/niti/steel-transition-model/configs/optimization/mode_b_policy.yaml) (dynamic scrap + `mode_b_policy` block; byte-for-byte Step 9 config plus policy).
- Created run configs [`configs/runs/mode_b_policy_cps.yaml`](file:///D:/niti/steel-transition-model/configs/runs/mode_b_policy_cps.yaml) and [`mode_b_policy_nzs.yaml`](file:///D:/niti/steel-transition-model/configs/runs/mode_b_policy_nzs.yaml).
- Added Gate C scrap-waypoint diagnostics (`generate_scrap_waypoint_diagnostics`, `ScrapWaypointDiagnostic` schema) and wired export into `src/steel_model/run.py`.
- Implemented [`tests/test_mode_b_policy.py`](file:///D:/niti/steel-transition-model/tests/test_mode_b_policy.py): 16 tests covering Gates A/B/C/F, Mode A invariance, and CPS/NZS solves. All pass.
- Mode A official baseline untouched; objective remains byte-for-byte invariant **506,663.0862 M USD**.

### 3. Run Results (Mode B policy, 2026-08-14)
- CPS: status OPTIMAL, objective 506,663.0862 M USD.
- NZS: status OPTIMAL, objective 506,663.0862 M USD.
- Mix is cornered 100% Scrap-EAF (same as Mode A); cutoffs are honored in bounds but inert to the cornered mix. H2 share 0% ("not represented"; H2-DRI-EAF not economically enabled). Gate C waypoints reported ABOVE in all three years.

---

## [Step 16 Reproducible Results & Experiment Pipeline] - 2026-08-14

### 1. Deliverables
- Created execution runner [`src/steel_model/run.py`](file:///D:/niti/steel-transition-model/src/steel_model/run.py) and schema models [`src/steel_model/run_schemas.py`](file:///D:/niti/steel-transition-model/src/steel_model/run_schemas.py).
- Created experiment script wrapper [`scripts/run_experiment.py`](file:///D:/niti/steel-transition-model/scripts/run_experiment.py).
- Implemented nine standard configuration YAMLs under `configs/runs/` and batch runner configuration `scenario_set.yaml`.
- Created batch execution script [`src/steel_model/batch.py`](file:///D:/niti/steel-transition-model/src/steel_model/batch.py) and compare utility [`src/steel_model/compare_runs.py`](file:///D:/niti/steel-transition-model/src/steel_model/compare_runs.py).
- Added standard compact plot generator [`src/steel_model/run_plots.py`](file:///D:/niti/steel-transition-model/src/steel_model/run_plots.py) using the non-interactive matplotlib `'Agg'` backend.
- Created documentation artifacts: `RESULTS_PIPELINE.md`, `REPRODUCIBILITY_GUIDE.md`, `RUN_CONFIGURATION_GUIDE.md`, and `STEP16_COMPLETION_REPORT.md`.
- Updated `ARCHITECTURE.md`, `VALIDATION_PLAN.md`, and `RESEARCH_RULES.md` to reflect Step 16 pipeline capabilities.
- Implemented six dedicated test suites under `tests/`: `test_run_pipeline.py`, `test_run_manifest.py`, `test_reproducibility.py`, `test_result_schema.py`, `test_run_comparison.py`, and `test_batch_runner.py`. All 351 tests pass cleanly.

### 2. Scientific Audit Log
- **Baseline Invariance**: Verified that solving the baseline configuration twice reproduces the exact objective value of **`506,663.0862 M USD`** with identical resource and emission trajectories.
- **Solver Statuses**: Logged feasibility for all ablation scenarios (7 OPTIMAL runs, 1 expected INFEASIBLE run under deployment constraints).

## [Step 15 Pathway Explainability & Diagnostics] - 2026-08-14

### 1. Deliverables
- Created explainability package under [`src/steel_model/explainability/`](file:///D:/niti/steel-transition-model/src/steel_model/explainability/) exposing schemas, cost decomposition, constraint slacks, crossovers, shift detectors, and plot utilities.
- Added runner script [`scripts/step15_explainability.py`](file:///D:/niti/steel-transition-model/scripts/step15_explainability.py) generating CSV, JSON outputs under `data/explainability/` and copying six compact plots into the artifacts directory.
- Created documentation artifacts: `EXPLAINABILITY_SPEC.md`, `PATHWAY_DIAGNOSTICS.md`, `EXPLAINABILITY_VALIDATION.md`, and `STEP15_COMPLETION_REPORT.md`.
- Updated `MODEL_FORMULATION.md`, `ARCHITECTURE.md`, `VALIDATION_PLAN.md`, and `RESEARCH_RULES.md` to reflect Step 15 logic.
- Implemented five dedicated test suites: `test_explainability.py`, `test_driver_decomposition.py`, `test_constraint_diagnostics.py`, `test_cost_crossover.py`, and `test_explainability_data_limits.py`. All 342 tests pass cleanly.

### 2. Model Integrity & Invariance
- Baseline Mode A objective remains byte-for-byte invariant: **506,663.0862 M USD**.
- Kept cost and resource components as `None` for data gaps (such as Scrap-EAF scrap cost and H2-DRI-EAF capex) rather than replacing them with zero.
- Confirmed zero-pressure division safety when available capacity is zero.
- Confirmed no leakage of synthetic learning coefficients.

---

## [Step 14 Vol.4 Benchmark Reconstruction & Consistency Assessment] - 2026-08-13

### 1. Deliverables
- Created the machine-readable Vol.4 benchmark register `configs/benchmark/vol4_register.yaml` (published quantities only; derivations documented).
- Implemented the benchmark module `src/steel_model/benchmark/` (register accessor, comparison classes with documented thresholds, definition-harmonization helpers, comparison engine, difference attribution, ablation, plots).
- Added the runner `scripts/step14_benchmark.py` producing `data/benchmark/v4_benchmark.csv/.json` (132 rows), `attribution.csv`, `ablation.csv/.json`, and five compact plots.
- Added the ablation config `configs/optimization/ablation_deployment.yaml` and demonstrated the +deployment layer is INFEASIBLE without route-level existing capacity.
- Added four test suites (`test_v4_benchmark.py`, `test_definition_harmonization.py`, `test_benchmark_status.py`, `test_difference_attribution.py`). All 334 tests pass.
- Created `V4_BENCHMARK_COMPARISON.md`, `DIFFERENCE_ATTRIBUTION.md`, `BENCHMARK_DATA_REGISTER.md`, `STEP14_COMPLETION_REPORT.md`; updated `MODEL_FORMULATION.md`, `ARCHITECTURE.md`, `VALIDATION_PLAN.md`, `RESEARCH_RULES.md`.

### 2. Model Integrity
- Baseline Mode A objective remains byte-for-byte invariant: **506,663.0862 M USD**.
- Differences are reported with explicit comparison/scientific status; nothing was silently reconciled and no new data was added to force agreement. H2 = 0 means "not represented", never "unattractive".
- Hard stop enforced: Step 15 NOT implemented; open data gates (scrap intensity, full-plant economics, route-level existing capacity, learning rates) remain documented and unfabricated.

---

## [Step 13 Uncertainty and Sensitivity Analysis] - 2026-08-13

### 1. Deliverables
- Created the uncertainty registry configuration `configs/optimization/uncertainty_registry.yaml` defining economic, physical, and circularity parameters, bounds, and provenance.
- Implemented `ScenarioRunner` in `src/steel_model/uncertainty/sensitivity.py` to run One-at-a-time (OAT) sensitivity and structured scenario overrides in-memory via copy-on-write inputs.
- Exported all results to flat CSV and nested JSON files under `data/sensitivity/`.
- Calculated and validated quantitative robustness metrics (feasibility rate, technology presence frequency, cost robustness).
- Created five documentation artifacts in the artifacts directory: `UNCERTAINTY_MODEL_SPEC.md`, `UNCERTAINTY_DATA_REGISTER.md`, `UNCERTAINTY_VALIDATION.md`, `ROBUSTNESS_ANALYSIS.md`, and `STEP13_COMPLETION_REPORT.md`.
- Updated `MODEL_FORMULATION.md`, `ARCHITECTURE.md`, `VALIDATION_PLAN.md`, and `RESEARCH_RULES.md` to integrate Step 13.
- Added four test suites: `test_uncertainty_registry.py`, `test_sensitivity.py`, `test_scenario_runner.py`, and `test_uncertainty_regression.py`. All 254 tests pass.

### 2. Model Integrity
- BASE scenario reproduces the exact baseline objective value of **506,663.0862 M USD**.
- Kept `b_elec` as `DEFERRED` and prevented synthetic learning parameters from leaking into production.

## [Step 12 M1 Electrolyser Learning] - 2026-08-13

### 1. Deliverables
- Audited the repository for the approved historical electrolyser cost/deployment dataset. Found 0 observations (data missing).
- Executed the scientific stop condition. Deferred OLS estimator fitting code to prevent cost/deployment data fabrication.
- Created documentation detail files: `M1_DATA_GAP.md`, `M1_IMPLEMENTATION_SPEC.md`, `M1_VALIDATION.md`, and `STEP12_M1_COMPLETION_REPORT.md`.
- Updated `ML_SYSTEM_SPEC.md`, `MODEL_FORMULATION.md` (Sections 7.1 and 9), `ARCHITECTURE.md` (Section 1.6), `DATA_DICTIONARY.md` (Table 1B), and `RESEARCH_RULES.md` (Section 5) to register the deferred status.

### 2. Model Integrity
- Baseline Mode A objective remains byte-for-byte invariant: **506,663.0862 M USD**.
- Verified all 228/228 tests pass successfully.

## [Step 11 Endogenous Technology Learning] - 2026-08-13

### 1. Deliverables
- Implemented Wright's Law learning curve formulations and the sequential convergence loop solver (`_solve_with_learning_loop`) in `BaselineMILP` to update CAPEX coefficients dynamically.
- Supported time-varying CAPEX representation in the objective function coefficient builder (`objective.py`).
- Added comprehensive unit and integration tests: `test_learning_curve.py`, `test_learning_loop.py`, and `test_learning_regression.py`. All 228 tests pass successfully.
- Documented model specs, data gaps, and validations in `LEARNING_MODEL_SPEC.md`, `LEARNING_DATA_GAP.md`, `LEARNING_VALIDATION.md`, and `STEP11_COMPLETION_REPORT.md`.

### 2. Model Integrity & Provenance
- Preserved all baseline technology cards' experience rates as `None` / `UNKNOWN` (no fabricated learning parameters entered the baseline model).
- Ensured Mode A remains 100% byte-for-byte invariant to the learning changes (Objective = $506,663.0862$ M USD).

## [Step 10 Technology Deployment Dynamics] - 2026-08-13

### 1. Deliverables
- Implemented construction lead times (earliest commissioning year bounds) and annual capacity ceilings.
- Verified that H2-DRI-EAF commissioning starts in 2030 (construction starting in 2027), and existing assets are exempt from lead times.
- Documented details in `DEPLOYMENT_MODEL_SPEC.md`, `DEPLOYMENT_DATA_GAP.md`, `DEPLOYMENT_VALIDATION.md`, and `STEP10_COMPLETION_REPORT.md`.

## [Step 9 Dynamic Scrap Circularity] - 2026-08-13

### 1. Deliverables
- Implemented cohort-based End-of-Life (EOL) scrap generation formulation using historical steel production cohorts (1990–2023) and model-solved future cohorts.
- Gated dynamic scrap off in Mode A and verified that Scrap-EAF operates within cohort scrap availability limits in Mode B.

## [Step 8 Baseline MILP — Control/Reference Optimization Engine] - 2026-08-13

### 1. Deliverables
- Implemented the baseline multi-period MILP in `src/steel_model/optimization/`:
  `variables.py` (decision-variable index + bounds), `constraints.py`
  (demand balance, capacity-activity, capacity evolution, retirement vintage,
  resource accounting, emissions), `objective.py` (discounted system cost,
  IEA annualised CAPEX basis), `solver.py` (HiGHS via scipy.optimize.milp),
  `results.py` (decoded results + diagnostics/interpretation), `model.py`
  (BaselineInputs, load_baseline_inputs, derive_annual_demand, BaselineMILP).
- Extended `configs/optimization/baseline.yaml`: start_years, availability
  (PROJECT_PROPOSAL, configurable), explicit source_unit/model_unit/
  conversion_formula on every resource price (gas kept as USD/MBtu).
- Created `tests/test_milp_synthetic.py` (tiny 2-tech 3-year known optimum =
  4700, hand-computed) and `tests/test_milp_baseline.py` (full Step 8 §20
  invariant suite).
- Created `BASELINE_MILP_SPEC.md`, `BASELINE_MILP_VALIDATION.md`,
  `BASELINE_DATA_LIMITATIONS.md`.

### 2. Model identity
- Labelled "Baseline MILP — economics-available route subset". Only routes
  with frozen full-plant economics enter the optimisation: BF-BOF,
  NG-DRI-EAF, Scrap-EAF. Coal-DRI-EAF, Coal-DRI-IF and H2-DRI-EAF are
  DISABLED with reason EXTERNAL_PENDING_FULL_PLANT_ECONOMICS and reported as
  data availability limitations — never as cost conclusions.
- Cost basis: IEA annualised CAPEX used as-is (NOT re-annualised, no PLF
  scaling); frozen Step-6 FOM+VOM; energy cost only via RES block (no
  FOM/VOM/energy double count). Discount 0.08 and availability 0.90 are
  configurable PROJECT_PROPOSAL parameters, labelled as such.
- Existing capacity: aggregate 200.333 Mt reported as context only;
  per-route existing capacity zero as a documented BASELINE DATA LIMITATION
  (technology-wise capacity unavailable); no production/PLF derivation.
- H2 demand is accounted physically where an H2 intensity exists, but the
  H2-DRI route stays disabled (EXTERNAL_PENDING full-plant economics).

### 3. Boundaries (hard stop, Step 8 §22)
- NOT implemented: M1, training, endogenous learning, dynamic scrap,
  deployment dynamics, uncertainty simulation, spatial model.
- Test suite grew from 105 to 152 passing tests; `import steel_model` OK.

### 4. Final polish (review items, 2026-08-13)
- **Gas-price conversion is now fully configuration-driven.** Each
  resource price entry in `baseline.yaml` explicitly carries
  `source_unit`, `target_unit`, `conversion_factor`, `conversion_operation`
  (`multiply`/`divide`) and `conversion_formula`; the loader applies the
  configured factor/operation verbatim and raises `ValueError` if the
  explicit metadata is missing — conversion is never inferred from unit
  strings (`model.py`). The old `unit_conversions` block was removed.
- **Provenance is read from configuration records, not hard-coded.**
  `discount_rate` is now a `{value, provenance}` mapping and availability
  provenance is read per route; `BaselineInputs` and `BaselineMILPResult`
  now carry `discount_rate_provenance`, `availability_provenance_by_route`
  and `resource_price_provenance` so results retain provenance
  (`model.py`, `results.py`, `objective.py`).
- **PLF / availability separation hardened.** The capacity-activity
  comment in `constraints.py` states AvailabilityFactor = physical
  operating limit and 80% PLF = investment-sizing convention (never
  conflated). Regression tests assert the constraint row coefficient is
  the configured availability (0.90) and that realised utilisation
  exceeds 0.80 — both fail if 0.80 is accidentally used as physical
  availability.
- **Dead code removed:** unused `DISABLED_REASON` import in `model.py`.
- **New regression tests** (9): config-driven gas conversion, missing
  conversion metadata fails loudly, conversion metadata exposed,
  discount/availability provenance from config, missing provenance
  fails loudly, result provenance retention, availability coefficient
  is configured (not PLF), utilisation exceeds PLF 0.80.
- Test suite grew from 152 to 161 passing tests; `import steel_model` OK;
  real baseline solves to OPTIMAL (objective ≈ 506 663 M USD) unchanged;
  synthetic known optimum (4700) unchanged.

---

## [Step 3A Final Demand Ingestion & Audit Cleanup] - 2026-08-12

### 1. Verification of Crude Steel Demand Anchors
- **Findings**: Verified anchor points directly from Vol. 4 Section 3.1 & Table 3.1: 2024 = 144.29 Mt, 2050 = 624.00 Mt, 2070 = 821.00 Mt. Confirmed that CPS and NZS share the exact same crude steel demand path.
- **Intermediate Years**: Recorded as genuinely absent in the source tables. No silent interpolation is applied to the primary baseline CSV.

### 2. Population Projections and Year Alignment
- **Findings**: Stated population figures are 2020 = 1,347M, 2025 = 1,411M, 2050 = 1,596M, and 2075 = 1,621M. 1,621M is verified as the 2075 population milestone, not 2070. The 2070 population is interpolated to 1,616 million (`[DERIVED]`).

### 3. Crude-to-Finished Yield Factor Gap Discovery
- **Findings**: Stated saturation limit of 450 kg/capita refers to apparent finished steel consumption per capita. Vol. 4 does not disclose a crude-to-finished yield factor.
- **Resolution**: Any yield factor (e.g. 0.88 or 0.90) is reclassified as **`[PROJECT PROPOSAL / EXTERNAL PENDING]`** and is not used in the baseline model.
- **Trajectory Strategy**: Baseline annual demand trajectory ($Demand_t^{\text{derived}}$) constructed via Piecewise Linear Interpolation. S-curve logistic model is kept strictly as an optional diagnostic simulation.
- **Headroom Text Removal**: Removed all text claiming a specific yield factor (e.g. 0.88) is justified "to prevent logit evaluation errors."

## [Step 7B M1 Transferability, Identifiability & Optimizer-Interface Audit] - 2026-08-13

### 1. Audit outcome
- Audited M1 (electrolyser learning-curve estimator) before implementation:
  cost-chain decomposition, registry compatibility, cost basis,
  identifiability, pooling, complexity, temporal validation, LR
  interpretation, global→India transfer, structural breaks, double
  counting, optimizer interface, Mode A/B gating.
- **Decision: APPROVED_AS_ELECTROLYSER_LEARNING (Option A).** M1 modifies ONLY
  the electrolyser component CAPEX ($CAPEX_{elec,t}$). Rejected as H2-cost
  learning (B), H2-DRI plant learning (C), steel-cost learning (D) —
  electrolyser manufacturing learning does not transfer to bespoke steel
  assets (electrolyser ≈ 50–70% of H2-DRI plant CAPEX, Vogl et al. 2018).
- Chose the BASE/LEARNING representation: M1 learning and the exogenous
  electrolyser cost curve are mutually exclusive (no double counting),
  enforced in schema/config.py.
- Config coherence gates added: M1 requires the outer sequential learning
  loop (`use_m1_electrolyser_learning` → `use_endogenous_learning=True`);
  Mode A blocks BOTH M1 and the exogenous electrolyser cost curve (frozen
  452 USD/kWe cross-section preserved).
- Cost basis anchored at frozen IEA 452 USD/kWe (2019 USD); provenance label
  GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO is mandatory.
- Historical data supports OLS log-log (Wright's law) with n ≥ 15 per
  segment; alkaline and PEM estimated separately (pooled-with-indicator as
  fallback); no escalation to neural networks.

### 2. Files
- Created M1_TRANSFERABILITY_AUDIT.md (full audit report, Options A/B/C,
  cost-chain diagram, double-counting audit).
- Created M1_INTERFACE_SPEC.md (exact output schema, trajectory function,
  optimizer interface, config gating).
- Created M1_DECISION_SUMMARY.md (decision, learned quantity, input data,
  output, interface, uncertainty, transferability verdict).
- Created `src/steel_model/ml/m1_spec.py` + `__init__.py` (output schema
  with `extra="forbid"`, LR-consistency validator, trajectory helper —
  specification only, no fitting code).
- Extended `schema/config.py`: `use_m1_electrolyser_learning` and
  `use_exogenous_electrolyser_cost_curve` flags; MODE_A blocks M1; mutual
  exclusivity validator.
- Added `tests/test_ml_guardrails.py` (spec/config-level guardrail tests).
- Updated ML_SYSTEM_SPEC.md, FINAL_ML_CANDIDATES.md, MODEL_FORMULATION.md
  (7.1), ARCHITECTURE.md (1.6), DATA_DICTIONARY.md (1B), RESEARCH_RULES.md
  (Section 5).

### 3. Boundaries
- No training pipeline, no OLS fitting code, no MILP changes, no neural
  networks / XGBoost / diffusion models, no Vol.4 changes.
- Tests: existing 85 + new M1 guardrails, all passing; `import steel_model` OK.

## [Step 7A Final ML Candidate Scientific Audit] - 2026-08-13

### 1. Audit outcome
- Audited every candidate in FINAL_ML_CANDIDATES.md against the seven-criteria gate.
- **No ML_REQUIRED / ML_POSSIBLE candidate exists.** Exactly one statistical
  module approved: M1 electrolyser learning-curve estimator (OLS log-log /
  Wright's law), documented in ML_SYSTEM_SPEC.md.
- Decisions: 1 STATISTICAL_MODEL_PREFERRED, 3 DEFER (diffusion, deployment
  ceiling, scrap collection), 3 DERIVABLE (scrap charge, ore intensity,
  physical scrap generation), 4 EXTERNAL_DATA_REQUIRED (tech-wise capacity,
  vintages, BF-BOF coking coal, Coal-DRI coal intensities), 6 DO_NOT_USE_ML
  (steel-route learning, future CAPEX/OPEX series, SEC, lifetime, prices).

### 2. Files
- Created FINAL_ML_DECISION_MATRIX.md (13-column decision record).
- Created ML_SYSTEM_SPEC.md (approved modules only).
- Updated FINAL_ML_CANDIDATES.md, MODEL_FORMULATION.md (7.1, 8A),
  ARCHITECTURE.md (1.6 ML Estimation Layer), DATA_DICTIONARY.md (1B),
  RESEARCH_RULES.md (Section 5).

### 3. Boundaries
- No training code written; no neural networks; no data collected beyond spec.
- MILP and Vol.4 assumptions unchanged; tests unchanged (85 passed).

## [Cross-Model Takeover Audit Completion] - 2026-08-12

### 1. Technology namespace integration
- Added a shared canonical route-ID authority in `src/steel_model/technology_ids.py`.
- Resolved the asset namespace mismatch by explicitly mapping legacy underscore IDs (for example `BF_BOF`) to canonical route IDs (for example `BF-BOF`).

### 2. Resource source-of-truth cleanup
- Synchronized technology card resource provenance with the audited Step 5 registry.
- Converted disputed coal and Scrap-EAF scrap values to explicit `null` pending entries.
- Reclassified technology-card ore intensities to `EXTERNAL_PENDING`.
- Aligned H2-DRI-EAF hydrogen provenance to `V4`.

### 3. Mode boundary enforcement
- Added config validation so `MODE_A` rejects `use_dynamic_scrap=True` and `use_endogenous_learning=True`.

### 4. Verification
- Verified editable install works.
- Verified clean `import steel_model` works after editable installation.
- Expanded test suite from 80 to **85 passing tests**.
