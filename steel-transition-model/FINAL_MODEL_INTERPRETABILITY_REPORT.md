# FINAL MODEL INTERPRETABILITY REPORT
## India Steel Transition Model — Final Model Interpretability
**Date:** 2026-08-15

---

## 1. Per-Route Interpretability Classification

The scientific interpretability of each route in the model is classified based on the completeness of its parameters across economic, resource, fleet, and policy dimensions.

| Route | Economic Completeness | Resource Completeness | Fleet Completeness | Policy Completeness | Overall Interpretability |
|---|---|---|---|---|---|
| **BF-BOF** | CONDITIONAL | PENDING | KNOWN | COMPLETE | **CONDITIONALLY_INTERPRETABLE** |
| **NG-DRI-EAF** | CONDITIONAL | COMPLETE | UNKNOWN | COMPLETE | **CONDITIONALLY_INTERPRETABLE** |
| **Scrap-EAF** | **COMPLETE** | **COMPLETE** | UNKNOWN | COMPLETE | **CONDITIONALLY_INTERPRETABLE** |
| **Coal-DRI-IF** | PENDING | PENDING | UNKNOWN | PENDING | **DATA_LIMITED** |
| **Coal-DRI-EAF** | PENDING | PENDING | UNKNOWN | PENDING | **DEFERRED** |
| **H2-DRI-EAF** | PENDING | COMPLETE | UNKNOWN | COMPLETE | **NOT_REPRESENTED** |

### Key Classification Notes:
* **Scrap-EAF economic and resource completeness is COMPLETE:** The scrap intensity is frozen from peer-reviewed literature (1.05 t/t, Xylia et al. 2018). However, because the EAF starting fleet feedstock split is unknown (EAF capacity of 36.61 Mt contains unspecified EAF routes), its overall interpretability is capped at **CONDITIONALLY_INTERPRETABLE**.
* **Coal-DRI-EAF is DEFERRED:** Because there is no EAF-specific DRI charge ratio in India (it is a flexible dynamic range of 30-80%), this route has no frozen parameters and is excluded from baseline costed runs.
* **H2-DRI-EAF is NOT_REPRESENTED:** The electrolyser component is frozen (452/7 USD/kWe), but the full-plant capital cost remains `EXTERNAL_PENDING` (no verified page-level source). The route is disabled in baseline solves.
* **Coal-DRI-IF is DATA_LIMITED:** The DRI charge ratio is unresolved between IBM (40%) and CEEW (61% weighted average) and kept as scenario alternatives. Its overnight CAPEX is external (61.5 USD/t).

### Phase 24A fleet-closure update (2026-08-16)

The JPC-sourced route-level fleet is now CLOSED at national level (MoS AR
2025-26 Annexure IV/V, Source: JPC; see `FINAL_JPC_FLEET_CLOSURE_REPORT.md`):

* Route-level production: BOF 62.488 / EAF 31.612 / IF 58.080 Mt (total 152.180 Mt).
* Route-level capacity: BOF identifiable 34.109 / NG-DRI-EAF 9.600 / EAF-OTHER
  9.323 / IF 81.920 / mixed producers 65.381 Mt — reconstructs exactly to
  200.333 Mt national capacity.

Interpretability impact:
* National route aggregates (capacity + production) are now **FROZEN_EXTERNAL
  context** for the fleet dimension — the aggregate fleet split is no longer a
  data gap at national level.
* Plant-level route allocation remains **PARTIALLY CLOSED** (mixed-producer
  sub-gap 65.381 Mt: TSL/JSW/JSPL single JPC rows without internal BOF/EAF
  split; EAF feedstock split untabulated).
* Plant-level commissioning vintages remain **PARTIALLY CLOSED / SOURCE-LIMITED**
  (JPC capacity tables carry no commissioning years).
* No official model change: `existing_capacity_per_route_mt` stays 0.0 (no
  force-allocation of the sub-gap); official baseline remains
  **506,663.08615429624 M USD**.

---

## 2. Model Runs and Verification

