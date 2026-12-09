# India Steel Transition Lab — Web Application Architecture

This document describes the architecture of the interactive web application
("India Steel Transition Lab") that wraps the existing `steel_model` research
engine. The web app is an **interface only** — it contains no scientific logic
of its own.

---

## 1. Principle

```
┌─────────────────────────┐
│      NEXT.JS UI         │
│  (display only)         │
└────────────┬────────────┘
             │ REST/JSON
             ↓
┌─────────────────────────┐
│       FASTAPI API       │
│  validation · gating    │
│  run management         │
└────────────┬────────────┘
             │
             ↓
┌─────────────────────────┐
│  EXISTING steel_model   │
│  (MILP · scrap ·        │
│   deployment · learning │
│   uncertainty · bench-  │
│   mark · explainability)│
└────────────┬────────────┘
             ↓
┌─────────────────────────┐
│  EXISTING results store │
│  results/ · manifests/  │
│  data/uncertainty ·     │
│  data/benchmark         │
└─────────────────────────┘
```

Hard rules:

- **No scientific logic in the frontend.** React only requests metadata,
  submits runs, polls status, and renders results.
- **No scientific engine copied into the web project.** The backend imports
  `steel_model` (the existing package) as the research core.
- **No arbitrary Python execution.** Clients cannot inject config paths,
  execute code, or read local files. Config paths are whitelisted server-side.
- **No silent promotion.** EXTERNAL_PENDING parameters stay pending; M1 stays
  DEFERRED; missing values are never shown as zero.

---

## 2. Repository layout

```
webapp/                        # FastAPI backend (new)
  app/
    __init__.py                # sys.path bootstrap; MODEL_VERSION; REPO_ROOT
    schemas.py                 # Pydantic response schemas (stable contracts)
    data_store.py              # read-only loader for recorded artefacts
    scenarios.py               # scenario registry + validation gates
    run_manager.py             # background job layer (threading)
    main.py                    # FastAPI endpoints
  runtime/                     # created at first run (jobs.json, generated configs)
  tests/test_api.py            # backend endpoint + gate tests
  requirements.txt

frontend/                      # Next.js 15 + TypeScript + Tailwind (new)
  app/                         # 14 routes (App Router, client components)
  components/                  # Sidebar, Charts (Recharts), Badges, ui, TechDrawer
  lib/                         # api client, types, format helpers, run-context
  tests/                       # vitest (api client, format, components)
```

The web app **reads** from the existing research outputs:

- `results/<run_id>/` — `run_manifest.json`, `results.json`, `results.csv`,
  diagnostics, plots (recorded runs from Steps 8–16).
- `data/uncertainty/` — Step 18 pathway study (scenarios, robustness metrics).
- `data/benchmark/` — Step 14 Vol.4 benchmark comparison.
- `data/explainability/` — Step 15 diagnostics (pathway events, drivers).
- `data/external/` + `configs/optimization/` — parameter and source registries.

---

## 3. Backend

### 3.1 FastAPI application (`webapp/app/main.py`)

