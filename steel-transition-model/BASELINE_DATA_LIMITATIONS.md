# BASELINE DATA LIMITATIONS (Step 8)

**Document:** BASELINE_DATA_LIMITATIONS.md
**Run label:** `Baseline MILP — economics-available route subset`

This document states, explicitly and unambiguously, the data
availability limitations of the current baseline control model. It
exists so that zero values in the results are never misread as
optimization conclusions.

---

## 1. Frozen full-plant economics: only three routes

Only **BF-BOF**, **NG-DRI-EAF** and **Scrap-EAF** have frozen full-plant
economics in this baseline (IEA Iron & Steel Technology Roadmap 2020,
annualised CAPEX cross-section, registry §6). They are the only routes
represented in the optimization.

## 2. External-pending routes

**Coal-DRI-EAF**, **Coal-DRI-IF** and **H2-DRI-EAF** remain
`EXTERNAL_PENDING` for full-plant economics. Their production is **zero
only because they are not economically parameterized** — this is a data
availability limitation, NOT an optimization conclusion. In particular:

- `H2_DRI_EAF = 0` must never be presented as "H2-DRI is economically
  unattractive". It must be presented as: *H2-DRI-EAF is not represented
  in the current baseline optimization because full-plant economics
  remain EXTERNAL_PENDING.*
- The same applies to Coal-DRI-EAF and Coal-DRI-IF. No silent
  substitution of NG-DRI economics for Coal-DRI or H2-DRI was made.
- H2 demand is still calculated physically wherever a route has an H2
  intensity (registry), but the H2-DRI route itself stays disabled.

## 3. Technology-wise existing capacity is unavailable

Technology-wise existing capacity remains EXTERNAL_PENDING. The baseline
does **not** invent a route split and does **not** derive capacity from
production/PLF (no `capacity = production / 0.80`).

## 4. Aggregate capacity context only

The source-backed aggregate 2024-25 capacity context is **200.333 Mt**
(MoS Annual Report 2025-26). This is **contextual**, not a route-level
split. It does not mean the model reproduces India's actual 2024
route-specific stock.

## 5. Per-route existing capacity is zero ONLY as a temporary representation

Because technology-wise capacity is unavailable, route-level existing
capacity is set to **zero** purely as a temporary model representation,
labelled `BASELINE DATA LIMITATION — technology-wise existing capacity
unavailable`. The optimizer therefore sizes all capacity as new builds.
This means the current baseline does **not** reproduce existing-vintage
transition dynamics. The optimizer must not be read as implying India
had zero existing BF/DRI/EAF capacity in 2024.

## 6. Availability is proposal-level

The 0.85–0.90 availability values on the technology cards are
PROJECT_PROPOSAL / temporary sensitivity values, **not** Vol. 4 facts.
This control run explicitly permits proposal-level parameters (same
status as the 0.08 discount rate), so availability = 0.90 per enabled
route is used and the run is labelled PROPOSAL-PARAMETERIZED. These
values are **not** the 80% PLF investment-sizing parameter (Vol. 4
p.108), which is not applied in the baseline.

## 7. Discount rate is proposal-level

The 8% discount rate is a PROJECT_PROPOSAL default, kept configurable,
with `discount_rate_provenance = PROJECT_PROPOSAL`. It is **not**
claimed to be the NITI/TIMES disclosed social discount rate.

## 8. This is a CONTROL MODEL

This baseline is a **control model**, not the final enriched model.
M1, endogenous learning, dynamic scrap, deployment dynamics, uncertainty
simulation and spatial modelling are all DISABLED (Step 8 hard stop).
The all-Scrap-EAF production mix observed in the run is a control-run
artefact of the frozen economics plus Scrap-EAF's EXTERNAL_PENDING scrap
intensity (entered as 0 cost); it is not a policy conclusion.

---

## Where these limitations are surfaced in the model

- `BaselineMILPResult.technology_status[route]` →
  `{technology_enabled, reason_disabled}` for all six routes.
- `BaselineMILPResult.existing_capacity_data_available = false`,
  `aggregate_capacity_context_mt = 200.333`,
  `technology_capacity_data = "unavailable"`.
- `BaselineMILPResult.data_limitations` — explicit list (mirrors §1–§8).
- `BaselineMILPResult.interpretation` — mandatory framing rules for
  disabled routes and existing-capacity zeros.
- `configs/optimization/baseline.yaml` — every numeric constant with its
  provenance annotation.
