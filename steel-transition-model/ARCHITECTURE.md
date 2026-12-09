# Software Architecture Specification

This document details the modular software architecture for the India Steel Sector Transition model.

---

## 1. Component Overview
The codebase is structured into independent, highly focused components to separate data ingestion, technology configurations, dynamic physics modules, and optimization routines.

```mermaid
graph TD
    A[Configs / YAML] --> B[Data Loader]
    B --> C[Optimization Module]
    D[Technology Registry] --> C
    E[Assets Module] --> C
    F[Scrap Cohort Module] --> C
    G[Learning Update Loop] --> C
    M[ML Estimation Layer] --> G
    M --> D
    C --> H[Reporting / Post-Processing]
    U[Uncertainty & Sensitivity Module] --> C
    B[Vol.4 Benchmark Module] --> C
    B --> R[data/benchmark/]
```

### 1.1 Data Ingestion Module (`src/steel_model/data/`)
- **Baseline Ingestion**: Loads non-interpolated crude steel demand anchors from `steel_demand.csv`.
- **S-Curve Diagnostic**: Fits logistic regressions on per-capita finished steel consumption for validation.
- **Interpolation Handler**: Provides candidate piecewise linear or logistic time-series trajectories for annual optimization runs.

### 1.2 Technology Module (`src/steel_model/technologies/`)
- Parses technology YAML configuration cards.
- Separates physical Specific Energy Consumption (SEC) from physical input Resource Intensities.
- Separates uniform PLF capacity-cost scaling from physical availability factors.
- Route-level optimization coefficients are audited against the Step 5 resource registry.

### 1.3 Asset Registry Module (`src/steel_model/assets/`)
- Manages plant-level vintages, remaining lifetimes, and capacity surviving curves.
- Explicitly normalizes legacy underscore asset route IDs into canonical route IDs.

### 1.4 Scrap Cohort Module (`src/steel_model/scrap/`)
- **Core Scrap Equation**: Implements a pure cohort-based EOL scrap generation formulation using historical production cohorts (1990–2023) and model-solved cohorts (post-2024).
- **Sensitivity Check**: The 1.8 Gt aggregate stock figure is relegated to an optional feasibility sensitivity check in Mode B only.

### 1.5 Optimization Module (`src/steel_model/optimization/`)
- Formulates multi-period MILP.
- Solves the linear objective function minimizing discounted system cost.

