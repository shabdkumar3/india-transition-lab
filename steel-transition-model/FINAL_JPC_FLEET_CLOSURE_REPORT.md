# FINAL JPC FLEET CLOSURE REPORT
## India Steel Transition Model — Phase 24A Route-Level Fleet Closure
**Date:** 2026-08-16

---

## 1. Executive Summary

Phase 24A recovered the official JPC-sourced route-level fleet statistics from
the stored Ministry of Steel Annual Report 2025-26 extract
(`data/external/extracted/mos_ar_2025_26.txt`):

* **Annexure IV** (p.182, Source: JPC) — capacity AND production by producer
  and route-group (OTHER BOF / OTHER EAF / OTHER IF), grand total
  **200,333 kt** capacity.
* **Annexure V** (p.183, Source: JPC) — production by route (Oxygen Route /
  Electric Arc Furnace / Electric Induction Furnace), grand total
  **152,180 kt** production.

The two tables are internally consistent: the producer rows of Annexure IV
reconstruct **exactly** to the Annexure V route totals and the national
grand totals. The FY2023-24 OTHER-IF row (**68,797 kt = 68.8 Mt**) matches the
previously frozen IF aggregate — a strong internal verification.

### Closure status (scientific, per the Phase 24A interpretation rule)

| Level | Status |
|---|---|
| Route-level national **production** (BOF/EAF/IF) | **CLOSED / SOURCE-BACKED** |
| Route-level national **capacity** (identifiable + IF full route) | **SUBSTANTIALLY CLOSED** |
| Plant-level **route allocation** | **PARTIALLY CLOSED** (mixed-producer sub-gap) |
| Plant-level **commissioning vintages** | **PARTIALLY CLOSED / SOURCE-LIMITED** |

National route-aggregate closure is **NOT** claimed as full asset-vintage
closure: JPC's capacity tables carry no commissioning years, and the
TSL/JSW/JSPL producer rows carry no internal route split.

---

## 2. Verified Source Evidence

| Item | Value | Source | Page | Table |
|---|---|---|---|---|
| National crude capacity FY2024-25 | 200,333 kt = 200.333 Mt | MoS AR 2025-26 Annexure IV (Source: JPC) | 182 | Annexure IV grand total |
| National crude production FY2024-25 | 152,180 kt = 152.180 Mt | MoS AR 2025-26 Annexure V (Source: JPC) | 183 | Annexure V grand total |
| BOF production | 62.488 Mt (41.1%) | MoS AR 2025-26 Annexure V / Ch.3 §3.2.3 | 183 / 15-16 | Annexure V |
| EAF production | 31.612 Mt (20.8%) | MoS AR 2025-26 Annexure V | 183 | Annexure V |
| IF production | 58.080 Mt (38.2%) | MoS AR 2025-26 Annexure V | 183 | Annexure V (ELECTRIC INDUCTION FURNACE row) |
| FY2023-24 OTHER-IF capacity row | 68,797 kt = 68.8 Mt | MoS AR 2025-26 Annexure IV (Source: JPC) | 182 | OTHER IF row — matches Phase-20 frozen IF aggregate |

The extract line layout was verified directly during Phase 24A (Annexure V
route rows, e.g. `ELECTRIC INDUCTION 35,211 40,201 51,081 58,080 47,005` with
the label continuation `FURNACE` on the next line).

---

## 3. Producer-Level Capacity Register (Annexure IV, Source: JPC)

| Producer row | Capacity (Mt) | Production (Mt) | Note |
|---|---|---|---|
| SAIL | 20.632 | — | Public sector, BF-BOF |
| RINL | 7.300 | — | Public sector, BF-BOF |
| NMDC (Steel) | 3.000 | — | Public sector, BF-BOF (from Sep-2023) |
| TSL Group | 21.581 | — | Route split NOT tabulated |
| AM/NS (Essar) | 9.600 | 7.103 | NG-DRI-EAF |
| JSPL | 9.600 | 6.748 | Route split NOT tabulated |
| JSW Group | 34.200 | 26.530 | Route split NOT tabulated |
| OTHER BOF | 3.177 | — | Other producers, BOF |
| OTHER EAF | 9.323 | — | Other producers, EAF |
| OTHER IF | 81.920 | 58.080 | Full IF route (1,032 units FY23-24 context) |
| **TOTAL** | **200.333** | **152.180** | **Reconciles exactly** |

