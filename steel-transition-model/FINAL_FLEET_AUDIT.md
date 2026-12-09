# FINAL FLEET AUDIT

**Phase 25D — Final Backend Closure**
**Repository:** `D:\niti\steel-transition-model`
**Status:** COMPLETE — national route-level capacity and production are
source-closed (JPC); plant-level vintages remain a documented, quantified gap.

---

## 1. National route closure (JPC, FROZEN_EXTERNAL) — Gap 13

Source: Ministry of Steel Annual Report 2025-26, Annexure IV (capacity, p.182)
and Annexure V (production, p.183); underlying data JPC. Machine-readable:
`data/external/assets/JPC_ROUTE_CAPACITY_2024_25.csv`,
`FINAL_PARAMETER_CLOSURE_MATRIX.json` (jpc_fleet_closure block, 9 rows).

**Production FY2024-25 (verified route split):**

| Route | Production (Mt) |
|---|---|
| BF-BOF (BOF) | 62.488 |
| EAF | 31.612 |
| IF | 58.080 |
| **Total** | **152.180** |

**Capacity FY2024-25 (reconciliation to 200.333 Mt):**

| Bucket | Capacity (Mt) |
|---|---|
| BF-BOF identifiable (SAIL 20.632 + RINL 7.300 + NMDC 3.000 + OTHER BOF 3.177) | 34.109 |
| IF (OTHER IF row; FY23-24 row 68,797 kt = 68.8 Mt matches the Phase-20 frozen aggregate) | 81.920 |
| EAF identifiable (AM/NS 9.600 + **OTHER EAF 9.323**) | 18.923 |
| Mixed producers, route split not tabulated (TSL 21.581 + JSW 34.200 + JSPL 9.600) | 65.381 |
| **Total** | **200.333** |

The OTHER-EAF 9.323 Mt bucket is included; the register reconciles exactly to
200.333 Mt with no rounding drift (enforced by
`tests/test_data_closure.py::test_phase24a_jpc_route_csv_exists_and_reconciles`).

## 2. Interpretability status (do not overclaim)

| Dimension | Status |
|---|---|
| Route-level national capacity | **CLOSED / SOURCE-BACKED** (JPC via MoS AR 2025-26) |
| Route-level national production | **CLOSED / SOURCE-BACKED** |
| Plant-level route allocation | **PARTIALLY CLOSED** (23-plant register; mixed-producer 65.381 Mt unallocated by route) |
| Plant-level commissioning vintages | **PARTIALLY CLOSED / SOURCE-LIMITED** (exact commissioning years only where disclosed; no fabricated vintages) |

The fleet register (`data/external/assets/india_steel_fleet_register.yaml/.csv`)
marks `route_transition_interpretability: false` by design: the model's
`existing_capacity_per_route_mt` remains 0 for all enabled routes because the
route-level split of the 200.333 Mt aggregate into the model's ENABLED-route
crude-steel capacity is a documented GAP (EAF feedstock split; BF hot-metal vs
crude boundary; mixed-producer allocation). **No route capacity is fabricated
and no route split is inferred from production shares.**

## 3. Reconciliation gap (explicit, not forced)

- Known route-allocated capacity (BF-BOF identifiable + IF + EAF identifiable):
  34.109 + 81.920 + 18.923 = **134.952 Mt**.
- Mixed producers (TSL/JSW/JSPL) unallocated by route: **65.381 Mt** — the
  reconciliation gap is exactly this bucket; it is documented, not distributed.
- National context: 200.333 Mt total; production 152.180 Mt (75.96% utilisation
  at national level — context only, capacity is never inferred from production).

## 4. Legislative national EAF capacity cross-check

- **Ministry of Steel Rajya Sabha Answer (27 March 2026):**
  Reports national EAF capacity reached **43.99 Mt in FY2025-26** (up from 40.51 Mt in FY2019-20).
  This national number includes EAF capacity within the mixed producers (65.381 Mt bucket) and secondary sectors, confirming that the JPC EAF category (18.923 Mt) represents only a subset of EAF capability.

## 5. Conclusions

1. National route aggregates are closed with exact JPC-sourced figures and reconciliation tests.
2. Plant-level vintage closure remains the fleet's only open sub-gap; the exact evidence needed is JPC plant-wise tables or per-plant commissioning disclosures for the mixed-producer bucket.
3. The Rajya Sabha 2026 update reconfirms that national EAF capacity stands at ~44 Mt, capturing EAF capacity embedded within mixed-producer and secondary sectors.
4. The official Mode A model correctly treats existing capacity as an aggregate (200.333 Mt) without inventing a route split.
5. **H2 pilots are NOT fleet capacity (Phase 25F).** The MoS/MNRE green-hydrogen
   steel pilot scheme (7 pilots: 2 Scheme A 100% H2 DRI, 2 Scheme B H2 BF
   injection, 3 Scheme C partial shaft substitution; Rs 455 crore till
   FY2029-30) is at pilot scale and H2 green steel is NOT yet commercially
   viable in India (PIB PRID 2113589). Pilot capacity is excluded from the
   existing fleet register and from national aggregates (guardrail-tested).