### 1.6 ML Estimation Layer (`src/steel_model/ml/` — SPEC ONLY, implementation deferred)
- **Role**: estimation layer only; the MILP remains the decision engine.
- **Scope (Step 7A)**: exactly one approved module — M1 electrolyser
  learning-curve estimator (OLS log-log / Wright's law) per
  ML_SYSTEM_SPEC.md. All other candidates are DEFER / DERIVABLE /
  EXTERNAL_DATA_REQUIRED / DO_NOT_USE_ML per FINAL_ML_DECISION_MATRIX.md.
- **Scope (Step 7B audit)**: M1 is APPROVED_AS_ELECTROLYSER_LEARNING
  (Option A) — it modifies ONLY the electrolyser component CAPEX
  ($CAPEX_{elec,t}$); it never learns H2 production cost, H2-DRI plant CAPEX,
  or steel cost (M1_TRANSFERABILITY_AUDIT.md). Provenance label is mandatory:
  GLOBAL_STATISTICAL_ESTIMATE_APPLIED_TO_INDIA_SCENARIO.
- **Interface**: outputs parameters $\{b_{elec}, LR_{elec},\ uncertainty\}$
  consumed by the Learning Update Loop (Section 2) as an input cost
  coefficient; never decision variables (M1_INTERFACE_SPEC.md).
- **Contract code**: `src/steel_model/ml/m1_spec.py` defines the output schema
  (pydantic `extra="forbid"`) and the Wright's-law trajectory helper —
  specification and interface contract are complete, fitting code is deferred due to the missing dataset (M1_DATA_GAP.md).
- **Constraints**: temporal (walk-forward) validation mandatory; no random
  shuffling of future observations; mutually exclusive with exogenous
  electrolyser cost curves (`use_exogenous_electrolyser_cost_curve` — enforced
  in config, no double counting); M1 requires the outer sequential learning
  loop (`use_endogenous_learning=True`); Mode A never activates the layer
  (`use_m1_electrolyser_learning` and
  `use_exogenous_electrolyser_cost_curve` both blocked in MODE_A — the frozen
  452 USD/kWe 2019 cross-section is preserved).

### 1.7 Uncertainty & Sensitivity Module (`src/steel_model/uncertainty/`)
- **Uncertainty Registry**: Reads and validates parameter uncertainty bounds from `configs/optimization/uncertainty_registry.yaml`.
- **Scenario Runner**: Implements OAT sensitivity and named scenario combinations by applying parameter overrides to deep copies of `BaselineInputs` in-memory.
- **Robustness Calculator**: Computes feasibility rate, presence frequency, and cost robustness across scenario outputs.
- **Output Exporter**: Dumps full simulation outputs into structured JSON and CSV formats under `data/sensitivity/` for downstream reporting.

### 1.8 Benchmark Module (`src/steel_model/benchmark/`) — Step 14
- **Vol4Register**: Validated read-only accessor over the machine-readable Vol.4 register `configs/benchmark/vol4_register.yaml` (single source of truth for the Vol.4 side; fails loudly if a required section is missing).
- **Definitions**: Comparison classes (MATCH/CLOSE/MATERIAL_DIFFERENCE/UNRESOLVED/NOT_COMPARABLE) with documented thresholds, scientific status A–E, and definition-harmonization helpers (crude-vs-finished, production-vs-capacity, annualised-vs-overnight CAPEX, scenario, route/CCUS representation, unit conversions).
- **Engine**: `BenchmarkEngine.build_table` constructs the per-run comparison table (metric/year/scenario/ours/vol4/differences/unit/definition/source/status/limitation) and exports CSV/JSON.
- **Attribution**: Evidence-backed drivers for every MATERIAL_DIFFERENCE with a no-causality rule (attribution without evidence is rejected).
- **Ablation**: One-layer-at-a-time analysis (control → +scrap → +deployment → +learning) over run results.
- **Plots**: Five compact figures (demand, 2070 tech mix, CO2 intensity, green H2, ablation cost) with NOT_COMPARABLE annotations.
- **Runner**: `scripts/step14_benchmark.py` → `data/benchmark/{v4_benchmark,attribution,ablation}.{csv,json}` and `data/benchmark/plots/*.png`. The engine never alters model coefficients to force agreement.

### 1.9 Explainability & Diagnostics Module (`src/steel_model/explainability/`) — Step 15
- **Schemas**: Defines structured data models (`TechnologyYearRecord`, `TechnologyShift`, `ConstraintDiagnostic`, `CostCrossover`, `PathwayEvent`, `BenchmarkDiagnostic`) using Pydantic.
- **Costs**: Decomposes total effective cost into CAPEX, FOM, VOM, fuel, resource, electricity, and emissions costs per route. Unresolved data components are propagated as `None` (UNAVAILABLE) to prevent zero-replacement.
- **Constraints**: Computes available, used, slack, pressure, and binding status for demand, capacity, deployment, and circularity constraints.
- **Crossover**: Evaluates cost orderings and crossover events between economically complete routes.
- **Shifts**: Detects technology appearance/disappearance events, material share shifts, capacity additions, and retirements.
- **Plots**: Draws six compact visualization plots covering shares, additions, retirements, costs, pressures, and driver contributions.

### 1.10 Reproducible Execution Pipeline (`src/steel_model/run.py` & `configs/runs/`) — Step 16
- **Runner**: Exposes canonical CLI `python -m steel_model.run` loading, validation (gated boundaries for Mode A, M1 exclusivity, and `EXTERNAL_PENDING` inputs), data hashing, solving, and output compiling.
- **Run Configs**: Registered YAML configurations representing baseline, scrap, deployment, learning, and integrated scenarios under `configs/runs/`.
- **Schemas**: Validates configs (`RunConfig`), logs metadata (`RunManifest`), and canonical yearly outputs (`RunResultSchema` for identical JSON/CSV fields).
- **Compare**: `compare_runs.py` compares objective, resource usage, shares, and feasibility between run folders.
- **Batch**: `batch.py` validates all configurations first, executes them sequentially, captures errors, and prints batch summary reports.
- **Plots**: `run_plots.py` generates six standard compact plots utilizing non-interactive `'Agg'` backend.

---

## 2. Dynamic Update Loops (Mode B)
To resolve endogenous learning without introducing non-linearities in a single solver run, we use **Outer Sequential Iteration**:

```mermaid
graph TD
    A[Initialize CAPEX] --> B[Solve MILP]
    B --> C[Compute Cumulative Capacity]
    C --> D[Update CAPEX]
    D --> E{Converged?}
    E -- Yes --> F[Report LCOS & Trajectories]
    E -- No --> B
```
Each iteration solves a strict linear MILP.

---

## 3. Web Application (Phase 18 — India Steel Transition Lab)

An interactive **interface** over the existing engine — no scientific logic
lives in the web stack; `steel_model` remains the research core.

```mermaid
graph TD
    FE[Next.js UI] -->|REST/JSON| API[FastAPI]
    API --> ENG[steel_model run pipeline]
    ENG --> STORE[Existing results store]
    API --> STORE
```

### 3.1 Backend (`webapp/`)
- **Endpoints** (`app/main.py`): health/status, scenarios, run queue + poll,
  results, diagnostics, benchmark, uncertainty, provenance, files/download,
  parameters, sources, compare.
- **Scenario registry + gates** (`app/scenarios.py`): whitelisted scenarios
  (control/cps/nzs/uncertainty_study/custom); unknown-override rejection; M1
  gate (DEFERRED); EXTERNAL_PENDING route gate; uncertainty-dimension gate.
- **Run manager** (`app/run_manager.py`): lightweight threading job layer
  (QUEUED→RUNNING→OPTIMAL/FEASIBLE/INFEASIBLE/FAILED) calling
  `steel_model.run.run_experiment` on whitelisted generated RunConfigs; jobs
  persisted to `webapp/runtime/jobs.json`.
- **Data store** (`app/data_store.py`): read-only loader for recorded
  artefacts (results/, data/uncertainty, data/benchmark,
  data/explainability, data/external, configs/optimization).
- **Schemas** (`app/schemas.py`): stable Pydantic response contracts.

### 3.2 Frontend (`frontend/`)
- Next.js 15 (App Router) + TypeScript + Tailwind + Recharts; 14 routes
  (Overview, Scenario Builder, Assumptions, Pathway, Pathway Explorer,
  Energy, Economics, Emissions, Uncertainty, Vol.4 Comparison, Data &
  Sources, Runs, Comparison, Downloads).
- Display only: run-state context, `?run=` deep links, shared components
  (Sidebar, Charts, Badges, ui, TechDrawer), honest missing-value rendering.

### 3.3 Scientific guardrails
- No probability language ("fraction of tested scenarios").
- No missing→zero; nulls render as em-dash or PENDING badges.
- No arbitrary config paths, no arbitrary Python execution, download path
  containment; classification derived via the engine's own
  `classify_conclusion` (reuse).
- The web app never writes to scientific data; the official baseline
  (`506,663.08615429624 M USD`) is byte-for-byte invariant.

See WEB_APP_ARCHITECTURE.md, API_SPEC.md, UI_SPEC.md, DEPLOYMENT_GUIDE.md,
PRODUCTIZATION_VALIDATION.md, STEP18_WEBAPP_COMPLETION_REPORT.md.