---

## 4. Route-Level Capacity Closure (FY2024-25)

| Route | Identifiable capacity (Mt) | Basis | Status |
|---|---|---|---|
| BF-BOF | 34.109 | SAIL 20.632 + RINL 7.300 + NMDC 3.000 + OTHER BOF 3.177 | FROZEN_EXTERNAL (excludes BOF share of mixed producers) |
| NG-DRI-EAF | 9.600 | AM/NS row only | FROZEN_EXTERNAL |
| EAF-OTHER | 9.323 | OTHER EAF row | FROZEN_EXTERNAL (feedstock split untabulated) |
| Coal-DRI-EAF | 0.0 | subset of EAF-OTHER | EXTERNAL_PENDING / DEFERRED |
| Coal-DRI-IF | 81.920 | OTHER IF row = full IF route | FROZEN_EXTERNAL (CLOSED) |
| Scrap-EAF | 0.0 | subset of EAF-OTHER | EXTERNAL_PENDING |
| H2-DRI-EAF | 0.0 | no commercial plant FY2024-25 | FROZEN_EXTERNAL |
| Mixed producers | 65.381 | TSL 21.581 + JSW 34.200 + JSPL 9.600 | FROZEN_EXTERNAL producer-level; route split SUB-GAP |

**Reconciliation check (exact):**
`34.109 + 9.600 + 9.323 + 81.920 + 65.381 = 200.333 Mt` ✓

**Production check (exact):**
`62.488 + 31.612 + 58.080 = 152.180 Mt` ✓

The Phase-20 reconciliation gap (105.954 Mt) is **RESOLVED at producer level**:
the JPC Annexure IV producer rows account for the full 200.333 Mt. The
remaining route-level sub-gap is the **mixed-producer internal route split
(65.381 Mt)** plus the **EAF feedstock split** — both explicitly NOT allocated
by assumption.

---

## 5. Interpretation — What Is and Is Not Closed

**CLOSED (FROZEN_EXTERNAL, Source: JPC via MoS AR 2025-26):**
* Route-level national production split (BOF 62.488 / EAF 31.612 / IF 58.080 Mt).
* National capacity grand total (200.333 Mt) and production grand total (152.180 Mt).
* IF route capacity (81.920 Mt) — the full IF fleet is a single JPC row.
* Identifiable BOF capacity (34.109 Mt) and identifiable EAF capacity
  (18.923 Mt = AM/NS 9.600 + OTHER EAF 9.323).
* Producer-level accounting of the full 200.333 Mt (zero producer-level gap).

**NOT closed (documented gaps, no fabrication):**
* TSL/JSW/JSPL internal BOF-vs-EAF route split (65.381 Mt) — JPC publishes
  these as single producer rows.
* EAF feedstock split (NG-DRI vs Coal-DRI vs scrap within 18.923 Mt) —
  Annexure IV does not split EAF by feedstock.
* Plant-level commissioning vintages — JPC capacity tables carry no
  commissioning years (separate evidence required).
* State-wise capacity split — JPC state tables (pp.42/65/67/73/75) remain
  subscription-gated.

---

## 6. Files and Artifacts

| Artifact | Path |
|---|---|
| Machine-readable route capacity | `data/external/assets/JPC_ROUTE_CAPACITY_2024_25.csv` |
| Machine-readable state coverage | `data/external/assets/JPC_STATE_CAPACITY_2024_25.csv` |
| Fleet register (JPC closure block) | `data/external/assets/india_steel_fleet_register.yaml` (`jpc_route_capacity_fy2024_25`) |
| Fleet register CSV | `data/external/assets/india_steel_fleet_register.csv` |
| Parameter closure matrix | `FINAL_PARAMETER_CLOSURE_MATRIX.csv` / `.json` |
| Completeness matrix | `data/completeness/PARAMETER_COMPLETENESS_MATRIX.csv` / `.json` |
| Primary source extract | `data/external/extracted/mos_ar_2025_26.txt` (pp.182-183) |

**Model integration:** official `configs/optimization/baseline.yaml` is
untouched; official Mode A baseline remains **506,663.08615429624 M USD**
(invariant, re-verified in Phase 24A). No route-level capacity was force-fed
into the official model — the EAF feedstock split and mixed-producer route
split remain gaps, so `existing_capacity_per_route_mt` stays 0.0 (no silent
conversion of the sub-gap to zeros at route level).
