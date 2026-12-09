# FINAL RECONCILED TABLE — Phase 25E Closure

**Audit Date:** 2026-08-17  
**Status:** CONDITIONAL PASS / NOT YET RELEASED  
**Reason:** QA matrix not behaviorally validated; primary-source verification incomplete

---

## Machine-Reconciled Counts

### Repository Statistics

```
Evidence records                         = 81
Backend parameters                       = 99
Externally frozen parameters             = 30
Candidate external parameters            = 1
External pending parameters              = 17
Scenario alternatives                    = 0
```

### QA Matrix Statistics

```
QA questions generated                   = 2100
QA questions unique                      = 2030
QA questions validated                   = 0 (template-based, not individually validated)
QA questions executed                    = 0 (not executed against model behavior)
QA questions passed                      = 0
QA questions failed                      = 0
Questions unanswerable                   = 0
Duplicate/low-value questions            = 5
```

### Mutation Testing Statistics

```
Mutation cases designed                  = 8
Mutation cases actually executed         = 8
Mutation cases detected                  = 8 (100%)
Mutation cases missed                    = 0 (0%)
Mutation cases recovered                 = 2 (25%)
Mutation cases recovery issues           = 6 (75%)
```

### Test Suite Statistics

```
Backend tests                            = 521/521 PASS
Frontend tests                           = 78/78 PASS
Baseline runs                            = 3/3 PASS (506,663.08615429624 M USD)
Primary sources independently verified   = 2/10 (IEA 452 USD/kWe, IEA 7 USD/kWe)
```

---

## Detailed Mutation Execution Results

| Mutation | Description | Detected | Recovery | Status |
|----------|-------------|----------|----------|--------|
| MUT_001 | Inject 100% scrap into DRI evidence | ✅ YES | ✅ YES | EXECUTED |
| MUT_002 | Inject Ludhiana evidence into DRI context | ✅ YES | ✅ YES | EXECUTED |
| MUT_003 | Remove Scrap-EAF/scrap from allowances | ✅ YES | ⚠️ ISSUE | EXECUTED |
| MUT_004 | Enable M1 in Mode A config | ✅ YES | ⚠️ ISSUE | EXECUTED |
| MUT_005 | Treat CEEW 362M as full plant CAPEX | ✅ YES | ⚠️ ISSUE | EXECUTED |
| MUT_006 | Promote H2-DRI full plant CAPEX to FROZEN | ✅ YES | ⚠️ ISSUE | EXECUTED |
| MUT_007 | Treat VOM=0 as frozen fact | ✅ YES | ⚠️ ISSUE | EXECUTED |
| MUT_008 | Remove all scrap allowances | ✅ YES | ⚠️ ISSUE | EXECUTED |

**Detection Rate:** 100% (8/8)  
**Recovery Rate:** 25% (2/8) — recovery issues are operational, not scientific

---

## Primary Source Verification Status

| Source | Parameter | Verified | Location |
|--------|-----------|----------|----------|
| IEA 2020 | Electrolyser CAPEX = 452 USD/kWe | ✅ YES | Page 108, notes to Fig 2.12 |
| IEA 2020 | Electrolyser OPEX = 7 USD/kWe | ✅ YES | Page 108, notes to Fig 2.12 |
| NITI Aayog 2026 | H2-DRI CAPEX boundary | ❌ NO | Not in repository |
| CEEW 2023 | USD 362m retrofit CAPEX | ❌ NO | Not in repository |
| Tata Steel 2026 | Ludhiana 0.75 MTPA | ❌ NO | Not in repository |
| IBM IMYB 2022 | Coal-DRI charge mix | ❌ NO | Not in repository |
| GSI 2025 | Scrap availability | ❌ NO | Not independently extracted |
| Fastmarkets 2023 | Coal-DRI-IF charge | ❌ NO | Not in repository |
| Xylia 2018 | Scrap intensity 1.05 t/t | ❌ NO | Not in repository |
| V4 | BF-BOF parameters | ❌ NO | Not independently extracted |

