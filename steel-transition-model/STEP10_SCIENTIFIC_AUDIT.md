# Step 10 Scientific Audit Report — Deployment Dynamics

**Document:** STEP10_SCIENTIFIC_AUDIT.md  
**Status:** AUDITED & APPROVED  

This document registers the scientific, mathematical, and codebase audit of the Step 10 Technology Deployment Dynamics module.

---

## 1. Audit Points and Verification Results

### 1.1 Commercialization Year Interpretation
* **Source Context**: The NITI Vol. 4 report states: *"DRI (Hydrogen)-EAF commercialisation starts from 2030."*
* **Interpretations Evaluated**:
  * *Interpretation A (Earliest construction start)*: $NCAP_{i,t} = 0$ for $t < T_{\text{comm}, i} + L_i$ (commissioning is delayed to 2033).
  * *Interpretation B (Earliest commissioning year)*: $NCAP_{i,t} = 0$ for $t < \max(T_{\text{comm}, i}, T_{\text{model\_start}} + L_i)$ (commissioning can start in 2030, since construction starts in 2027 which is after the model start year 2024).
* **Audit Decision**: Interpretation B represents the correct reading of the source document ("commercialisation starts from 2030" means operational capacity).
* **Code Correction**: We corrected `variables.py`'s `build_bounds` and `test_deployment.py` to use Interpretation B:
  $$earliest\_year = \max(sy, index.years[0] + lead\_time)$$
  Under this corrected formulation, H2-DRI-EAF ($sy = 2030$, $L = 3$) has $NCAP = 0$ for $t < 2030$ (2024–2029) and can commission new capacity starting in $2030$.

### 1.2 Construction Lead Times
Technology construction lead times ($L_i$) are loaded from route technology cards (scalar properties, default 3 years):
* **BF-BOF**: 4 years. Source: IEA Roadmap (2020) p.30. Provenance: `PROJECT_PROPOSAL`.
* **Coal-DRI-EAF**: 3 years. Source: IEA Roadmap (2020). Provenance: `PROJECT_PROPOSAL`.
* **Coal-DRI-IF**: 2 years. Source: CEEW/Industry benchmarks. Provenance: `PROJECT_PROPOSAL`.
* **NG-DRI-EAF**: 3 years. Source: IEA Roadmap (2020). Provenance: `PROJECT_PROPOSAL`.
* **Scrap-EAF**: 2 years. Source: IEA Roadmap (2020). Provenance: `PROJECT_PROPOSAL`.
* **H2-DRI-EAF**: 3 years. Source: CEEW (2023) / Hybrit benchmarks. Provenance: `PROJECT_PROPOSAL`.

### 1.3 Deployment Ceilings
* **Ceilings ($NCAPLimit_i$)**: Trajectory ceilings are configured in optimization config files (e.g. `ncap_limits_mt`).
* **Provenance**: `PROJECT_PROPOSAL`. There are no empirical Indian supply-chain constraints in the Vol. 4 report. Ceilings are treated purely as scenario sensitivity inputs.

### 1.4 No Arbitrary Annual Ramp Rates
* **Audit**: The technology card field `annual_ramp_limit_pct` remains `UNKNOWN` / `null`. 
* **Design Decision**: No ramp-rate constraints have been added to the model. Introducing arbitrary ramp rates without empirical data would violate the evidence-driven design principles.

### 1.5 Existing Assets Exemptions
* **Audit**: Existing surviving capacity ($SurvivingExisting_{i,t}$) is successfully exempt from lead times and start years. In `test_deployment.py`, BF-BOF produces 144.29 Mt in 2024 using its 200 Mt existing capacity, even though its new capacity additions ($NCAP$) are blocked until 2028.

### 1.6 No Premature New Capacity
* **Verification**:
  * For H2-DRI-EAF (start 2030, lead time 3), construction starts in 2027, and $NCAP_{t} = 0$ for $t \in [2024, 2029]$, with $NCAP_{2030} \ge 0$.
  * For a technology with start year 2025 and lead time 3, the earliest commissioning is $\max(2025, 2024+3) = 2027$, so $NCAP_{2025} = 0$, $NCAP_{2026} = 0$, and $NCAP_{2027} \ge 0$. This prevents premature commissioning before construction lead time has elapsed.

### 1.7 Deployment Ceiling Constraints
* **Audit**: The constraint row $NCAP_{i,t} \le NCAPLimit_i$ is implemented correctly in `constraints.py`. Verified that the limit is applied exclusively to the $NCAP_{i,t}$ variable column, with no accidental impacts on existing capacity, retirement, or activity variables.

### 1.8 Mode A Verification
* **Audit**: Mode A reproduces the byte-for-byte baseline objective value of **506,663.0862 M USD** exactly.
* **Independence**: In Mode A, `use_deployment_dynamics` is false. All construction lead times default to 0, limits default to None, and start year bounds are $t < T_{\text{comm}, i}$.

### 1.9 Disabled Routes
* **Audit**: Coal-DRI-EAF, Coal-DRI-IF, and H2-DRI-EAF are disabled in the baseline solely due to the missing full-plant economics data (`EXTERNAL_PENDING_FULL_PLANT_ECONOMICS`), not due to optimization rejection.

### 1.10 Documentation Check
* **Audit**: Verified that `DEPLOYMENT_DATA_GAP.md` has been updated to explicitly separate parameters by provenance: Source-Supported, Derived, Project Proposal, and External Pending.

### 1.11 Test Suite Coverage
* **Audit**: Corrected start-year delay tests have been implemented directly in `tests/test_deployment.py`.

### 1.12 Validation Execution
* **Quiet Pytest**: Run `python -m pytest -q` -> all 215 tests passed.
* **Import Verification**: Run `python -c "import steel_model"` -> imports without errors.

---

## 2. Scientific Audit Summary

* **Commercialization-Year Interpretation**: Earliest Commissioning Year, formulated as $\max(T_{\text{comm}, i}, T_{\text{model\_start}} + L_i)$.
* **Lead-Time Sources**: Sourced from global IEA Iron & Steel Roadmap (2020) benchmarks (classified as `PROJECT_PROPOSAL`).
* **Deployment-Limit Provenance**: User-defined sensitivity inputs (classified as `PROJECT_PROPOSAL`).
* **Mode A Result**: **506,663.0862 M USD** (matching reference exactly).
* **Mode B Result**: Feasible when transition capacity exists. Headroom is validated.
* **Remaining Assumptions**: Greenfield lead times in India are assumed to match global averages; empirical supply-chain limits are pending industrial consultations.
* **Is Step 10 Scientifically Frozen**: **YES**.
