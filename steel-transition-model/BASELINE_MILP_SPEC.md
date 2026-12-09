# BASELINE MILP SPECIFICATION (Step 8)

**Document:** BASELINE_MILP_SPEC.md
**Status:** IMPLEMENTED & VALIDATED
**Model label:** `Baseline MILP — economics-available route subset`

This document specifies the control/reference MILP implemented in
`src/steel_model/optimization/`. It is a MODE A control model: it uses
only FROZEN / explicitly-permitted parameters and DISABLES all enrichment
modules (M1, endogenous learning, dynamic scrap, deployment dynamics,
uncertainty, spatial modelling).

---

## 1. Baseline identity and scope

The baseline optimises the Indian crude-steel pathway from 2024 to 2070
over the **economics-available route subset**:

| Route | Status | Reason |
|---|---|---|
| BF-BOF | ENABLED | Frozen full-plant economics (IEA 2020) |
| NG-DRI-EAF | ENABLED | Frozen full-plant economics (IEA 2020) |
| Scrap-EAF | ENABLED | Frozen full-plant economics (IEA 2020) |
| Coal-DRI-EAF | DISABLED | `EXTERNAL_PENDING_FULL_PLANT_ECONOMICS` |
| Coal-DRI-IF | DISABLED | `EXTERNAL_PENDING_FULL_PLANT_ECONOMICS` |
| H2-DRI-EAF | DISABLED | `EXTERNAL_PENDING_FULL_PLANT_ECONOMICS` |

**This is NOT a complete six-route steel pathway.** The absence of the
three disabled routes is a **data availability limitation**, not an
optimization conclusion. Their zero production is reported with
`technology_enabled = false` and `reason_disabled = EXTERNAL_PENDING_FULL_PLANT_ECONOMICS`
(see `BASELINE_DATA_LIMITATIONS.md` and the result object's
`technology_status` / `interpretation` fields).

## 2. Solver

- **Solver:** HiGHS via `scipy.optimize.milp` (`solver.py`).
- All decision variables are continuous in this baseline (capacity and
  production are real-valued Mt quantities). `integrality` is all-zero,
  so HiGHS solves the underlying LP. The `milp()` interface is retained
  as the canonical scipy entry point and keeps the path open for integer
  extensions.

## 3. Decision variables

Flat contiguous vector (see `variables.py`):

| Block | Meaning | Unit |
|---|---|---|
| `NCAP[i,t]` | new capacity commissioned in year t | Mt capacity/yr |
| `CAP[i,t]`  | installed operating capacity in year t | Mt capacity/yr |
| `ACT[i,t]`  | annual production in year t | Mt steel/yr |
| `RET[i,t]`  | retirement of capacity commissioned ≥ lifetime years ago | Mt capacity/yr |
| `RES[r,t]`  | resource consumption (per registry resource) | physical unit per registry |
| `CO2[t]`    | total CO2 emissions | Mt CO2/yr |

Existing and new capacity are kept **separate**: `CAP[i,t]` is the sum
of surviving existing capacity plus cumulative new capacity minus
cumulative retirement (constraint 3 below).

## 4. Core constraints (`constraints.py`)

1. **Demand balance (equality)**
   `sum_i ACT[i,t] = Demand_t` for every year t.
   Demand is piecewise-linear interpolation of the published Vol. 4
   anchors (2024 = 144.29, 2050 = 624.00, 2070 = 821.00 Mt; CPS and NZS
   identical in this baseline).

2. **Capacity-activity bound (inequality)**
   `ACT[i,t] <= Availability[i] * CAP[i,t]`.
   Availability is configurable and labelled `PROJECT_PROPOSAL`; it is a
   physical operating bound and is **not** the 80% PLF investment-sizing
   parameter.

3. **Capacity evolution (equality)**
   `CAP[i,t] = SurvivingExisting[i,t] + CumNCAP[i,t] - CumRET[i,t]`
   where `CumNCAP[i,t] = sum_{s<=t} NCAP[i,s]` and
   `CumRET[i,t] = sum_{s<=t} RET[i,s]`.
   `SurvivingExisting[i,t]` is the per-route existing capacity value —
   **zero** in this baseline as a documented data limitation (technology
  -wise existing capacity is unavailable; the 200.333 Mt aggregate is
   context only, never derived from production/PLF).

4. **Retirement vintage bound (inequality)**
   `CumRET[i,t] <= CumNCAP[i, t - lifetime]` — capacity can only be
   retired `lifetime` years (25, IEA investment-cycle lifetime) after
   commissioning. Bounds additionally zero `RET` before
   `start_year + lifetime`.

5. **Resource accounting (equality)**
   `RES[r,t] = sum_i ACT[i,t] * Intensity[i,r,t]` using the Step-5
   `ResourceRegistry`. Resources tracked separately: iron ore, scrap,
   coking coal, non-coking coal, natural gas, hydrogen, electricity.
   Intensities that are `EXTERNAL_PENDING` (None) enter as 0.0 — a data
   limitation, not a conclusion. No unsupported national resource
   ceilings are imposed.

