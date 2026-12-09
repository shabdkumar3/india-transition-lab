# FINAL FLEET COVERAGE REPORT
## India Steel Transition Model — Phase 24A National Fleet Coverage
**Date:** 2026-08-16

---

## 1. Purpose

Quantify how much of the 2024 Indian crude-steel fleet is scientifically
covered after Phase 24A, and how much remains explicitly uncovered — without
fabricating route splits or vintages. This report complements
`FINAL_JPC_FLEET_CLOSURE_REPORT.md` by expressing the closure as coverage
fractions.

---

## 2. National Context

| Metric | Value | Source | Provenance |
|---|---|---|---|
| National crude capacity FY2024-25 | 200.333 Mt | MoS AR 2025-26 Annexure IV (Source: JPC) | FROZEN_EXTERNAL |
| National crude production FY2024-25 | 152.180 Mt | MoS AR 2025-26 Annexure V (Source: JPC) | FROZEN_EXTERNAL |

---

## 3. Coverage by Level of Detail

### 3.1 Producer-level coverage — **100% (CLOSED)**

The JPC Annexure IV producer rows account for the full national total:

| Producer/group | Capacity (Mt) |
|---|---|
| SAIL | 20.632 |
| RINL | 7.300 |
| NMDC (Steel) | 3.000 |
| TSL Group | 21.581 |
| AM/NS (Essar) | 9.600 |
| JSPL | 9.600 |
| JSW Group | 34.200 |
| OTHER BOF | 3.177 |
| OTHER EAF | 9.323 |
| OTHER IF | 81.920 |
| **Sum** | **200.333 Mt = 100% of national capacity** |

Producer-level gap: **0.000 Mt** (reconciliation exact).

### 3.2 Route-level capacity coverage — **67.4% identifiable, 32.6% producer-only**

| Route | Identifiable capacity (Mt) | Coverage basis |
|---|---|---|
| BF-BOF | 34.109 | SAIL+RINL+NMDC+OTHER BOF |
| Coal-DRI-IF | 81.920 | OTHER IF row (full IF fleet) |
| NG-DRI-EAF | 9.600 | AM/NS row |
| EAF-OTHER | 9.323 | OTHER EAF row (feedstock split untabulated) |
| Mixed producers | 65.381 | producer-level ONLY (route split untabulated) |
| **Identified total** | **134.952 Mt = 67.4%** | fully route-allocated |
| **Producer-only residual** | **65.381 Mt = 32.6%** | TSL/JSW/JSPL internal route split = SUB-GAP |

Route-level gap: **65.381 Mt** (32.6% of national capacity), documented as a
route-allocation sub-gap — never allocated by assumption.

### 3.3 Feedstock-level coverage (within EAF) — **not obtainable**

EAF identifiable capacity (18.923 Mt) is NOT split by feedstock
(NG-DRI vs Coal-DRI vs scrap) by JPC Annexure IV:

| Sub-route | Identifiable capacity (Mt) | Status |
|---|---|---|
| NG-DRI-EAF | 9.600 (AM/NS) | CLOSED at producer level |
| Coal-DRI-EAF | 0.0 (subset of OTHER EAF 9.323) | DEFERRED — no charge ratio |
| Scrap-EAF | 0.0 (subset of OTHER EAF 9.323) | EXTERNAL_PENDING — feedstock split untabulated |

### 3.4 Vintage (commissioning year) coverage — **source-limited**

JPC capacity tables carry **no commissioning years**. Plant-level vintages
remain **PARTIALLY CLOSED / SOURCE-LIMITED**: the fleet register holds
FROZEN_EXTERNAL vintages only for the major integrated plants where official
sources confirm them (SAIL BSP 1959 / RSP 1959 / DSP 1962 / BSL 1972 / ISP
1919, RINL VSP 1992, Tata Kalinganagar 2015, NMDC Nagarnar 2023); all other
units are NULL + EXTERNAL_PENDING.

---

## 4. Reconciliation Gap Resolution

The Phase-20 reconciliation gap of **105.954 Mt** (= 200.33 − 94.376 known
company capacity) is **RESOLVED at producer level** by the JPC Annexure IV
producer rows, which account for the full 200.333 Mt.

Two sub-gaps remain, both explicitly documented and NOT force-allocated:

1. **Mixed-producer route split — 65.381 Mt** (32.6%): TSL 21.581 + JSW 34.200
   + JSPL 9.600 are single JPC producer rows without internal BOF/EAF split.
2. **EAF feedstock split**: within the 18.923 Mt identifiable EAF capacity.

---

## 5. Coverage Fractions Summary

| Dimension | Covered | Uncovered | Coverage fraction |
|---|---|---|---|
| Producer-level capacity | 200.333 Mt | 0.000 Mt | **100%** |
| Route-level capacity | 134.952 Mt | 65.381 Mt | **67.4%** |
| EAF feedstock split | 9.600 Mt (AM/NS only) | 9.323 Mt (OTHER EAF) + mixed-producer EAF share | **partial — GAP** |
| Commissioning vintages | major integrated plants only | all other units | **partial — GAP** |
| State-wise capacity | 0 | 200.333 Mt | **0% — GATED (JPC subscription)** |

---

## 6. Model Treatment (invariance preserved)

* Official `configs/optimization/baseline.yaml` untouched; official Mode A =
  **506,663.08615429624 M USD** (invariant, re-verified).
* No route-level JPC capacity is force-fed into the official model: the
  mixed-producer route split (65.381 Mt) and EAF feedstock split remain
  documented gaps, so `existing_capacity_per_route_mt` stays 0.0 for all
  enabled routes — no silent conversion of uncovered capacity to zero at
  route level, and no assumption-based allocation.
* Candidate/phase configs remain separately named (`baseline_data_closed*.yaml`)
  and never overwrite the official baseline.
