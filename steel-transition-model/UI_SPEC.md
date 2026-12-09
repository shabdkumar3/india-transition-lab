# India Steel Transition Lab — UI Specification

Design language: **premium research / policy intelligence platform** — serious,
technical, modern. Strong typography, generous but controlled spacing, compact
data visualization, restrained palette, clear section hierarchy, responsive.

Not: generic admin dashboard, crypto dashboard, over-animated startup page,
giant cards everywhere.

---

## 1. Navigation

Desktop sidebar (collapsible to top bar on small screens):

```
Overview
Scenarios
Pathway
Pathway Explorer
Energy & Resources
Economics
Emissions
Uncertainty
Vol.4 Comparison
Data & Sources
Runs
Run Comparison
Downloads
```

Sidebar shows the current run id + status so the user always knows which run
the data refers to.

## 2. Palette & type

- Ink (slate) neutrals for structure: `ink-50 … ink-900`.
- Steel blue (`steel-600`) as the primary accent.
- Route colors (fixed, used everywhere — charts, tables, drawer):
  - BF-BOF `#256793`
  - Coal-DRI-EAF `#a85e24`
  - Coal-DRI-IF `#c8752f`
  - NG-DRI-EAF `#5d6d88`
  - H2-DRI-EAF `#347fae`
  - Scrap-EAF `#8abfdd`
- Tabular numerals for all numeric values (`tabular-nums`).
- Badges are the honesty layer (see §6).

## 3. Pages

### 3.1 Landing / Overview (`/`)
- Title "India Steel Transition Lab", subtitle "An evidence-driven
  techno-economic framework for exploring India's steel transition."
- Model status: current status, latest run, baseline objective
  (506,663.0862 M USD), data completeness, model version.
- CTAs: **Explore Scenarios** → `/scenarios`, **View Latest Results** →
  `/pathway?run=<latest>`.
- Compact methodology strip: Demand → Technology → Resources → Optimization →
  Uncertainty → Benchmark → Explainability.

### 3.2 Scenario Builder (`/scenarios`) — control room
- Scenario cards: Control / Mode A, CPS / Mode B, NZS / Mode B, Uncertainty
  Study, Custom.
- Horizon note: 2024 → 2070.
- Module states per scenario with explicit gates:
  - M1: **DEFERRED** badge, activation blocked (reason shown).
  - Routes with EXTERNAL_PENDING economics: "Not available for scientifically
    interpretable runs." — never hidden.
- Uncertainty Study: dimension selectors for `policy`, `scrap_level`
  (SCRAP_LOW 1.00 / SCRAP_HIGH 1.15 — no hidden base), `dri_alternative`
  (DRI_IBM vs DRI_CEEW, labelled "alternative source interpretations", plus
  None), `fleet_id` (Conservative/Central/Alternative with coverage disclosed).
- Launch button → POST /api/runs → poll status → success/failure states.

### 3.3 Assumptions Explorer (`/assumptions`)
- Searchable/filterable table: Parameter · Value · Unit · Provenance · Source
  · Year · Status · Impact.
- Click a row → detail panel: source title, organization, page/table,
  definition, system boundary, normalization, confidence, model effect,
  active-in-current-scenario.
- Missing values render "—" (e.g. Scrap-EAF scrap intensity EXTERNAL_PENDING).

### 3.4 Main Results Dashboard (`/pathway`)
- Header: scenario, year range, solver status badge, interpretability badge.
- KPIs: steel demand, H2, electricity, CO2, investment, system cost (2050).
- Primary chart: **technology share 2024–2070** stacked area (all six routes).
- Supporting: resources & emissions lines (H2, electricity, CO2, investment),
  technology detail list (2050/2070 share per route; click → drawer),
  interpretation notes from the run manifest.
- Statuses shown: M1 state, existing fleet state, data completeness, source
  completeness.

### 3.5 Pathway Explorer (`/pathway/explore`)
- Technology share area + capacity additions/retirements bars.
- "Why this pathway?" — deterministic structured events from recorded
  explainability diagnostics: year, event type, Δ share (pp), interpretation
  status badge (DATA_LIMITED highlighted amber), drivers, active constraints,
  limiting data. No LLM-generated prose.
- Constraint pressure: sampled binding constraints with pressure values.

### 3.6 Energy & Resources (`/energy`)
- Tabs: Electricity · Hydrogen · Coal · Gas · Ore · Scrap.
- KPIs at 2030/2050/2070 + peak; per-year line chart; all-flows comparison.
- Scrap: **only recorded demand** (model output). Explicit note that EOL /
  collected / usable supply and surplus-shortage are not recorded model
  outputs and are shown as unresolved — never zero, never a fabricated supply
  series.

