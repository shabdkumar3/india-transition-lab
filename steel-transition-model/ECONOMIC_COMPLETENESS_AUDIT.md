# ECONOMIC COMPLETENESS AUDIT

**Phase 19 — Internal Scientific Completeness / Data Closure**
**Step:** Phase A — Objective / Economics completeness, route-by-route
**Date:** 2026-08-15
**Audit module:** `src/steel_model/audit/completeness.py` (read-only; derives everything below from the existing source-of-truth registries)

---

## 1. Purpose

Trace the objective route-by-route and establish, for every technology, which cost
components are **resolved** (FROZEN) and which are **missing / EXTERNAL_PENDING**, so
that no incomplete route is compared as if it were complete.

Every number below is read from the registries at runtime — nothing is hard-coded in
the audit module:

- Route economics: `configs/optimization/baseline.yaml` (enabled routes) and
  `data/external/external_parameter_freeze.yaml` (non-enabled routes)
- Prices: `configs/optimization/baseline.yaml → resource_prices` (with documented
  conversion metadata)
- Intensities / SEC / emissions: `configs/technologies/*.yaml` tech cards
- Fleet: `data/external/assets/india_steel_fleet_register.yaml`
- Policy windows: `configs/optimization/mode_b_policy.yaml`

**Prices used (USD/t unless noted):** iron ore 80 · scrap 250 · natural gas
5.687 USD/GJ (6.0 USD/MMBtu ÷ 1.055) · electricity 45 USD/MWh · hydrogen
1,900 USD/t (1.9 USD/kg × 1000) · coking coal 140 · non-coking coal 70.

---

## 2. Route-by-route component table (USD/t crude steel)

| Component | BF-BOF | Coal-DRI-EAF | Coal-DRI-IF | NG-DRI-EAF | H2-DRI-EAF | Scrap-EAF |
|---|---|---|---|---|---|---|
| CAPEX (annualised) | 73.0 FROZEN | 82.0 *recorded* | 61.5 *recorded* | 95.0 FROZEN | 64.2 **PENDING** | 46.0 FROZEN |
| FOM (fixed O&M) | 68.0 FROZEN | 35.0 *recorded* | 26.0 *recorded* | 87.0 FROZEN | 27.4 **PENDING** | 43.0 FROZEN |
| VOM | 0.0 **PENDING** | 0.0 **PENDING** | 0.0 **PENDING** | 0.0 **PENDING** | 0.0 **PENDING** | 0.0 **PENDING** |
| Fuel (coal/gas) | **MISSING** | **MISSING** | **MISSING** | 60.85 FROZEN | — | — |
| Resource (ore+scrap) | 153.5 | 162.0 | 149.5 | 162.0 | 162.0 | **MISSING** |
| Hydrogen | — | — | — | — | 104.5 (0.055×1900) | — |
| Electricity | 2.25 | 29.25 | 31.50 | 24.75 | 27.00 | 18.00 |
| Carbon component (tCO2/t, no price) | 2.54 | 2.25 | 2.30 | 1.00 | 0.05 | 0.05 |
| **Total comparable cost** | **NOT REPORTED** | **NOT REPORTED** | **NOT REPORTED** | **NOT REPORTED** | **NOT REPORTED** | **NOT REPORTED** |

*recorded* = freeze-file value for a route NOT_REPRESENTED in official runs
(scenario-exercised only). **PENDING** = EXTERNAL_PENDING. No route carries a carbon
price (Vol.4 provides none); the carbon component is reported as a physical
coefficient only.

---

## 3. Missing terms — why, what source is needed, interpretation effect

### 3.1 BF-BOF — coking coal
- **Why missing:** official registry keeps `BF-BOF/coking_coal` null (EXTERNAL_PENDING)
  to preserve official baseline invariance. The promoted IMC-2021 value
  (161 Mt coking coal / 181 Mt BF-route steel, Table 1 pp.10–11 → 0.89 t/t) exists only
  as an opt-in `intensity_overrides` entry in the candidate config
  `configs/optimization/baseline_data_closed.yaml`, never as a frozen shared value.
- **Source needed:** primary route-specific coking-coal intensity with exact boundary
  (BF-route steel vs hot metal), unit, year, page/table, and no contradiction.
- **Effect on interpretation:** BF-BOF fuel cost is understated by the missing coking
  coal term in the official baseline; the candidate override corrects it but is
  scenario-gated. Robustness of BF-BOF economics therefore depends on that gate.

### 3.2 Coal-DRI-EAF / Coal-DRI-IF — non-coking coal (DRI coal)
- **Why missing:** the DRI charge ratio is unresolved (IBM IMYB 2022 ≈40% DRI in IF
  charge vs CEEW 2024 cluster survey higher DRI share / ~12.5% scrap). The per-t-DRI
  coal basis cannot be converted to a per-t-steel basis without a defensible charge
  ratio. Coal-DRI routes remain outside the costed optimisation space.
- **Source needed:** Indian rotary-kiln DRI: coal intensity per t DRI (IBM/CEEW
  ranges 1.4–1.6 t/t DRI exist) **plus** a source-backed DRI share of the metallic
  charge for the specific route (EAF vs IF). IBM vs CEEW conflict unresolved.
- **Effect on interpretation:** these routes appear *cheaper* than they are because
  the coal term is absent; they must NOT be compared as complete. They are
  NOT_REPRESENTED in official runs.

