# FINAL MODEL DEPENDENCY GRAPH

**India Transition Lab V2 — Parameter → Equation → Output Trace**

## Architecture

```
UNIFIED FRONTEND (Next.js, port 3010)
    ↓ Lab controls build JSON payload
API LAYER (lib/api.ts: runLab / runScenario)
    ↓ For steel: POST /api/lab/run to port 8000
    ↓ For others: POST /api/lab to ports 8001-8004
SECTOR ADAPTER (backend's _sync_run or /api/lab endpoint)
    ↓ Maps LAB scenario → CPS/NZS + applies overrides
CANONICAL MODEL (_solve function per sector)
    ↓ Builds LP/MILP matrices from config + overrides
HiGHS OPTIMIZER (via scipy.milp or PuLP/HiGHS)
    ↓ Returns optimal ACT/CAP/NCAP/CO2 values
RESULT FORMATTER (yearly_results dict)
    ↓ Normalizer (lib/api.ts normalizeYearlyResult)
FRONTEND DISPLAY (KPI cards, charts, diagnostics)
```

---

## Cement (port 8001)

### carbon_price
```
UI slider ($/tCO2, per year)
  → payload: overrides.carbon_price = {2030: v1, 2050: v2, 2070: v3}
  → backend: carbon_price_traj = overrides.get("carbon_price")
  → cp = interp(carbon_price_traj, y)  [for year y]
  → objective += dfy × cp × CO2_var[t]  [carbon cost term]
  → HiGHS minimizes total cost including carbon penalty
  → result: co2_intensity, co2_total for each year
```

### grid_ei_2070
```
UI slider (kgCO2/kWh, 2070 target)
  → payload: overrides.grid_ei_2070 = 0.05
  → backend: grid_ei_2070_ov = overrides.get("grid_ei_2070")
  → ei_2024_kg = 0.710; grid_ei_y = (ei_2024_kg + (target - ei_2024_kg) × ei_frac) / 1000.0
  → grid_ei_use = grid_ei_y  [tCO2/kWh in year y]
  → elec_co2[route] = elec_kwh_per_t_cement × grid_ei_use
  → CO2_accounting constraint: CO2_var = Σ routes (process + combustion + elec) × ACT
  → result: co2_intensity = CO2_var / total_production
```

### lc3_active / ccus_active / alt_fuel_active
```
UI toggle (boolean)
  → payload: overrides.lc3_active = false
  → backend: lc3_active = bool(overrides.get("lc3_active", True))
  → if not lc3_active: ub[NCAP(Coal-LC3, all_t)] = 0; ub[ACT(Coal-LC3, all_t)] = 0
  → Route effectively disabled in LP
  → result: Coal-LC3 share = 0 in technology mix
```

### demand_anchors
```
UI anchors (Mt, per year)
  → payload: overrides.demand_anchors = {2024: 395, 2050: 700, 2070: 850}
  → backend: demand = interp(demand_anchors_ov, y)
  → demand constraint: Σ ACT[routes, t] + SLACK[t] >= demand[t]
  → SLACK penalized at $10,000/t in objective
  → result: total_production ≈ demand (unless infeasible)
```

---

## Aluminium (port 8002)

### grid_ei_2070
```
UI slider (kgCO2/kWh)
  → backend: grid_ei_y = (0.710 + (target - 0.710) × ei_frac) / 1000.0  [tCO2/kWh]
  → For RE routes: grid_ei_use = grid_ei_y (RE grid)
  → For coal CPP: override to captive coal EI
  → elec_co2 = elec_kwh_per_t_al × grid_ei_use
  → CO2 constraint: CO2_var = Σ (anode_co2 + pfc_co2 + elec_co2) × ACT
```

### coal_price_adj / re_price_adj / grid_price_adj
```
UI sliders ($/MWh adjustments)
  → backend: p_elec = base_price + adj/1000.0  [$/kWh]
  → Electricity cost term: c[ACT(ri,ti)] += dfy × p_elec × elec_kwh_per_t_al
  → HiGHS selects cheapest route mix
```

---

## Textile (port 8003)

### grid_ei_2070
```
UI slider → grid_ei_y (tCO2/kWh) via same kgCO2→tCO2 conversion
  → elec_co2 for electricity-using routes
  → Also adjusts RE route via grid_ei comparison
```

### biomass_price_adj
```
UI slider ($/t biomass adj)
  → backend: p_bio = interp_sc(CFG.fuels.biomass.price, sc, y) + biomass_price_adj
  → Biomass route VOM: vom = ... + coal_t_per_t × p_coal + bio_gj_per_t × p_bio/bio_gcv + ...
  → Affects Biomass-Processing route competitiveness
```

---

## Fertiliser (port 8004)

### carbon_price
```
UI slider → cp = interp(carbon_price_traj, y)
  → objective += dfy × cp × CO2_var[t]
  → Strongly favors Green-H2 and Bio-Ammonia (near-zero emissions) at high CP
```

### h2_cost
```
UI trajectory ($/kg H2)
  → backend: p_h2_kg = interp(h2_cost_traj, y)
  → p_re = (p_h2_kg × H2_PER_T_NH3_KG) / elec_kwh_per_t_nh3  [effective $/kWh]
  → Used as electricity price for Green-H2 route
  → High H2 cost → Green-H2 less competitive
```

### ccus_active
```
UI toggle → backend: ccus_active = bool(overrides.get("ccus_active", False))
  → if not ccus_active: ub[NCAP(NG-SMR-CCS, all_t)] = 0
  → CCS route disabled
```

---

## Steel (port 8000)

### carbon_price
```
UI slider → payload: carbon_price = {year: $/tCO2}
  → steel webapp adapter: overrides["carbon_price"] = {"enabled": True, "trajectory": traj}
  → steel model adds cp × CO2 to objective for each technology and year
  → Disadvantages BF-BOF, Coal-DRI; advantages H2-DRI, Scrap-EAF
```

### h2_cost
```
UI slider ($/kg) → payload: h2_cost = {2030: v1, 2050: v2}
  → adapter: overrides["resource_prices"] = {"h2": traj}
  → Steel model resource price for hydrogen (H2-DRI-EAF cost term)
```

### use_dynamic_scrap
```
UI toggle → payload: use_dynamic_scrap = true/false
  → Steel model: enables vintage-tracking cohort model for scrap collection
  → false → uses static scrap supply curve
```

### use_endogenous_learning
```
UI toggle → payload: use_endogenous_learning = true/false
  → Steel model: enables M1 estimator for electrolyser cost learning
  → Scope: electrolyser component only (documented in M1 spec)
```

---

## Known Model Limitations

| Limitation | Sectors | Notes |
|------------|---------|-------|
| No asset retirement model | Cement/Aluminium/Textile/Fertiliser | Only monotone CAP constraint; no explicit retrofit/retirement |
| No endogenous learning | Cement/Aluminium/Textile/Fertiliser | Steel has M1 for electrolyser; others use exogenous scenario costs |
| No PFC emissions in UI | Aluminium | PFC computed in backend but not surfaced in Lab diagnostics |
| No urea CO2 feedstock detail | Fertiliser | Urea credit modelled but CO2 source not tracked |
| No sub-sector split | Textile | Spinning/weaving/wet-processing not separated |
| Retirement not modelled | All non-steel | Capacity only grows monotonically |
| No fuel switching within routes | All | Routes are fixed fuel mix; no within-route fuel substitution |
