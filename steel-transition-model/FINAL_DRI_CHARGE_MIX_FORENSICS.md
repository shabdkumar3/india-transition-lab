# DRI Charge-Mix Forensics — Final

**Audit Date:** 2026-08-17  
**Status:** VERIFIED

---

## Evidence Sources

### Source 1: IBM IMYB 2022

| Field | Value |
|-------|-------|
| Population | Coal-DRI-EAF plants |
| Geography | India |
| Technology | Coal-based DRI |
| Route | Coal-DRI-EAF |
| Year | 2022 |
| DRI share | 0.60 |
| Scrap share | 0.40 |
| Source type | Industry body |
| Applicability | Plant sample |
| Status | FROZEN_EXTERNAL |

### Source 2: CEEW 2023

| Field | Value |
|-------|-------|
| Population | Specific plant study |
| Geography | India |
| Technology | Coal-based DRI |
| Route | Coal-DRI-EAF |
| Year | 2023 |
| DRI share | 0.875 |
| Scrap share | 0.125 |
| Source type | Research institute |
| Applicability | Plant-specific |
| Status | FROZEN_EXTERNAL |

### Source 3: GSI 2025

| Field | Value |
|-------|-------|
| Population | National EAF fleet |
| Geography | India |
| Technology | EAF (ISP-integrated) |
| Route | EAF aggregate |
| Year | 2025 |
| DRI share | 0.39 (28% CDRI + 11% GDRI) |
| Scrap share | 0.13 |
| Hot metal share | 0.49 |
| Source type | Government report |
| Applicability | National aggregate |
| Status | FROZEN_EXTERNAL |

### Source 4: Fastmarkets 2023

| Field | Value |
|-------|-------|
| Population | Coal-DRI-IF units |
| Geography | India |
| Technology | Coal-based DRI |
| Route | Coal-DRI-IF |
| Year | 2023 |
| DRI share | 0.59 |
| Scrap share | 0.41 |
| Source type | Market intelligence |
| Applicability | Market observation |
| Status | FROZEN_EXTERNAL |

---

## Conflict Analysis

### Coal-DRI-EAF Charge Mix

| Source | DRI Share | Scrap Share | Conflict? |
|--------|-----------|-------------|-----------|
| IBM IMYB 2022 | 0.60 | 0.40 | — |
| CEEW 2023 | 0.875 | 0.125 | YES |

**Conflict:** IBM (60% DRI) vs CEEW (87.5% DRI) — different populations

### Coal-DRI-IF Charge Mix

| Source | DRI Share | Scrap Share | Conflict? |
|--------|-----------|-------------|-----------|
| Fastmarkets 2023 | 0.59 | 0.41 | — |

**No conflict** — only one source

---

## Resolution Strategy

### Current Status

**SCENARIO_ALTERNATIVES** — conflicting evidence preserved as scenario alternatives

**Rationale:**
1. IBM's 60% is a plant sample, not a national average
2. CEEW's 87.5% is a specific plant study
3. These represent different populations/technologies
4. Averaging would lose important information
5. Scenario alternatives preserve the uncertainty

### Model Treatment

| Parameter | Status | Used in Baseline | Universal? |
|-----------|--------|------------------|------------|
| Coal-DRI-EAF charge ratio | SCENARIO_ALTERNATIVES | NO | NO |
| Coal-DRI-IF charge ratio | SCENARIO_ALTERNATIVES | NO | NO |

---

## Mutation Test Results

### Test: DRI Charge = 100% Scrap

**File:** `COAL_DRI_CHARGE_EVIDENCE.csv`  
**Mutation:** Change `CDRI_GSI_IF_national` scrap share from 0.41 to 1.0  
**Test:** `test_dri_charge_evidence_never_100pct_scrap`  
**Expected:** FAIL (AssertionError)  
**Actual:** FAIL (AssertionError: CDRI_GSI_IF_national has a 100% scrap charge)  
**Result:** ✅ DETECTED

---

## Conclusion

**DRI charge-mix conflicts are correctly preserved:**

1. ✅ Conflicting sources documented (IBM vs CEEW)
2. ✅ Different populations identified
3. ✅ Scenario alternatives preserved (not averaged)
4. ✅ No universal national DRI charge ratio created
5. ✅ 100% scrap boundary enforced
6. ✅ Guardrail tests detect violations

**The repository correctly preserves scientific uncertainty rather than manufacturing a single value.**

**Status:** ✅ DRI CHARGE-MIX FORENSICS VERIFIED

---

*Generated 2026-08-17 as part of Phase 25E closure*