Endpoints (all under `/api`):

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/health` | Liveness + model version + baseline objective |
| GET | `/status` | Landing-page status (data completeness, latest run) |
| GET | `/scenarios` | Scenario list |
| GET | `/scenarios/{id}` | Scenario detail + allowed overrides + dimension options |
| POST | `/runs` | Validate + queue a run (202 QUEUED) |
| GET | `/runs` | Recorded runs + live web runs |
| GET | `/runs/{run_id}` | Run status (poll target) |
| GET | `/runs/{run_id}/results` | Yearly results |
| GET | `/runs/{run_id}/diagnostics` | Explainability diagnostics |
| GET | `/runs/{run_id}/benchmark` | Vol.4 benchmark (global recorded study; run_id inert) |
| GET | `/runs/{run_id}/uncertainty` | Robustness study (global recorded study; run_id inert) |
| GET | `/runs/{run_id}/provenance` | Config/data hashes + enabled modules |
| GET | `/runs/{run_id}/files` | Artefact list |
| GET | `/runs/{run_id}/download/{path}` | Download an artefact (path-whitelisted) |
| GET | `/uncertainty` · `/uncertainty/dimensions` | Recorded study + dimension definitions |
| GET | `/benchmark` | Recorded benchmark |
| GET | `/parameters` · `/parameters/{id}` | Parameter registry + detail |
| GET | `/sources` · `/sources/{id}` | Source registry + detail |
| POST | `/compare` | Descriptive 2-run comparison |

CORS is open only to `localhost:3000` (dev frontend). Same-origin proxying is
the production path.

### 3.2 Scenario registry + gates (`webapp/app/scenarios.py`)

Scenarios are **whitelisted**: `control`, `cps`, `nzs`, `uncertainty_study`,
`custom`. `validate_run_request` enforces:

1. **Unknown override keys rejected** — only
   `mode, scenario_name, discount_rate, use_dynamic_scrap,
   use_deployment_dynamics, use_endogenous_learning,
   use_exogenous_electrolyser_cost_curve, use_m1_electrolyser_learning,
   enabled_routes` may be overridden.
2. **M1 gate** — `use_m1_electrolyser_learning: true` is always rejected
   (DEFERRED; no real electrolyser dataset; blocks synthetic-M1 leakage).
3. **EXTERNAL_PENDING route gate** — `Coal-DRI-EAF`, `Coal-DRI-IF`,
   `H2-DRI-EAF` cannot be enabled without the approved diagnostic gate.
4. **Uncertainty-dimension gate** — dimension keys and values are validated
   against the closed sets (`policy`, `scrap_level`, `dri_alternative`,
   `fleet_id`).

### 3.3 Run manager (`webapp/app/run_manager.py`)

- Lightweight in-process job layer (`threading`) — no Redis/Celery. A POST
  `/api/runs` returns immediately with `QUEUED`; the frontend polls
  `GET /api/runs/{run_id}`.
- Status vocabulary: `QUEUED → RUNNING → OPTIMAL | FEASIBLE | INFEASIBLE |
  FAILED`.
- Execution calls the existing `steel_model.run.run_experiment` on a generated
  RunConfig YAML under `webapp/runtime/generated_configs/`.
- Standard scenarios resolve the canonical `configs/runs/*.yaml` template's
  `base_config` to the real `configs/optimization/*.yaml` and carry the
  template's overrides (this matches `run_experiment`'s contract: base_config
  is loaded as a plain optimization config).
- The uncertainty study uses the existing `PathwayScenarioEngine.build_config`
  (source-backed bounds only) and records the engine's CEEW EXTERNAL Coal-DRI-IF
  economics as `diagnostic_overrides` — the approved Step-18 diagnostic gate.
  Nothing is invented.
- Jobs persist to `webapp/runtime/jobs.json`; a job left RUNNING at restart is
  marked FAILED.

### 3.4 Data store (`webapp/app/data_store.py`)

Read-only. Loads recorded run manifests/results, diagnostics, benchmark,
uncertainty metrics/scenarios, parameters, and sources. Unknown or missing
artefacts return honest nulls — never fabricated zeros.

### 3.5 Schemas (`webapp/app/schemas.py`)

Pydantic response models: `HealthOut`, `ScenarioSummary/Detail/Module`,
`RunStatusOut`, `RunResultOut`, `DiagnosticsOut` (+ technology/constraint/
pathway-event sub-models with nullable numerics — per-run data legitimately
carries nulls), `BenchmarkOut`, `UncertaintyStudyOut`, `ParameterOut`,
`SourceOut`, `CompareOut`.

---

## 4. Frontend

- **Stack:** Next.js 15 (App Router), TypeScript, Tailwind CSS, Recharts,
  lucide-react icons. Client-side rendering; all data fetched from the API.
- **Run state:** `lib/run-context.tsx` (React context) holds the selected run
  across pages; deep links via `?run=<id>`.
- **Pages (14):** Overview, Scenarios (builder), Assumptions, Pathway (main
  results dashboard), Pathway Explorer (why-this-pathway), Energy & Resources,
  Economics, Emissions, Uncertainty, Benchmark (Vol.4), Data & Sources, Runs,
  Run Comparison, Downloads, plus the root landing page.
- **Shared components:** `Sidebar` (navigation), `Charts` (TechShareArea,
  MetricLines, CapacityBars — all with unit labels and tooltips), `Badges`
  (provenance / status / conclusion), `ui` (Kpi, Section, states), `TechDrawer`
  (right-side technology detail drawer).
- **Chart discipline:** 1 major chart + 2–4 supporting per page; interactive
  tooltips; unit labels; no full-page plot spam.
- **Honesty in the UI:** missing values render as em-dash (`—`) or explicit
  badges (`PENDING`, `COST INCOMPLETE`); the energy page shows only recorded
  scrap demand (no fabricated supply/surplus series); emissions page states
  scenario interpretation explicitly; no carbon price is ever shown.

---

## 5. Security & validation summary

| Threat | Mitigation |
| --- | --- |
| Arbitrary config path injection | Config paths whitelisted server-side; downloads path-validated (`Path.resolve` + prefix check) |
| Arbitrary Python execution | No eval/exec; only whitelisted scenario templates reach `run_experiment` |
| Direct local file access | Only the results-store tree is served, with path containment check |
| Silent EXTERNAL_PENDING promotion | Route gate in `validate_run_request`; `allow_external_pending` only for the uncertainty-study diagnostic gate |
| M1 without data | Always rejected |
| Unknown override keys | Rejected before scheduling |
| Frozen-parameter silent override | Only the 9 whitelisted keys are mutable |

---

## 6. Observability

- Request-level INFO logging (`steel_lab.api`): POST /api/runs logs run_id and
  scenario. Run completion/failure logged by the run manager. No secrets are
  logged (jobs are persisted without overrides in `list_jobs`).

---

## 7. Production notes

- The backend must run with the repo root importable (`steel_model` on the
  path). `webapp/app/__init__.py` bootstraps this relative to the file
  location.
- HiGHS/scipy must be available for fresh runs; recorded runs require no solver.
- See DEPLOYMENT_GUIDE.md for run/start instructions and
  PRODUCTIZATION_VALIDATION.md for the acceptance evidence.