### 3.7 Economics (`/economics`)
- KPIs: system cost, investment 2050/2070, economically-complete routes (x/6).
- Investment + total-cost by year.
- Technology unit economics table (2050/2070 USD/t): incomplete routes show
  **"Cost incomplete"** and a COST INCOMPLETE badge — never fake zero.
  Notes: Scrap-EAF scrap component unresolved; H2-DRI-EAF full-plant
  economics incomplete; no carbon price anywhere.

### 3.8 Emissions (`/emissions`)
- Scenario interpretation banner: Mode A = control, not a
  decarbonization-constrained pathway; Mode B = the source-supported policy
  restrictions active are listed; no carbon price; no emissions cap.
- KPIs: annual CO2 2030/2050, CO2/t steel 2050, cumulative 2024–2070.
- Annual CO2 chart; breakdown note (source-level splits only where recorded).

### 3.9 Uncertainty (`/uncertainty`)
- Headline "How sensitive is the pathway?"
- Technology robustness table: presence (fraction of tested scenarios), mean
  share, min, max, classification badge (ROBUST / CONDITIONALLY_ROBUST /
  SENSITIVE / UNRESOLVED).
- Uses "fraction of tested scenarios" — never "probability".
- Dimension explorer: scrap intensity, DRI charge interpretation, fleet
  scenarios — only scientifically approved values, with notes.
- Recorded study answers A–F rendered structurally.

### 3.10 Vol.4 Comparison (`/benchmark`)
- Table: Metric · Model · Vol.4 · Status (MATCH / CLOSE /
  MATERIAL_DIFFERENCE / UNRESOLVED / NOT_COMPARABLE).
- Clicking a row expands definition, source, model limitation, associated
  driver.

### 3.11 Data & Sources (`/data`)
- Sections: Sources · Parameters · Pending Data · Contradictions ·
  Assumptions · Methodology.
- Data-quality dashboard: FROZEN_EXTERNAL / FROZEN_DERIVED /
  PROJECT_PROPOSAL / EXTERNAL_PENDING / UNKNOWN counts + parameter tables.
- Coverage percentages (where shown) always state their documented
  denominator — no arbitrary percentages.

### 3.12 Runs (`/runs`)
- Table of every run: run_id, scenario, timestamp, status, objective,
  recorded/live. Actions: View (→ /pathway?run=), Compare (→ /runs/compare),
  Downloads (→ /downloads?run=). Re-run is available for standard scenarios.

### 3.13 Run Comparison (`/runs/compare`)
- Pick 2 runs → objective, H2, electricity, CO2, scrap, investment metrics +
  technology share changes at 2050/2070 (grows/shrinks/unchanged).
- Notes: descriptive only; no causal attribution.

### 3.14 Downloads (`/downloads`)
- Grouped artefact lists (Results, Diagnostics & explainability, Plots,
  Config & manifest) with per-file download links (JSON/CSV/PNG/YAML — no
  proprietary formats).

## 4. Technology detail drawer

Click any technology anywhere → right-side drawer:
Technology · 2050 share · 2070 share · unit economics · status badge
(ROBUST / CONDITIONALLY_ROBUST / SENSITIVE / UNRESOLVED / DATA_LIMITED) ·
sources · data gaps · drivers. Closed via overlay or ✕.

## 5. States

Every data view handles: loading (skeleton/loading label), error (message +
retry), empty ("No run selected" with guidance), pending (QUEUED/RUNNING),
invalid run (404 → error state). No page silently renders a blank chart.

## 6. Scientific warnings / badges (the honesty layer)

Visible but unobtrusive badges, used consistently:

| Badge | Meaning |
| --- | --- |
| `V4` | Vol.4-sourced value |
| `EXTERNAL` | Externally sourced, frozen |
| `DERIVED` | Derived from documented sources |
| `PENDING` | EXTERNAL_PENDING — unresolved |
| `DIAGNOSTIC` | Diagnostic-only value (never a point estimate) |
| `DEFERRED` | Module deferred (e.g. M1) |
| `COST INCOMPLETE` | Route economics incomplete |
| `DATA_LIMITED` | Interpretation limited by data |

Example treatment: `H2-DRI-EAF [PENDING ECONOMICS]` — never an empty chart.

## 7. Charts

- 1 major chart + 2–4 supporting per page. No full-page plots.
- Every chart: title, unit, legend, source/status note where needed,
  interactive tooltip.
- Stacked area for shares; lines for flows; bars for capacity/scrap demand.

## 8. Responsive

Desktop first; usable on laptop, tablet, small screens. Grids collapse
(xl → 1 col), sidebar collapses, tables scroll horizontally.

## 9. Model logic in frontend — prohibited

React does not compute shares, classification, feasibility, or any scientific
quantity. Classification badges for the recorded study come from the API
(which reuses the engine's `classify_conclusion`). The only derived
presentation values are display helpers (formatting, year lookups, peak
computation on already-recorded series).
