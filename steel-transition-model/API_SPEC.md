# India Steel Transition Lab — API Specification

Base path: `/api`. Content type: `application/json`.

The API wraps the existing `steel_model` research engine and recorded research
outputs. It contains **no scientific logic**; it validates requests against
known schemas, queues runs, and returns recorded or computed artefacts.

---

## 1. Status & health

### GET /api/health

```json
{
  "status": "ok",
  "model_version": "…",
  "baseline_objective": 506663.08615429624,
  "data_store_ok": true,
  "engine_importable": true
}
```

### GET /api/status

Landing-page status. Returns `model_version`, `baseline_objective`,
`data_completeness` (existing route capacity, M1, scrap intensity,
route-transition interpretability — all honest), `latest_run`, recorded run
count, and the methodology strip.

---

## 2. Scenarios

### GET /api/scenarios

List of `ScenarioSummary`:

```json
[
  {
    "id": "control",
    "name": "Control / Mode A",
    "mode": "MODE_A",
    "description": "…",
    "runnable": true,
    "modules": [{"id": "m1", "label": "M1 electrolyser learning",
                  "state": "DEFERRED", "reason": "…"}],
    "policy_rules": ["…"],
    "tags": ["baseline", "diagnostic"]
  }
]
```

Scenarios: `control`, `cps`, `nzs`, `uncertainty_study`, `custom`.

### GET /api/scenarios/{scenario_id}

`ScenarioDetail` adds:

- `base_config` (whitelisted server path)
- `allowed_overrides` (closed key set)
- `gated_parameters` (EXTERNAL_PENDING routes for custom)
- `uncertainty_dimensions` (for `uncertainty_study`: `policy`, `scrap_level`,
  `dri_alternative`, `fleet_id` with the exact source-backed option lists)
- `data_completeness`

404 for unknown ids.

---

## 3. Runs

### POST /api/runs  →  202

Body (`RunCreate`):

```json
{
  "scenario_id": "uncertainty_study",
  "overrides": {},
  "uncertainty_params": {
    "policy": "CPS",
    "scrap_level": "SCRAP_LOW",
    "dri_alternative": "DRI_IBM",
    "fleet_id": "FLEET_CENTRAL"
  }
}
```

Response: `RunStatusOut` with `status: "QUEUED"`. Validation failures return
`422` with a human-readable gate message (unknown scenario, unknown override,
M1 gate, EXTERNAL_PENDING route gate, bad dimension).

### GET /api/runs

All runs (recorded + live), newest first. Each `RunStatusOut`:

```json
{
  "run_id": "…",
  "scenario_id": "control",
  "status": "OPTIMAL",
  "created_at": "…",
  "started_at": null,
  "finished_at": null,
  "error": null,
  "objective": 506663.08615429624,
  "recorded": true
}
```

### GET /api/runs/{run_id}

Poll target. Status vocabulary:

`QUEUED → RUNNING → OPTIMAL | FEASIBLE | INFEASIBLE | FAILED`

Recorded runs map their manifest `solver_status` onto this vocabulary. 404 if
unknown.

### GET /api/runs/{run_id}/results

`RunResultOut`: `run_id`, `scenario`, `objective`, `solver_status`,
`yearly_results[]` (year, production by route, technology_shares, H2,
electricity, coal, gas, ore, scrap, CO2, investment, total_cost), plus
interpretation lines, M1/ fleet/ data-completeness states, and
`economically_complete`. Missing fields stay null.

### GET /api/runs/{run_id}/diagnostics

`DiagnosticsOut`: `technology_diagnostics[]` (per tech/year unit effective
cost, share change, presence), `constraint_diagnostics[]`, `pathway_events[]`
(event_type, year, share_change, associated_drivers, active_constraints,
limiting_data, interpretation_status). Numeric fields are nullable.

### GET /api/runs/{run_id}/benchmark

`BenchmarkOut`: the Step-14 Vol.4 comparison — metric, model value, Vol.4
value, status (`MATCH | CLOSE | MATERIAL_DIFFERENCE | UNRESOLVED |
NOT_COMPARABLE`), definition/source/limitation notes.

> Note: the `run_id` path parameter is **inert** — the benchmark is a global
> recorded study (Step 14) and does not vary per run. The same payload is
> served by `GET /api/benchmark`. The parameter is kept for URL symmetry with
> the other run sub-resources.

### GET /api/runs/{run_id}/uncertainty

`UncertaintyStudyOut`: the Step-18 recorded study — `metrics`
(technology_stats with presence_frequency, share_mean/min/max,
fraction_of_tested_scenarios_above_threshold, and the engine-derived
classification), `answers` (A–F structured answers), `scenarios[]`, `source`.

Per-technology classification is derived **server-side using the engine's own
`classify_conclusion`** (reuse, not new science) because the recorded stats do
not carry it.

> Note: the `run_id` path parameter is **inert** — the robustness study is a
> global recorded artefact (Step 18) and does not vary per run. The same
> payload is served by `GET /api/uncertainty`.

### GET /api/runs/{run_id}/provenance

Config path/hash, data hash, parameter registry version, enabled modules,
mode/scenario/solver from the run manifest + config snapshot key list.

### GET /api/runs/{run_id}/files

List of downloadable artefacts (`name`, `kind`, `size_bytes`).

### GET /api/runs/{run_id}/download/{file_path:path}

Serves a single artefact. **Path containment check:** the resolved path must
stay inside the run directory and be a file, else 404.

---

## 4. Recorded studies

| Endpoint | Content |
| --- | --- |
| `GET /api/uncertainty` | Step-18 robustness study (same as `/runs/{id}/uncertainty`) |
| `GET /api/uncertainty/dimensions` | Dimension definitions with source notes |
| `GET /api/benchmark` | Step-14 Vol.4 benchmark |

---

## 5. Parameters & sources

### GET /api/parameters

Full parameter registry. Each `ParameterOut`: `id`, `name`, `value` (null
when unresolved — **never** silently zeroed), `unit`, `provenance`
(V4/TIMES/DERIVED/EXTERNAL/PROJECT_PROPOSAL/EXTERNAL_PENDING/ML_ESTIMATED/
UNKNOWN), `source`, `year`, `status`, `lower_bound`, `upper_bound`,
`detail` (definition, boundary, normalization, model effect, active-in-scenario).

### GET /api/parameters/{parameter_id}

Single parameter detail. Example: `scrap_intensity_Scrap-EAF` has
`value: null`, bounds `1.00–1.15`, provenance EXTERNAL_PENDING.

### GET /api/sources

Source registry: `source_id`, title, organization, type, year, coverage,
provenance classification.

### GET /api/sources/{source_id}

Single source detail.

---

## 6. Comparison

### POST /api/compare

Body: `{"run_id_a": "…", "run_id_b": "…"}`. Returns `CompareOut` with:

- `run_a`, `run_b` (`RunStatusOut`)
- `metrics[]`: objective, H2/electricity/CO2/investment/scrap at 2050 (a vs b)
- `technology_changes[]`: 2050/2070 share deltas + descriptive direction
  (`grows in B` / `shrinks in B` / `unchanged`)
- `notes[]` — explicitly descriptive, **no causal attribution**, and a
  reminder that shares are fractions of tested-scenario results, not
  probabilities.

---

## 7. Error contract

- `404` — unknown scenario/run/parameter/source/file.
- `422` — validation gate violation (message states exactly which gate).
- Other engine errors surface as `FAILED` run status, never as 500 with
  internal details.
