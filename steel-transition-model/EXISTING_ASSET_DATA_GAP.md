# Existing Steel Asset Data Gap Report

This document presents the scientific data audit for existing Indian steel sector production capacity, plant-level registries, commissioning vintages, and technical asset lifetimes.

---

## 1. Data Availability & Audit Matrix

| Parameter / Asset Data | Availability in Vol. 4 | Available in Public Sources | Provenance Classification | Action in Model |
| :--- | :--- | :--- | :--- | :--- |
| **Total 2024 Crude Steel Production** | **144.29 Mt** (Vol. 4 p. 64) | Yes (152 Mt FY25, MoS) | `[V4]` | Baseline starting production benchmark |
| **2023-24 Technology Production Breakdown** | **Yes** (Vol. 4 p. 43 Fig 2.7) | Yes (MoS 2024) | `[V4]` | Production data only: BF-BOF 61.61 Mt, Coal-DRI 41.8 Mt, Gas-DRI 9.8 Mt, IF 51.1 Mt, EAF 31.6 Mt, Scrap 33.36 Mt |
| **2024 Technology Capacity Breakdown** | **No** (Production only) | Partial (MoS/JPC total ~179.5 Mt) | `[EXTERNAL_PENDING]` | Kept as UNKNOWN in Mode A; proposal cohorts in Mode B |
| **80% PLF Capacity Derivation** | **Invalid Derivation** | N/A | `[UNSUPPORTED]` | Prohibited; production cannot populate capacity |
| **Plant-Level Asset Register** | **No** | Partial (Individual company reports) | `[UNKNOWN]` / `[EXTERNAL_PENDING]` | Plant-level entries set to UNKNOWN; uses representative cohorts in Mode B |
| **Plant Commissioning Years / Vintages** | **No** | Partial (Top producers only) | `[PROJECT PROPOSAL - REPRESENTATIVE COHORTS]` | Vintage cohorts (2000–2009, 2010–2014, 2015–2019, 2020–2024) in Mode B |
| **Technical Asset Lifetimes** | **No** | Literature (BF-BOF 30y, DRI-EAF 25y, IF 20y) | `[PROJECT PROPOSAL]` | Default route-level technical lifetimes in Mode B |

---

## 2. Detailed Sourcing Analysis

### 2.1 Vol. 4 Reported Data (`[V4]`)
- **Crude Steel Production (2023-24)**: Vol. 4 Figure 2.7 (p. 43) provides technology-wise crude steel production breakdown:
  - Basic Oxygen Furnace (BOF): **$61.61$ Mt** (plus hot metal for total BOF of $62.68$ Mt).
  - Direct Reduced Iron - Induction Furnace (Coal-DRI-IF): **$51.10$ Mt**.
  - Direct Reduced Iron - Electric Arc Furnace (DRI-EAF): **$31.60$ Mt** (comprising Coal-DRI and Gas-DRI).
  - Scrap-based EAF/IF: **$33.36$ Mt**.
- **National Target**: Vol. 4 p. 41 cites National Steel Policy (NSP) 2017 target of **300 Mt capacity** and 255 Mt production by 2030-31.

### 2.2 Production vs Capacity Separation
- Vol. 4 discloses **production** numbers, NOT capacity numbers.
- Calculating $Capacity = Production / 0.80$ is an unsupported derivation and is strictly prohibited in model code.
- `ProductionRecord` and `CapacityRecord` are maintained as completely separate data structures.

---

## 3. Representative Vintage Cohort Strategy (Mode B Only)
To model capacity persistence ($ExistingCapacity(i, v)$) and retirement ($SurvivingCapacity(i, t)$) without inventing fake plant records, Mode B uses **Representative Vintage Cohorts**:

### 3.1 Vintage Breakdown (`[PROJECT PROPOSAL - REPRESENTATIVE VINTAGE COHORTS]`)
- **Cohort 1 (Legacy 2000–2009)**: Older operational plants commissioned prior to 2010.
- **Cohort 2 (Expansion 2010–2014)**: Capacity added during National Steel Policy 2005 expansion.
- **Cohort 3 (Modernization 2015–2019)**: Capacity added under NSP 2017 early phase.
- **Cohort 4 (Recent 2020–2024)**: Recently commissioned capacity.

### 3.2 Technical Lifetime Assumptions (`[PROJECT PROPOSAL]`)
- **BF-BOF**: $30$ years technical lifetime.
- **Coal-DRI-EAF / NG-DRI-EAF**: $25$ years technical lifetime.
- **Coal-DRI-IF**: $20$ years technical lifetime.
- **Scrap-EAF**: $25$ years technical lifetime.

---

## 4. Conceptual Separation of Existing vs. New Capacity
In accordance with official TIMES modeling conventions:
- $CAP_{i, 0}^{\text{existing}}$ represents installed capacity operating at base year 2024.
- $SurvivingCapacity(i, t) = \sum_{v \le 2024} ExistingCapacity(i, v) \cdot Survival(v, t)$ declines over time as assets reach the end of their technical lifetime.
- New capacity additions ($NCAP_{i, t}$ for $t > 2024$) represent investment decisions in new processes and are tracked separately. Existing capacity cannot be retroactively expanded through $NCAP$.
