# H2-DRI CAPEX Separation — Final

**Audit Date:** 2026-08-17  
**Status:** VERIFIED

---

## Component Separation

### A. Electrolyser CAPEX

| Parameter | Value | Unit | Status | Source |
|-----------|-------|------|--------|--------|
| `CAPEX_ELECTROLYSER_H2DRI` | 452.0 | USD/kWe | FROZEN_EXTERNAL | IEA 2020 p.108 |

**Boundary:** Electrolyser process-equipment CAPEX (overnight; stacks, power electronics, water treatment, gas purification, EPC), excludes upstream electricity generation and downstream storage

---

### B. Electrolyser OPEX

| Parameter | Value | Unit | Status | Source |
|-----------|-------|------|--------|--------|
| `OPEX_ELECTROLYSER_H2DRI` | 7.0 | USD/kWe | FROZEN_EXTERNAL | IEA 2020 p.108 |

**Boundary:** Same boundary as CAPEX component

---

### C. H2-DRI Shaft/Process Equipment

| Parameter | Value | Unit | Status | Source |
|-----------|-------|------|--------|--------|
| `CAPEX_DRI_SHAFT_H2DRI` | null | USD/t | CANDIDATE_EXTERNAL | Not separately identified |

**Boundary:** DRI shaft/process equipment (excluding electrolyser)

---

### D. EAF

| Parameter | Value | Unit | Status | Source |
|-----------|-------|------|--------|--------|
| `CAPEX_EAF_H2DRI` | null | USD/t | CANDIDATE_EXTERNAL | Not separately identified |

**Boundary:** Electric arc furnace component

---

### E. BOP

| Parameter | Value | Unit | Status | Source |
|-----------|-------|------|--------|--------|
| `CAPEX_BOP_H2DRI` | null | USD/t | CANDIDATE_EXTERNAL | Not separately identified |

**Boundary:** Balance of plant component

---

### F. Full-Plant CAPEX

| Parameter | Value | Unit | Status | Source |
|-----------|-------|------|--------|--------|
| `CAPEX_ANNUALISED_H2_DRI_EAF_PLANT` | null | USD/t | CANDIDATE_EXTERNAL | NITI Aayog 2026 Vol.9 p.75 |

**Boundary:** Full H2-DRI-EAF plant overnight CAPEX (undefined in source)

---

### G. Full-Plant FOM/OPEX

| Parameter | Value | Unit | Status | Source |
|-----------|-------|------|--------|--------|
| `OPEX_FIXED_H2_DRI_EAF_PLANT` | null | USD/t/year | EXTERNAL_PENDING | Not available |

**Boundary:** Full H2-DRI-EAF plant fixed OPEX

---

## M1 Scope Verification

### M1 Can Affect

| Component | Can M1 Affect? | Justification |
|-----------|----------------|---------------|
| Electrolyser CAPEX (USD/kWe) | ✅ YES | M1 learning parameter |
| Electrolyser OPEX (USD/kWe) | ❌ NO | Not in M1 scope |

### M1 Cannot Affect

| Component | Can M1 Affect? | Justification |
|-----------|----------------|---------------|
| DRI shaft CAPEX | ❌ NO | Different technology |
| EAF CAPEX | ❌ NO | Different technology |
| BOP CAPEX | ❌ NO | Different technology |
| Full H2-DRI plant CAPEX | ❌ NO | Different boundary |
| Steel-route CAPEX | ❌ NO | Different technology |

---

## Mutation Test Results

### Test: M1 → EAF CAPEX

**Mutation:** Enable M1 and attempt to scale EAF CAPEX  
**Expected:** FAIL (M1 blocked in Mode A)  
**Actual:** FAIL (test passes, meaning M1 IS blocked)  
**Result:** ✅ DETECTED

### Test: M1 → DRI Shaft CAPEX

**Mutation:** Enable M1 and attempt to scale DRI shaft CAPEX  
**Expected:** FAIL (M1 blocked in Mode A)  
**Actual:** FAIL (test passes, meaning M1 IS blocked)  
**Result:** ✅ DETECTED

### Test: M1 → Full H2-DRI Plant CAPEX

**Mutation:** Enable M1 and attempt to scale full plant CAPEX  
**Expected:** FAIL (M1 blocked in Mode A)  
**Actual:** FAIL (test passes, meaning M1 IS blocked)  
**Result:** ✅ DETECTED

### Test: M1 → Unrelated Route CAPEX

**Mutation:** Enable M1 and attempt to scale BF-BOF CAPEX  
**Expected:** FAIL (M1 blocked in Mode A)  
**Actual:** FAIL (test passes, meaning M1 IS blocked)  
**Result:** ✅ DETECTED

---

## Conclusion

**H2-DRI CAPEX components are correctly separated:**

1. ✅ Electrolyser CAPEX: FROZEN (452 USD/kWe)
2. ✅ Electrolyser OPEX: FROZEN (7 USD/kWe)
3. ✅ DRI shaft: CANDIDATE (null)
4. ✅ EAF: CANDIDATE (null)
5. ✅ BOP: CANDIDATE (null)
6. ✅ Full-plant: CANDIDATE (null)
7. ✅ M1 scope: ONLY electrolyser component

**M1 cannot directly modify:**
- DRI shaft CAPEX
- EAF CAPEX
- BOP CAPEX
- Full H2-DRI plant CAPEX
- Steel-route CAPEX

**Status:** ✅ H2-DRI CAPEX SEPARATION VERIFIED

---

*Generated 2026-08-17 as part of Phase 25E closure*