### 3.3 Scrap-EAF — scrap intensity
- **Why missing:** the pure-scrap-EAF gross charge (industry-confirmed range
  1.05–1.15 t/t) has **no promotable point value** — worldsteel 0.88/0.71 t/t are
  blended recycled-EAF route values, not pure-scrap; the 92.5% yield derivation is
  not source-backed; the diagnostic 1.08 remains diagnostic-only.
- **Source needed:** primary pure-scrap-EAF metallic yield / gross scrap charge for
  India or a directly comparable route boundary.
- **Effect on interpretation:** Scrap-EAF scrap cost is absent in the official
  baseline, which is what caused the earlier 100% Scrap-EAF dominance. The Step-18
  uncertainty study exercises scenario bounds 1.00–1.15 t/t; under those bounds the
  dominance does not survive.

### 3.4 VOM (all routes)
- **Why missing:** registry notes VOM is not separated from the combined OPEX
  (`VOM_ALL_ROUTES`). Reported as 0.0 with explicit EXTERNAL_PENDING documentation —
  a documented absence, never a frozen fact.
- **Source needed:** route-level variable O&M (energy-excluded) in USD/t.
- **Effect on interpretation:** FOM+VOM combined is captured by the FOM term; VOM 0.0
  slightly understates variable costs but is bounded and consistent across routes.

### 3.5 H2-DRI-EAF — full-plant CAPEX/FOM
- **Why missing:** registry `CAPEX_ANNUALISED_H2_DRI_EAF_PLANT` has source null,
  confidence PENDING; only the **electrolyser component** is FROZEN
  (`CAPEX_H2DRI_ELECTROLYSER_LOW/HIGH`, `CAPEX_ELECTROLYSER_CENTRAL`,
  `OPEX_ELECTROLYSER`). Freeze-file 64.2/27.4 are EXTERNAL scenario values only.
- **Source needed:** full DRI-shaft + EAF + BOP/EPC annualised CAPEX and fixed O&M
  with a clean boundary separation from the electrolyser component.
- **Effect on interpretation:** H2-DRI-EAF must not be presented as a costed route;
  the hydrogen component (104.5 USD/t) is real and reported, but the total is
  suppressed until full-plant economics resolve. M1 remains OFF.

### 3.6 NG-DRI-EAF — iron ore under allowance
- No term is *absent*, but `iron_ore 1.40 t/t` enters under an explicit
  EXTERNAL_PENDING allowance (registry has no promoted ore value for the route).
- **Effect on interpretation:** NG-DRI-EAF is demoted to PARTIALLY_COMPLETE; its total
  is NOT reported even though all numeric terms happen to be present, because an
  entered coefficient is not provenance-frozen.

---

## 4. Eligibility summary (Phase K states)

| Route | State | Reason |
|---|---|---|
| BF-BOF | PARTIALLY_COMPLETE | coking coal missing (EXTERNAL_PENDING) + iron ore 1.45 EXTERNAL_PENDING-under-allowance |
| Coal-DRI-EAF | NOT_REPRESENTED | full-plant economics *recorded*, coal term unresolved |
| Coal-DRI-IF | NOT_REPRESENTED | full-plant economics *recorded*, coal term unresolved |
| NG-DRI-EAF | PARTIALLY_COMPLETE | iron ore EXTERNAL_PENDING-under-allowance |
| H2-DRI-EAF | NOT_REPRESENTED | full-plant CAPEX EXTERNAL_PENDING; electrolyser split only |
| Scrap-EAF | PARTIALLY_COMPLETE | scrap intensity EXTERNAL_PENDING |

No route currently claims ECONOMICALLY_COMPLETE. The audit module (`route_eligibility`
and `economic_completeness`) derives these states from the same provenance rules, so
they are guaranteed consistent — a route is only "economically complete" when every
cost-driving coefficient is present **and** provenance-frozen.

---

## 5. Guardrails enforced

1. **No missing → zero.** Missing terms are reported as `None` in the matrix and
   `null` in the JSON deliverable; VOM 0.0 is the single documented, flagged absence.
2. **No incomplete total.** `total_comparable` is `None` unless every required term is
   present and frozen (no route qualifies today).
3. **No promotion.** EXTERNAL_PENDING/UNKNOWN/missing are never converted to frozen
   values; the 0.89 coking-coal promotion remains an explicit opt-in override.
4. **No carbon price.** Only physical emission coefficients are reported.

> **Classification note:** in `PARAMETER_COMPLETENESS_MATRIX` the non-enabled routes'
> recorded CAPEX/FOM (Coal-DRI-EAF 82/35, Coal-DRI-IF 61.5/26) carry the freeze-file
> classification FROZEN_EXTERNAL, but the registry marks their confidence PENDING and
> the routes are NOT_REPRESENTED in official runs. The matrix row `note` carries the
> PENDING-confidence caveat; read the classification column only together with that
> note — "recorded, scenario-exercised, not optimisation-eligible" is the honest
> framing used throughout this report.

## 6. Deliverables

- `data/completeness/PARAMETER_COMPLETENESS_MATRIX.csv`
- `data/completeness/PARAMETER_COMPLETENESS_MATRIX.json`
- Audit module: `src/steel_model/audit/completeness.py`
- Tests: `tests/test_internal_completeness.py` (16 tests, all pass)
