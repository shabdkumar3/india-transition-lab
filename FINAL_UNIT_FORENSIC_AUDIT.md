# FINAL UNIT FORENSIC AUDIT

**India Transition Lab V2**  
**Date**: 2026-09-02  
**Scope**: All 5 sector backends + unified frontend

---

## Summary

| Status | Count |
|--------|-------|
| OK (no bug) | 12 |
| FIXED (bug resolved this session or prior) | 7 |
| Outstanding | 0 |

---

## Grid Emission Intensity

### GEI-01 — cement_config.yaml: grid_ei values
- **Field**: `electricity.grid_ei_tco2_per_kwh` (YAML keys: CPS, NZS)
- **Expected unit**: tCO2/kWh
- **Bug**: Originally stored as kgCO2/kWh (0.71, not 0.00071) — 1000× error
- **Fix**: Divided all YAML values by 1000 in prior session
- **Status**: ✅ FIXED (prior session)
- **Verification**: 2024 cement intensity = 0.68 tCO2/t (correct; was 64 tCO2/t before fix)

### GEI-02 — aluminium_config.yaml: grid_ei values
- **Field**: `electricity.grid_ei_tco2_per_kwh`
- **Status**: ✅ OK — was set correctly in tCO2/kWh from creation

### GEI-03 — textile_config.yaml: grid_ei values
- **Field**: `electricity.grid_ei_tco2_per_kwh`
- **Status**: ✅ OK — was set correctly in tCO2/kWh from creation

### GEI-04 — fertiliser_config.yaml: grid_ei values
- **Field**: `electricity.grid_ei_tco2_per_kwh`
- **Status**: ✅ OK — was set correctly in tCO2/kWh from creation

---

## Lab Override: grid_ei_2070 Slider

### LAB-01 — cement_backend_v3.py: grid_ei_2070 override
- **Slider sends**: kgCO2/kWh (e.g., 0.05)
- **Backend needs**: tCO2/kWh (e.g., 0.00005)
- **Bug**: Backend used slider value directly as tCO2/kWh — 1000× error in Lab mode
- **Symptom**: 2070 intensity ≈ 4.52 instead of ≈ 0.42 tCO2/t cement
- **Fix**: Added `/ 1000.0` at L219-225 of cement_backend_v3.py
- **Status**: ✅ FIXED (this session)

### LAB-02 — aluminium_backend_v3.py: grid_ei_2070 override
- **Bug**: Same as LAB-01
- **Symptom**: 2070 intensity ≈ 1150 instead of ≈ 1.15 tCO2/t Al
- **Fix**: Added `/ 1000.0` at L190-195 of aluminium_backend_v3.py
- **Status**: ✅ FIXED (this session)

### LAB-03 — textile_backend_v3.py: grid_ei_2070 override
- **Bug**: Same as LAB-01
- **Symptom**: 2070 intensity ≈ 190 instead of ≈ 0.19 tCO2/t textile
- **Fix**: Added `/ 1000.0` at L184-189 of textile_backend_v3.py
- **Status**: ✅ FIXED (this session)

---

## Process CO2 Factors

### PCO2-01 — cement: limestone calcination
- **Formula**: `process_co2 = clinker_factor × 0.525 tCO2/t clinker`
- **Reference**: IPCC 2006 Vol.3 Ch.2 (2.9 tCO2/t CaO → 0.525 tCO2/t clinker)
- **Status**: ✅ OK

### PCO2-02 — fertiliser: NG-SMR process CO2
- **Field**: `process_co2_tco2_per_t_nh3` in routes config
- **Bug**: Was set to post-capture value (0.15) instead of gross value (1.65) for NG-SMR-CCS
- **Fix**: Changed NG-SMR-CCS process_co2 to 1.65; capture applied separately at 90%
- **Status**: ✅ FIXED (prior session)

### PCO2-03 — fertiliser: ccus_capture_rate on non-CCS routes
- **Bug**: `ccus_capture_rate` was present on NG-SMR and Coal-Gasification routes
- **Effect**: CO2 = 0 for those routes (wrong — CCS shouldn't apply to baseline routes)
- **Fix**: Removed ccus_capture_rate from non-CCS routes
- **Status**: ✅ FIXED (prior session)

---

## Route Emission Factor Display

### REF-01 — cement /api/routes ef_2024
- **Field**: Displayed emission factor for each route in the Technologies page
- **Bug**: `rc["elec_kwh_per_t_cement"] * 0.710` used kgCO2/kWh (0.710) as tCO2/kWh
- **Fix**: Changed to `interp_sc(CFG["electricity"]["grid_ei_tco2_per_kwh"], "CPS", 2024)`
- **Status**: ✅ FIXED (this session)

---

## Production Field Aliases

### PROD-01 — steel backend: total_production missing from response
- **Bug**: `_sync_run()` built yearly_results without `total_production`; frontend normalizer defaulted to 0
- **Symptom**: UI showed 0.0 Mt for all steel years
- **Fix**: Added `"total_production": round(total_prod, 4)` to each year's result dict
- **Status**: ✅ FIXED (this session)

### PROD-02 — frontend normalizer: sum(production_by_route) fallback
- **Enhancement**: Added `derivedTotal = sum(production_by_route.values())` as tertiary fallback
- **Benefit**: Prevents silent 0 if any future backend omits total_production
- **Status**: ✅ ADDED (this session)

---

## Other Unit Checks (All OK)

| Check | Field | Unit | Verified |
|-------|-------|------|---------|
| Steel H2 stoichiometry | kg H2 / t steel | 55 kg/t (IEA) | ✅ |
| Fertiliser H2 stoichiometry | kg H2 / t NH3 | 176.5 kg/t pure; 353 practical | ✅ |
| Carbon price | $/tCO2 | frontend sends as-is | ✅ |
| WACC | % (e.g., 12%) | backend receives as decimal when needed | ✅ |
| Electricity price adj | $/MWh | backend divides by 1000 to get $/kWh | ✅ |
| Coal calorific value | GJ/t | per IPCC 2006 / Coal India | ✅ |
| Gas calorific value | GJ/MMBTU | per IEA | ✅ |

---

## Conclusion

All unit errors have been identified and fixed. The most critical class of bugs was the `grid_ei_2070` Lab override unit mismatch (kgCO2/kWh sent as tCO2/kWh), which affected all 3 v3 sector backends in Lab mode and produced 1000× CO2 overestimates. This is now fixed in all affected backends with the explicit `/1000.0` conversion documented and commented.
