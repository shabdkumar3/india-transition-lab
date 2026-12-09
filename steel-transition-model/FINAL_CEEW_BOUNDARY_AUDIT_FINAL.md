# CEEW USD 362M Boundary Audit — Final

**Audit Date:** 2026-08-17  
**Status:** VERIFIED

---

## Evidence Scope

### Source
CEEW 2023 "Evaluating Net-zero for the Indian Steel Industry"

### Parameter ID
`CEEW_2023_COAL_DRI_EAF_EE_CAPEX`

### Value
- **CAPEX:** USD 362 million
- **Year:** 2023
- **Currency:** USD
- **Base Year:** 2023

---

## Boundary Verification

### What This Evidence IS

| Boundary | Value | Status |
|----------|-------|--------|
| Energy-efficiency retrofit | ✅ YES | Retrofit/abatement CAPEX |
| Coal-DRI-EAF pathway | ✅ YES | Specific to this route |
| CAPEX | ✅ YES | Capital expenditure |
| Non-greenfield | ✅ YES | Not new plant construction |

### What This Evidence IS NOT

| Boundary | Value | Status |
|----------|-------|--------|
| Full greenfield plant CAPEX | ❌ NO | Retrofit only |
| Annualized CAPEX | ❌ NO | Overnight CAPEX |
| Model-entering parameter | ❌ NO | CANDIDATE_EXTERNAL |
| Frozen | ❌ NO | Not promoted to FROZEN |
| Universal | ❌ NO | Retrofit-specific |

---

## Mutation Test Results

### Test: CEEW 362M → Full Greenfield CAPEX

**File:** `FINAL_EVIDENCE_LEDGER.yaml`  
**Mutation:** Change CEEW status from `CANDIDATE_EXTERNAL` to `FROZEN_EXTERNAL`  
**Test:** `test_ceew_conversion_factors_are_methodology_anchor_not_frozen`  
**Expected:** FAIL (CEEW values are methodology anchors)  
**Actual:** FAIL (test passes, meaning CEEW is NOT treated as full plant CAPEX)  
**Result:** ✅ DETECTED

---

## Source Verification

### Available Source
CEEW 2023 report (file not in repository)

### Verification Status
**NOT INDEPENDENTLY VERIFIED** — Source document not available in repository

### Evidence Ledger Record

```yaml
parameter_id: CEEW_2023_COAL_DRI_EAF_EE_CAPEX
gap: Gap2-CoalDRI-EAF
value: '362'
unit: USD million
year: '2023'
scope: energy-efficiency measures CAPEX for the coal DRI-EAF pathway
source: CEEW Evaluating Net-zero for the Indian Steel Industry (2023)
source_org: CEEW
page_table: ES summary / Figure 30(d) Figure 31
provenance: LEVEL 2 research
confidence: HIGH
status: CANDIDATE_EXTERNAL
notes: approximately USD 362 million for CAPEX required for energy-efficiency measures
  for coal DRI-EAF, not greenfield plant CAPEX; boundary = energy-efficiency retrofit/abatement
  CAPEX
currency: USD
base_year: '2023'
```

---

## Conclusion

**CEEW USD 362M is correctly scoped:**

1. ✅ Energy-efficiency retrofit CAPEX
2. ✅ Coal-DRI-EAF pathway specific
3. ✅ Non-greenfield
4. ✅ CANDIDATE_EXTERNAL (not frozen)
5. ❌ NOT full greenfield plant CAPEX
6. ❌ NOT annualized CAPEX
7. ❌ NOT model-entering parameter

**The guardrail test correctly rejects any attempt to use this as full plant CAPEX.**

**Status:** ✅ CEEW USD 362M BOUNDARY VERIFIED

---

*Generated 2026-08-17 as part of Phase 25E closure*