| # | Run | Config File | Status | Objective Value (M USD) |
|---|---|---|---|---|
| 1 | **Official Mode A (Control)** | `configs/optimization/baseline.yaml` | OPTIMAL | **506,663.08615429624** |
| 2 | **Candidate Data-Closed Mode A** | `configs/optimization/baseline_data_closed_phase20.yaml` | OPTIMAL | **1,692,977.79** |
| 3 | **CPS Mode B** | `configs/optimization/mode_b_policy.yaml` (CPS) | OPTIMAL | **506,663.08615429624** |
| 4 | **NZS Mode B** | `configs/optimization/mode_b_policy.yaml` (NZS) | OPTIMAL | **506,663.08615429624** |
| 5 | **Uncertainty Study** | `scripts/step18_uncertainty_pathway.py` | 26 scenarios feasible | mean: **1,345,152** |

*Note: The official Mode A baseline remains byte-for-byte invariant. Mode B runs reproduce the baseline exactly when uncertainty overrides are turned off (control run behaviour).*

---

## 3. Robustness Recheck (Answers A–F)

Robustness is assessed as the fraction of tested scenarios in which the route is selected and active.

### A. Does Scrap-EAF remain non-dominant?
**Yes.** Under defensible scrap-intensity bounds (1.00 to 1.15) and a scrap price of 250 USD/t, Scrap-EAF has a **0% presence frequency** in 2050 across all tested scenarios. Its apparent 100% dominance in the baseline is confirmed to be an artifact of zero scrap cost. In the candidate run, enabling scrap cost increases the objective value to 1,692,977.79 M USD.

### B. Does Coal-DRI-IF remain conditional after DRI charge ratio reconciliation?
**Yes.** Coal-DRI-IF is present in **50% of the tested scenarios** with a mean 2050 share of **0.251** (max 0.527). Its competitiveness is conditional on the DRI charge ratio alternative used (`DRI_IBM_LOW = 0.40` vs. `DRI_MARKET_HIGH = 0.59–0.70`). It is a scenario-dependent competitor, not a frozen baseline selection.

### C. Does improved fleet evidence change the transition?
**Materially moves cost, but does not flip the technology selection.** The fleet uncertainty scenarios (Alternative, Central, Conservative) produce objective spreads of **8.2% to 10.6%** within each family, which exceeds the 5% materiality threshold. The route-level capacity split remains a documented gap; the baseline route capacity is kept at 0.0 to prevent silent data leakage.

### D. Does H2-DRI become interpretable?
**No.** The full-plant CAPEX and fixed OPEX remain `EXTERNAL_PENDING` (unverifiable from primary source extract). The route is not represented in baseline solves.

### E. What is robust under CPS?
* **BF-BOF is ROBUST** (presence frequency = 1.00, mean 2050 share = 0.749).
* Coal-DRI-IF is conditionally robust (presence frequency = 0.50, mean 2050 share = 0.251).
* All other routes remain unresolved or disabled.

### F. What is robust under NZS?
* **BF-BOF is ROBUST** (presence frequency = 1.00, mean 2050 share = 0.749). No scenario flips this finding under the current approved rules.
* Unresolved-dependent conclusions that are blocked: H2-DRI-EAF, Coal-DRI-EAF, route-level fleet split, Coal-DRI-IF full-plant economics (retained as external scenario), and scrap availability (dynamic scrap parameters are proposal-level).

---

## 4. Discipline Statement: What the Model Can and Cannot Say

### What the model CAN say:
1. BF-BOF remains the stable backbone technology through 2050 under current policy windows and cost structures.
2. Scrap-EAF dominance is highly sensitive to scrap availability and scrap cost; it does not survive realistic feedstock pricing.
3. Coal-DRI-IF can be a significant transitional competitor, but its cost competitiveness is highly sensitive to the DRI-scrap charge ratio.

### What the model CANNOT say:
1. The exact role or competitiveness of H2-DRI-EAF (requires full-plant CAPEX verification).
2. The role of Coal-DRI-EAF (deferred due to lack of EAF-specific charge ratio).
3. The specific replacement pathway of existing units (requires JPC route capacity split and vintages).
4. Any probability statements (uncertainty values are expressed strictly as the fraction of tested scenarios, never as probabilities).
