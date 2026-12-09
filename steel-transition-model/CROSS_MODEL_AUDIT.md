# Cross-Model Integration Audit
## India Steel Transition Model - Steps 1-5

**Audit date**: 2026-08-12  
**Repository state audited**: current workspace snapshot at `D:\niti\steel-transition-model`

## Current status

The codebase now behaves as one coherent Steps 1-5 pre-optimization system at the software level:

- Packaging works with editable installation.
- `python -c "import steel_model"` succeeds after editable install.
- Full automated suite passes: **85/85 tests**.
- Asset namespace mismatch is fixed through an explicit legacy-to-canonical mapping layer.
- Technology cards and the Step 5 resource registry no longer contradict each other on the audited resource coefficients.
- Mode A now explicitly blocks Mode B-only dynamic scrap and endogenous learning toggles.

## What changed in this takeover

1. A shared canonical technology ID authority was added in `src/steel_model/technology_ids.py`.
2. Legacy asset IDs such as `BF_BOF` are normalized explicitly to canonical route IDs such as `BF-BOF`.
3. Asset loaders, asset records, and asset tests now operate on the same canonical namespace.
4. Technology card resource entries were aligned to the Step 5 audit:
   - `iron_ore` stays as a working value but is marked `EXTERNAL_PENDING`
   - BF-BOF coal and coal-DRI coal entries are now explicit `null`
   - Scrap-EAF scrap entry is now explicit `null`
   - H2-DRI-EAF hydrogen is now tagged `V4`
5. Technology card models now preserve explicit `null` pending coefficients instead of silently dropping them.
6. Mode A / Mode B separation is enforced in configuration validation.
7. Regression tests were added for:
   - explicit technology ID alias mapping
   - Mode A blocking Mode B-only switches
   - technology-card vs Step 5 source-of-truth consistency
   - critical unit consistency checks

## Audit findings

### Critical issues

- None remain in code execution or package loading.

### Moderate issues resolved

- **Technology namespace collision**: resolved with explicit alias mapping and canonical route IDs.
- **Resource source-of-truth conflict**: resolved between `configs/technologies/*.yaml` and `configs/resources/steel_intensities.yaml`.
- **Mode boundary leakage**: resolved by disallowing dynamic scrap and endogenous learning inside `MODE_A`.

### Scientific open items still not resolved

These are not code bugs, but they still block scientifically complete Step 6 external-data closure:

- Route CAPEX, FOM, and VOM remain `EXTERNAL_PENDING`.
- Technology lifetimes remain `PROJECT_PROPOSAL`.
- Real technology-wise installed capacity remains unresolved for Mode A.
- Asset vintages remain representative cohorts for Mode B only.
- BF-BOF coking coal intensity remains unresolved.
- Coal-DRI non-coking coal intensity remains unresolved.
- Scrap-EAF gross scrap charge remains unresolved.
- Ore intensity values remain working estimates pending external confirmation.

## Step 6 gate decision

**Step 6 is not yet scientifically complete to execute end-to-end.**

What is ready:

- The software boundary for Steps 1-5 is internally consistent.
- Provenance and null-handling are now explicit.
- The repo is ready for disciplined external data acquisition.

What is not ready to claim:

- The system is not "fully validated."
- The outstanding `EXTERNAL_PENDING` parameters are not resolved.
- ML remains deferred.
- MILP implementation remains out of scope for this takeover.
