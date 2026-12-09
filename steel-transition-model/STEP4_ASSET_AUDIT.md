# Step 4 Asset Audit Report

This document delivers the scientific audit of the existing Indian steel asset registry, distinguishing source-backed facts from derived metrics, external data gaps, and project proposals.

---

## 1. Summary of Asset Audit Findings

| Category | Source Reality in Vol. 4 | Classification | Audit Resolution & Action |
| :--- | :--- | :--- | :--- |
| **2024 Crude Steel Production** | **144.29 Mt** (p. 64) | `[V4]` | **Verified**: Stated in Vol. 4 p. 64 & Table E1. |
| **2023-24 Technology Production** | **Yes** (p. 43 Fig 2.7) | `[V4]` | **Verified**: Production breakdown (BF-BOF 61.61 Mt, Coal-DRI 41.8 Mt, Gas-DRI 9.8 Mt, IF 51.1 Mt, EAF 31.6 Mt, Scrap 33.36 Mt). |
| **2024 Installed Crude Capacity** | **Not Disclosed** | `[EXTERNAL_PENDING]` | **Data Gap**: Vol. 4 reports production, not installed capacity breakdown. |
| **80% PLF Capacity Derivation** | **Invalid Derivation** | `[UNSUPPORTED]` | **Prohibited**: Calculating $Capacity = Production / 0.80$ is prohibited. |
| **Plant-Level Asset Register** | **Absent** | `[UNKNOWN]` | **Data Gap**: No plant-level register exists in Vol. 4. |
| **Vintage Cohorts & Lifetimes** | **Absent** | `[PROJECT PROPOSAL]` | **Mode B Only**: Representative cohorts (2005–2022) & lifetimes (20–30y) are explicit proposals for Mode B sensitivity. |

---

## 2. Detailed Audit Breakdown

### 2.1 Production $\neq$ Existing Capacity
- **Source Fact**: Vol. 4 Figure 2.7 (p. 43) provides technology-wise **crude steel production**:
  - Basic Oxygen Furnace (BOF): $61.61$ Mt (plus hot metal for total BOF of $62.68$ Mt).
  - Coal-based DRI: $41.80$ Mt.
  - Gas-based DRI: $9.80$ Mt.
  - Induction Furnace (IF): $51.10$ Mt.
  - Electric Arc Furnace (EAF): $31.60$ Mt.
  - Scrap Utilization: $33.36$ Mt.
  - Total Production: **$144.29$ Mt**.
- **Audit Correction**: The previous calculation $Capacity = Production / 0.80 = 179.5$ Mt conflated production data with capacity data. In this audit:
  - `ProductionRecord` and `CapacityRecord` are established as strictly separate data structures.
  - Production data is **never** permitted to automatically populate capacity records.
  - The derivation $Capacity = Production / 0.80$ is classified as `[UNSUPPORTED]` and removed.

### 2.2 National Installed Capacity Status
- **Source Fact**: Vol. 4 p. 41 cites the National Steel Policy (NSP) 2017 target of **$300$ Mt steelmaking capacity** and $255$ Mt production by 2030-31.
- **External Baseline**: Ministry of Steel (MoS) reported total installed crude steel capacity of approximately **$179.5$ Mt** in 2023-24. However, the technology-wise capacity split is **unreleased** in Vol. 4.
- **Mode A Policy**: In Mode A, total existing capacity is tracked at the aggregate national level, while technology-wise capacity splits without direct `[V4]` documentation are labeled `[UNKNOWN]` / `[EXTERNAL_PENDING]`.

### 2.3 Vintage Cohorts and Technical Lifetimes
- **Source Fact**: Vol. 4 contains no plant-level commissioning dates, vintage distributions, or technical lifetimes.
- **Mode B Policy**: To enable dynamic cohort retirement equations in Mode B:
  - Representative vintage cohorts (2000–2009, 2010–2014, 2015–2019, 2020–2024) and technical lifetimes (BF-BOF 30y, DRI-EAF 25y, Coal-DRI-IF 20y) are introduced as **`[PROJECT PROPOSAL - REPRESENTATIVE COHORTS]`**.
  - All surviving capacity outputs carry scenario provenance (e.g. "Surviving capacity under assumed Mode B vintage/lifetime scenario").

---

## 3. Operational Mode Separation

### 3.1 Mode A: Source-Backed Benchmark Assessment Mode
- Consumes raw `[V4]` production boundaries ($144.29$ Mt in 2024).
- Operates on total reported national capacity without fabricating unverified technology-wise capacity splits.
- Does not invoke unverified vintage cohort assumptions.

### 3.2 Mode B: Enriched Physical-Feasibility & Sensitivity Mode
- Employs representative vintage cohorts and technical lifetime probability distributions.
- Solves dynamic surviving capacity curves:
  \[
  SurvivingCapacity(i, t) = \sum_{v \le 2024} ExistingCapacity(i, v) \cdot Survival(v, t)
  \]
- Enforces strict separation between surviving existing capacity and new capacity additions ($NCAP_{i,t}$).
