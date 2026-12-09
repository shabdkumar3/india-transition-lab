# India Steel Transition Lab — Deployment Guide

## 1. Prerequisites

- Python ≥ 3.10 with the repo's scientific dependencies installed (the
  existing `steel_model` environment: numpy, pandas, scipy, PyYAML, HiGHS via
  scipy's `milp`). The backend uses the **same environment** — the web app
  imports the existing engine, nothing is copied.
- Node.js ≥ 18 and npm for the frontend.

## 2. Backend (FastAPI)

```bash
cd steel-transition-model

# ensure the repo environment is active (e.g. venv / conda env used for the
# research engine), then install the web deps:
pip install -r webapp/requirements.txt

# run the API (repo root on PYTHONPATH is handled by webapp/app/__init__.py)
uvicorn webapp.app.main:app --host 127.0.0.1 --port 8000
```

Health check:

```bash
curl http://127.0.0.1:8000/api/health
```

Notes:

- The app reads recorded artefacts from `results/`, `data/uncertainty`,
  `data/benchmark`, `data/explainability`, `data/external`, and
  `configs/optimization` relative to the repo root. It writes only under
  `webapp/runtime/` (job state + generated run configs).
- Fresh runs call the existing `steel_model.run.run_experiment` pipeline and
  solve with scipy/HiGHS in a background thread. Recorded runs need no solver.
- CORS allows `http://localhost:3000` (dev). For production, proxy the API
  same-origin (reverse proxy `/api` → the backend) or extend the allowlist.

## 3. Frontend (Next.js)

```bash
cd steel-transition-model/frontend
npm install

# dev (API expected on http://127.0.0.1:8000 — see lib/api.ts for the base URL)
npm run dev

# production
npm run build
npm run start
```

The dev server runs on `http://localhost:3000` by default.

## 4. Configuring the API base URL

`frontend/lib/api.ts` resolves the API base. Defaults:

- `NEXT_PUBLIC_API_BASE` env var if set,
- else `http://127.0.0.1:8000` in development,
- else same-origin in production (reverse-proxied).

## 5. Job / process model

- Runs execute in an in-process background thread; `POST /api/runs` returns
  immediately (`QUEUED`). No Redis/Celery is required at this scale.
- `webapp/runtime/jobs.json` persists job state; a job still RUNNING when the
  server restarts is marked FAILED (honest — the run did not complete).
- The architecture is upgradeable: `RunManager` can later be swapped for a
  real queue without touching the API layer.

## 6. Running the tests

```bash
# backend (endpoints, gates, schemas; includes one real Mode-A baseline solve)
cd steel-transition-model
python -m pytest webapp/tests -q

# full research regression (must stay green — baseline invariance)
python -m pytest -q

# frontend
cd steel-transition-model/frontend
npx vitest run
npm run build
```

## 7. Production checklist

1. Run the API behind TLS (reverse proxy).
2. Proxy `/api` same-origin to the backend; remove dev CORS if not needed.
3. Set `NEXT_PUBLIC_API_BASE` (or rely on same-origin) before `next build`.
4. Verify `GET /api/health` reports `data_store_ok: true`.
5. Confirm a fresh Mode A run reproduces the official baseline
   `506,663.08615429624 M USD`.
6. Keep the results store read-only for the web app; back it up (it is the
   only source of recorded-run truth).

## 8. Known runtime notes

- The baseline solve takes ~1s; larger uncertainty members take longer. The
  UI polls `GET /api/runs/{run_id}` — no timeout issues expected.
- Do not run two `uvicorn` instances with the same `webapp/runtime/` (job
  state is process-local memory + a shared JSON file; a single instance is the
  supported topology).
