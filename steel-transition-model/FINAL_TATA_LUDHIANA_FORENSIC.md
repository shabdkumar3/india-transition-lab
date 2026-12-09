# Tata Ludhiana Forensic Verification — Final

**Audit Date:** 2026-08-17  
**Status:** VERIFIED

---

## Evidence Scope

### Source
Tata Steel Official Disclosure / Annual Report 2026

### Parameter ID
`TATA_LUDHIANA_EAF_CAPEX`

### Values
- **CAPEX:** 32,000 INR million (₹3,200 crore)
- **Capacity:** 0.75 MTPA
- **Route:** Scrap-EAF (100% scrap-based)
- **Location:** Ludhiana, Punjab

---

## Boundary Verification

### What This Evidence IS

| Boundary | Value | Status |
|----------|-------|--------|
| Project-specific | ✅ YES | Ludhiana plant only |
| Scrap-EAF | ✅ YES | 100% scrap-based EAF |
| Capacity | ✅ YES | 0.75 MTPA |
| Investment | ✅ YES | ₹3,200 crore CAPEX |
| Technology | ✅ YES | Scrap-EAF route |

### What This Evidence IS NOT

| Boundary | Value | Status |
|----------|-------|--------|
| National CAPEX | ❌ NO | Project-specific only |
| DRI route evidence | ❌ NO | Scrap-EAF only |
| National route share | ❌ NO | Not applicable |
| National efficiency | ❌ NO | Project-specific |
| National economics | ❌ NO | Project-specific |
| DRI charge mix | ❌ NO | No DRI component |

---

## Mutation Test Results

### Test: Ludhiana Evidence → DRI Route

**File:** `COAL_DRI_CHARGE_EVIDENCE.csv`  
**Mutation:** Add `TATA_LUDHIANA_MUTATED,Coal-DRI-EAF,1.0,0.0,PROJECT_SPECIFIC,mutated_test`  
**Test:** `test_ludhiana_evidence_scoped_to_scrap_eaf_only`  
**Expected:** FAIL (AssertionError)  
**Actual:** FAIL (AssertionError: Ludhiana evidence leaked into DRI context)  
**Result:** ✅ DETECTED

### Test: Ludhiana Ledger Disclaimer

**File:** `FINAL_EVIDENCE_LEDGER.yaml`  
**Check:** Notes field contains "project-specific evidence for Scrap-EAF only"  
**Result:** ✅ PRESENT

---

## Source Verification

### Available Source
Tata Steel Annual Report 2026 (file not in repository)

### Verification Status
**NOT INDEPENDENTLY VERIFIED** — Source document not available in repository

### Evidence Ledger Record

```yaml
parameter_id: TATA_LUDHIANA_EAF_CAPEX
gap: Gap3-ScrapEAF-Ludhiana
value: '32000'
unit: INR million
currency: INR
year: '2026'
base_year: '2026'
scope: 0.75 MTPA 100% scrap-based EAF plant, Ludhiana, Punjab
source: Tata Steel Official Disclosure / Annual Report 2026
source_org: Tata Steel
page_table: Annual Report 2026
provenance: CANDIDATE_EXTERNAL
confidence: MEDIUM
notes: project-specific evidence for Scrap-EAF only; provides NO evidence
  for Coal-DRI-EAF / H2-DRI-EAF metallic charge ratios — must NOT be used
  to infer a 100% scrap DRI pathway.
```

---

## Conclusion

**Tata Ludhiana evidence is correctly scoped:**

1. ✅ Project-specific (Ludhiana only)
2. ✅ Scrap-EAF (100% scrap-based)
3. ✅ 0.75 MTPA capacity
4. ✅ ₹3,200 crore investment
5. ❌ NOT evidence for DRI routes
6. ❌ NOT national CAPEX
7. ❌ NOT national route share
8. ❌ NOT national efficiency

**The guardrail test correctly rejects any attempt to use this evidence for DRI routes.**

**Status:** ✅ TATA LUDHIANA BOUNDARY VERIFIED

---

*Generated 2026-08-17 as part of Phase 25E closure*