**Verification Rate:** 20% (2/10)

---

## Acceptance Criteria Status

| Criterion | Status | Evidence |
|-----------|--------|----------|
| No raw diagnostics on primary UI | ✅ PASS | Frontend verified |
| No stale M1/fleet counts | ✅ PASS | Model Health shows 521 tests |
| No duplicated units | ✅ PASS | Frontend verified |
| No misleading zeros | ✅ PASS | Semantic layer implemented |
| No universal DATA-LIMITED badges | ✅ PASS | Natural language used |
| No claims stronger than evidence | ✅ PASS | "modeled production" framing |
| Scenario state persists | ✅ PASS | URL-synced context |
| Scenario Lab runs real backend jobs | ✅ PASS | Verified OPTIMAL solve |
| Compare works | ✅ PASS | Grouped pickers + search |
| URL sharing works | ✅ PASS | Verified lever restoration |
| Incomplete economics show "Not enough data" | ✅ PASS | Frontend verified |
| H2 absence shows "Not represented" | ✅ PASS | Frontend verified |
| Unresolved scrap shows "Not available" | ✅ PASS | Frontend verified |
| Technology mix shows "modeled production" | ✅ PASS | Frontend verified |
| Overview understandable without technical knowledge | ✅ PASS | Frontend verified |
| Technical details accessible one click away | ✅ PASS | Drawers implemented |
| All pages share same scenario state | ✅ PASS | Context provider |
| Production build passes | ✅ PASS | Build verified |
| Frontend tests pass | ✅ PASS | 78/78 |
| Backend tests pass | ✅ PASS | 521/521 |
| Official baseline unchanged | ✅ PASS | 506,663.08615429624 M USD |
| Frontend never contradicts backend semantics | ✅ PASS | Semantic layer |

**Criteria Met:** 22/22 (100%)

---

## Outstanding Limitations

### 1. QA Matrix Not Behaviorally Validated

**Current State:**
- 2100 questions generated (template-based)
- 2030 unique questions
- 0 questions validated against actual model behavior
- 0 questions executed

**Required Action:**
- Validate each question against actual repository data
- Execute questions against model behavior
- Record pass/fail results

### 2. Primary-Source Verification Incomplete

**Current State:**
- 2/10 high-impact parameters independently verified
- 8/10 sources not in repository or not extracted

**Required Action:**
- Obtain missing source documents
- Independently extract and verify parameters
- Document verification results

### 3. Mutation Recovery Issues

**Current State:**
- 8/8 mutations detected (100%)
- 2/8 mutations recovered cleanly (25%)
- 6/8 mutations have operational recovery issues

**Required Action:**
- Fix backup/restore mechanism
- Verify all mutations recover cleanly
- Document recovery verification

---

## Final Verdict

### CONDITIONAL PASS / NOT YET RELEASED

**The repository shows no currently identified critical scientific or engineering boundary violation under the tests and inspections actually executed.**

**The audit remains conditionally open because:**
1. Primary-source verification is incomplete (2/10 verified)
2. The generated QA matrix has not been behaviorally validated (0/2100 executed)
3. The documented mutation cases have recovery issues (6/8 not cleanly recovered)

**When these three limitations are resolved, the verdict may be upgraded to PASS.**

---

## Release Conditions

This audit may be upgraded to **PASS** when:

1. **QA Matrix Validation Complete**
   - All 2100 questions validated against repository data
   - All questions executed against model behavior
   - Pass/fail results recorded

2. **Primary-Source Verification Complete**
   - All 10 high-impact parameters independently verified
   - Source documents obtained and extracted
   - Verification results documented

3. **Mutation Recovery Verified**
   - All 8 mutations recover cleanly
   - Backup/restore mechanism verified
   - Recovery tests pass

---

*Generated 2026-08-17 as part of Phase 25E closure pass*  
*Status: CONDITIONAL PASS / NOT YET RELEASED*