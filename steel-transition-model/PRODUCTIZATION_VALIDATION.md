# India Steel Transition Lab — Productization Validation

Validation evidence for the web application against the Phase-18 acceptance
criteria. All checks were executed locally (Windows, repo root
`D:\niti\steel-transition-model`).

---

## 1. Acceptance criteria checklist

| # | Criterion | Evidence |
| --- | --- | --- |
| 1 | User can open the application | `npm run build` succeeds (14 routes); dev server serves the UI at `localhost:3000` |
| 2 | User can select Control / CPS / NZS / uncertainty scenario | `/scenarios` exposes all five scenario cards; `/api/scenarios` returns them |
| 3 | Invalid combinations blocked | M1 activation rejected (422); EXTERNAL_PENDING routes rejected; unknown override keys rejected; bad uncertainty dimensions rejected — covered by `webapp/tests/test_api.py` gate tests |
| 4 | User can launch a real model run | `POST /api/runs` → 202 QUEUED; background thread runs the real `steel_model.run.run_experiment` |
| 5 | User sees run progress | Statuses QUEUED → RUNNING → OPTIMAL/FEASIBLE/INFEASIBLE/FAILED; frontend polls `GET /api/runs/{run_id}` |
| 6 | User sees technology mix | `/pathway` stacked share chart 2024–2070 (all six routes) |
| 7 | User sees H2 / electricity / CO2 / cost | `/pathway` KPIs + resource lines; `/energy`, `/emissions`, `/economics` dedicated pages |
| 8 | User sees uncertainty robustness | `/uncertainty` robustness table (presence, mean/min/max share, engine-derived classification) |
| 9 | User can inspect explainability | `/pathway/explore` "Why this pathway?" deterministic structured events |
| 10 | User can compare against Vol.4 | `/benchmark` Step-14 comparison with statuses + expandable rows |
| 11 | User can inspect provenance | `/assumptions` parameter explorer + `/runs/{id}/provenance` API |
| 12 | User can inspect pending data | `/data` pending-data section; PENDING/PENDING ECONOMICS badges everywhere |
| 13 | User can compare two runs | `/runs/compare` + `POST /api/compare` |
| 14 | User can download results | `/downloads` artefact groups; `/runs/{id}/download/{path}` with path containment |
| 15 | Baseline unchanged | Fresh Mode A solve through the API returns exactly `506,663.08615429624 M USD`; full research pytest suite green |
| 16 | Full backend + frontend test suites pass | backend `python -m pytest webapp/tests -q` (27 tests); frontend `npx vitest run` (22 tests); `next build` clean |

## 2. Regression evidence

- **Research suite:** `python -m pytest -q` — all research tests pass
  (includes baseline invariance tests).
- **Baseline invariant:** the web app never writes to the shared parameter
  registries; it only reads them. Fresh runs are constructed from the
  canonical `configs/runs/*.yaml` templates + `configs/optimization/*.yaml`,
  byte-identical scientific inputs to the official pipeline.
- **Engine import:** `python -c "import steel_model"` succeeds; the API boots
  with `engine_importable: true`.

## 3. Scientific guardrail evidence

- **No probability language** in UI or API output — "fraction of tested
  scenarios" is used throughout; asserted in the backend test suite.
- **No missing→zero** — `ParameterOut.value` is null for
  `scrap_intensity_Scrap-EAF` (bounds 1.00–1.15 only, no hidden base),
  `dri_charge_ratio_IF`, `existing_capacity_BF-BOF_mt`; asserted by
  `test_no_missing_to_zero_in_parameters`.
- **M1 gated** — `use_m1_electrolyser_learning: true` is rejected with the
  DEFERRED reason; asserted by `test_m1_gate`.
- **EXTERNAL_PENDING routes gated** — `Coal-DRI-EAF`, `Coal-DRI-IF`,
  `H2-DRI-EAF` cannot be enabled via custom runs; only the approved
  uncertainty-study diagnostic gate (engine-provided CEEW EXTERNAL economics)
  enables Coal-DRI-IF; asserted by `test_pending_route_gate`.
- **Classification reuse** — the uncertainty endpoint derives per-technology
  classification with the engine's own `classify_conclusion`; no new
  thresholds in the web app.
- **Honest scrap page** — only recorded demand is charted; supply/surplus
  explicitly marked not-recorded.
- **No carbon price** — stated on Emissions and Economics pages; the API
  never adds cost terms.

## 4. Test inventory

Backend (`webapp/tests/test_api.py`, 27 tests): health/status shape, scenario
list/detail, run list/status/recorded mapping, unknown-run 404, create-run
validation (unknown scenario/override, M1 gate, pending-route gate, bad
dimension), full control-run lifecycle (QUEUED → OPTIMAL with exact baseline
objective), results/diagnostics/benchmark/uncertainty/provenance endpoints,
files+download (incl. path-traversal rejection), parameters (incl. no-missing-
to-zero), sources, compare (incl. 404), uncertainty answers/no-probability
language, classification != UNRESOLVED for BF-BOF.

Frontend (`frontend/tests/`, 22 tests): format helpers, API client (base URL
resolution, launch/poll/get/list/compare/download URLs, error propagation,
404 handling, polling loop), component rendering (badges, states, charts
mount with data).

## 5. Manual smoke (recorded)

1. `uvicorn webapp.app.main:app` boots; `/api/health` returns
   `baseline_objective: 506663.08615429624`.
2. `POST /api/runs {scenario_id: "control"}` → `status: QUEUED`; polling
   converges to `OPTIMAL` with `objective: 506663.08615429624` in ~1 s.
3. `GET /api/runs/{id}/results` returns 2024–2070 yearly rows with six-route
   technology_shares.
4. `GET /api/uncertainty` returns ≥24 recorded scenarios with BF-BOF
   `presence_frequency: 1.0` and classification `ROBUST`.
5. Invalid M1 attempt → 422 with the DEFERRED reason.
6. `GET /api/runs/{id}/download/run_manifest.json` serves the file;
   `../` traversal attempt → 404.

## 6. Remaining limitations (unchanged science)

- M1 real-data learning remains DEFERRED (no real electrolyser dataset).
- Route-level fleet split remains incomplete (interpretability flagged).
- H2-DRI-EAF full-plant economics remain incomplete; Scrap-EAF scrap intensity
  remains an uncertainty dimension (1.00–1.15 t/t scenario bounds).
- The web app adds no scientific capability; it exposes the existing engine
  and recorded outputs honestly.
