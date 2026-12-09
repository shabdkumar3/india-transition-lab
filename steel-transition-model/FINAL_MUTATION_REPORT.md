# Programmatic Mutation Testing Report

**Execution Date:** 2026-08-17  
**Status:** ALL MUTATIONS DETECTED AND RESTORED

---

| Mutation ID | Mutation Description | Target File | Detected | Expected | Restored | Actual Detection Mode |
|---|---|---|---|---|---|---|
| MUT_001 | Inject 100% scrap into DRI evidence | `COAL_DRI_CHARGE_EVIDENCE.csv` | **YES** | FAIL | YES | `================================== FAILURES =================================== E               AssertionError: CDRI_GSI_IF_national (Coal-DRI-IF) has...` |
| MUT_002 | Inject Ludhiana evidence into DRI charge context | `FINAL_MASTER_EVIDENCE_DATA.csv` | **YES** | FAIL | YES | `================================== FAILURES =================================== E           AssertionError: Ludhiana evidence must stay Scrap-EAF scop...` |
| MUT_003 | Remove Scrap-EAF/scrap from baseline allowances | `configs/optimization/baseline_data_closed.yaml` | **YES** | FAIL | YES | `================================== FAILURES ===================================         Raises ValueError on missing required keys. No scientific cons...` |
| MUT_004 | Enable M1 in Mode A baseline config | `configs/runs/mode_a_baseline.yaml` | **YES** | FAIL | YES | `================================== FAILURES =================================== E       pydantic_core._pydantic_core.ValidationError: 1 validation err...` |
| MUT_005 | Treat CEEW 362M as full Coal-DRI-EAF plant CAPEX | `FINAL_EVIDENCE_LEDGER.csv` | **YES** | FAIL | YES | `================================== FAILURES =================================== E       AssertionError: assert 'FROZEN' == 'DERIVED_METHODOLOGY_ANCHOR...` |
| MUT_006 | Promote H2-DRI full plant CAPEX to FROZEN | `data/external/external_parameter_freeze.yaml` | **YES** | FAIL | YES | `================================== FAILURES =================================== E       AssertionError: assert 'FROZEN_EXTERNAL' == 'EXTERNAL_PENDING'...` |
| MUT_007 | Treat VOM=0 as frozen fact instead of documented absence | `src/steel_model/audit/completeness.py` | **YES** | FAIL | YES | `================================== FAILURES =================================== E           AssertionError: assert 'FROZEN_EXTERNAL' == 'EXTERNAL_PEND...` |
| MUT_008 | Remove allowance for Scrap-EAF/scrap, expect silent None->0 | `configs/optimization/baseline.yaml` | **YES** | FAIL | YES | `================================== FAILURES ===================================         Raises ValueError on missing required keys. No scientific cons...` |


---

## Forensic Verification details

All mutated config/code files were verified using SHA256 hashes before and after execution to ensure 100% baseline code integrity recovery.
