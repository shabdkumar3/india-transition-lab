# STEP 18 — Web Application Completion Report

**India Steel Transition Lab** — Phase 18: interactive web application /
productization of the existing `steel_model` research engine.

---

## 1. Summary

Built a research-grade interactive web application that exposes the existing
research engine and recorded outputs through a validated REST/JSON API and a
Next.js frontend. The app is an **interface** — it contains no scientific
logic, adds no new ML, no new optimizer, and does not modify Vol.4, the MILP,
or any frozen parameter. The official Mode A baseline remains
`506,663.08615429624 M USD`.

## 2. Architecture

- **Backend** (`webapp/`): FastAPI wrapping `steel_model` — scenario registry
  + validation gates (`scenarios.py`), read-only data store over recorded
  artefacts (`data_store.py`), background run manager via threading
  (`run_manager.py`), Pydantic response schemas (`schemas.py`), endpoints
  (`main.py`). See WEB_APP_ARCHITECTURE.md.
- **Frontend** (`frontend/`): Next.js 15 + TypeScript + Tailwind + Recharts.
  14 routes, shared components (Sidebar, Charts, Badges, ui, TechDrawer),
  run-state context with `?run=` deep links. See UI_SPEC.md.

## 3. Pages (all delivered)

Overview, Scenario Builder, Assumptions Explorer, Main Results Dashboard,
Pathway Explorer ("why this pathway?"), Energy & Resources, Economics,
Emissions, Uncertainty / Robustness, Vol.4 Comparison, Data & Sources, Runs,
Run Comparison, Downloads. Sidebar navigation, responsive layout, technology
detail drawer everywhere.

## 4. APIs (all delivered)

`/api/health`, `/api/status`, `/api/scenarios[/{id}]`, `/api/runs` (POST
queue, GET list, GET `{id}` status/results/diagnostics/benchmark/uncertainty/
provenance/files/download), `/api/uncertainty[/dimensions]`, `/api/benchmark`,
`/api/parameters[/{id}]`, `/api/sources[/{id}]`, `/api/compare`. Full
contracts in API_SPEC.md.

## 5. Run flow

POST `/api/runs` → gate validation (unknown scenario/override, M1 gate,
EXTERNAL_PENDING route gate, dimension gate) → 202 QUEUED → background thread
builds a whitelisted RunConfig from the canonical `configs/runs/*.yaml`
template (uncertainty study uses the existing `PathwayScenarioEngine`) →
`run_experiment` solves with the existing engine → results + manifest written
to the existing results store → status polls to OPTIMAL/FEASIBLE/INFEASIBLE/
FAILED. Jobs persist to `webapp/runtime/jobs.json`; interrupted jobs are
marked FAILED on restart. No Redis/Celery (lightweight threading; upgradeable).

## 6. Data flow

Recorded artefacts are read from the existing store: `results/<id>/`
(manifests, results.json/csv, diagnostics, plots), `data/uncertainty`
(Step 18 study), `data/benchmark` (Step 14), `data/explainability` (Step 15),
`data/external` + `configs/optimization` (parameters/sources). The API never
writes to scientific data — only to `webapp/runtime/`.

## 7. Provenance handling

- Parameter registry surfaces provenance classes verbatim (V4 / TIMES /
  DERIVED / EXTERNAL / PROJECT_PROPOSAL / EXTERNAL_PENDING / ML_ESTIMATED /
  UNKNOWN) with source, year, bounds, and detail.
- Run provenance endpoint returns config path/hash, data hash, registry
  version, enabled modules, mode/scenario/solver.
- Assumption Explorer shows source title, organization, page/table,
  definition, system boundary, normalization, confidence, model effect, and
  whether the parameter is active in the current scenario.
- Missing values render as null/em-dash/badges — never as zero.

## 8. Scientific guardrails

| Guardrail | Mechanism |
| --- | --- |
| No probability language | "fraction of tested scenarios" enforced; test-asserted |
| No missing→zero | nullable values throughout; test-asserted for pathway dimensions |
| M1 blocked | always rejected (DEFERRED, no real dataset) |
| EXTERNAL_PENDING routes blocked | custom runs reject Coal-DRI-EAF/IF, H2-DRI-EAF; only the approved Step-18 diagnostic gate (engine CEEW EXTERNAL economics) enables Coal-DRI-IF |
| No silent config/param override | 9-key override whitelist; canonical templates; frozen parameters untouched |
| No fabricated explanations | "Why this pathway?" renders recorded deterministic events only |
| Classification reuse | engine's `classify_conclusion`, not new thresholds |
| Path security | download containment check; no eval/exec; no client-supplied config paths |

## 9. Tests

- **Research regression:** `python -m pytest -q` — all pass (baseline
  invariant).
- **Backend:** `webapp/tests/test_api.py` — 27 tests (endpoints, gates,
  schemas, run lifecycle incl. a real Mode A solve, downloads, compare,
  honesty assertions).
- **Frontend:** `npx vitest run` — 22 tests (format, api client incl. polling
  and 404 handling, components); `npm run build` — clean (14 routes).

## 10. Baseline regression

A fresh Mode A run through the API (`POST /api/runs` scenario `control`)
solves OPTIMAL with objective **506,663.08615429624 M USD** — identical to
the official baseline. Web-app code is additive; no scientific module changed.

## 11. Screenshots / local validation

Local run notes (Windows): API boots on `127.0.0.1:8000`; frontend dev server
on `localhost:3000`; health, scenario list, run queue/poll, results, compare,
uncertainty, and download flows all exercised via the API test suite and
manual smoke checks (see PRODUCTIZATION_VALIDATION.md §5).

## 12. Remaining limitations (unchanged science — not web-app defects)

- M1 real-data learning DEFERRED (no real electrolyser dataset).
- Route-level fleet split incomplete → interpretability flagged.
- H2-DRI-EAF full-plant economics incomplete; Scrap-EAF scrap intensity
  EXTERNAL_PENDING (scenario bounds 1.00–1.15 t/t); Coal-DRI charge ratio
  alternative source interpretations (IBM vs CEEW).
- The app cannot and does not resolve these — it reports them honestly.

## 13. Stop

Phase 18 deliverables complete. Per instruction, work stops here — no further
productization (no deployment infra beyond the documented local/reverse-proxy
path, no extra pages, no new features).