6. **Emissions (equality)**
   `CO2[t] = sum_i ACT[i,t] * (Process[i] + Combustion[i])`.
   Process and combustion intensities are kept separate in the registry
   and reconstructed separately in the results (see §7); they are never
   double counted. Electricity-related emissions are not included
   (no grid emission factor in the frozen registry).

7. **Start years (bounds)**
   No technology can commission capacity or produce before its allowed
   start year (`NCAP[i,t] = 0` for `t < start_year[i]`; activity is
   blocked through the capacity/activity chain).

## 5. Objective (`objective.py`)

Minimise the **discounted system cost**:

```
min sum_t df(t) * [ sum_i ( annCapex_i * CAP[i,t] + (FOM_i + VOM_i) * ACT[i,t] )
                    + sum_r price_r * RES[r,t] ]
df(t) = (1 + discount_rate)^-(t - start_year)
```

- **CAPEX:** IEA **annualised** CAPEX (73 / 95 / 46 USD/t-capacity-yr).
  Used **as-is**; it is **NOT re-annualised** (no CRF, no division by
  lifetime) and no PLF cost scaling is applied.
- **OPEX:** frozen Step-6 definitions — combined FOM+VOM (68 / 87 / 43
  USD/t). VOM is 0 in the baseline (EXTERNAL_PENDING). Energy cost is
  charged **only** through the RES block — no FOM/VOM/energy double
  counting.
- **Discount rate:** 0.08, **configurable**, labelled
  `discount_rate_provenance = PROJECT_PROPOSAL`. It is not claimed to be
  the NITI/TIMES disclosed rate.
- **Excluded from the objective:** M1, endogenous learning, dynamic
  scrap, deployment/ramp penalties, benchmark-matching penalties, carbon
  price, unsupported technology costs.

## 6. Resource prices and unit conversion

Prices are stored in their **source units** (`baseline.yaml`), never
silently reinterpreted. Conversion is **fully configuration-driven**: each
price entry explicitly carries `source_unit`, `target_unit`,
`conversion_factor` (numeric), `conversion_operation` (`multiply` or
`divide`), `conversion_formula` (descriptive metadata) and `provenance`.
The loader applies the configured factor/operation verbatim; conversion is
NEVER inferred from unit strings, and a price entry missing the explicit
conversion metadata raises `ValueError` (fails loudly) rather than
silently using a wrong price. Provenance is likewise REQUIRED in the
config records (`discount_rate.provenance`, `availability[route].provenance`,
per-price `provenance`): a missing record fails loudly and is never
replaced by a hard-coded label.

- `natural_gas`: 6.0 **USD/MBtu**, `target_unit` USD/GJ,
  `conversion_factor` 1.055, `conversion_operation` `divide`
  → 6.0 / 1.055 = 5.687 USD/GJ (1 MBtu = 1.055 GJ; intensity in GJ/t
  steel).
- All other prices carry `conversion_factor` 1.0 with `conversion_operation`
  `multiply` (iron ore USD/t, scrap USD/t, electricity USD/MWh,
  hydrogen USD/kg, coal USD/tce ≡ USD/t).

## 7. Results (`results.py`)

`BaselineMILPResult` exposes:

- solver status/label/message and objective value;
- `ncap_mt`, `cap_mt`, `act_mt`, `ret_mt` per route/year;
- `res_use` per resource/year; `co2_total_mt` per year;
- `emissions()` split into **process**, **combustion**, **total**;
- `production_mt(route)` and `production_share(route)` (share of annual
  demand; disabled routes return 0);
- `technology_status[route] = {technology_enabled, reason_disabled}`
  for **all six** routes;
- `existing_capacity_data_available = false`,
  `aggregate_capacity_context_mt = 200.333`,
  `technology_capacity_data = "unavailable"`;
- `data_limitations` (explicit list) and `interpretation` (mandatory
  framing rules, Step 8 §19).

## 8. Configurable parameters

| Parameter | Default | Provenance |
|---|---|---|
| `discount_rate.value` | 0.08 | `discount_rate.provenance` (config record) |
| `availability[route].value` | 0.90 per route | `availability[route].provenance` (config record, per route) |
| `lifetime_years` | 25 | EXTERNAL (IEA investment-cycle) |
| `start_years` | 2024 per enabled route | tech cards |
| gas conversion | 1.055 MBtu/GJ, `divide` | EXTERNAL (registry §9) |

All values AND their provenance records live in
`configs/optimization/baseline.yaml`; no scientific constants or
provenance labels are hard-coded inside optimization functions. The
result object retains `discount_rate_provenance`,
`availability_provenance_by_route` and `resource_price_provenance` so
provenance is never lost downstream.
