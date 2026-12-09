# DIFFERENCE ATTRIBUTION (STEP 14)

Every MATERIAL_DIFFERENCE row in the benchmark comparison must be attributed
to a driver with evidence and a confidence level. Causality is **never**
claimed from simultaneous movement alone: an attribution without evidence is
rejected (enforced in `src/steel_model/benchmark/attribution.py`).

Machine-readable output: `data/benchmark/attribution.csv` (60 rows).

---

## 1. Driver vocabulary

`demand_path`, `technology_economics`, `existing_assets`, `resource_intensities`,
`scrap_accounting`, `deployment_constraints`, `learning`, `m1`,
`optimization_formulation`, `scenario_assumptions`, `data_completeness`.

Confidence levels: HIGH / MEDIUM / LOW. HIGH requires a reproducible
counterfactual or a direct file reference; MEDIUM requires a documented
mechanism; LOW is a hypothesis and is flagged as such.

---

## 2. The dominant mechanism (read this first)

The control model corners on **100% Scrap-EAF** because the **Scrap-EAF scrap
intensity is null** (`EXTERNAL_PENDING`). Removing the physical scrap input
(~1.08 t scrap / t steel × ~250 USD/t) removes the dominant variable-cost
term for the route that consumes scrap, so the LP picks the cheapest
new-build route and fills all demand with it. This single gap drives the
technology-mix, scrap-share and CO2 differences simultaneously.

**Evidence (reproducible counterfactual):** `configs/optimization/diagnostic_scrap_intensity.yaml`
injects a physical Scrap-EAF scrap intensity of 1.08 t/t (provenance
`EXPLICIT_DIAGNOSTIC_OVERRIDE`). The 2070 mix flips to 100% BF-BOF and the
objective rises to 1,377,757 M USD. The flip is the documented
counterfactual from STEP13_SCIENTIFIC_SANITY_AUDIT.md §1.

---

## 3. Attribution table (evidence-backed drivers)

| Metric | Year | Scenario | Driver | Confidence | Evidence |
|---|---|---|---|---|---|
| technology_share (all routes) | 2070 | CPS | scrap_accounting | HIGH | null Scrap-EAF scrap intensity removes the ~250 USD/t × ~1.08 t/t scrap cost term; flip reproduced via diagnostic_scrap_intensity.yaml |
| technology_share (Scrap-EAF) | 2070 | NZS | scrap_accounting | HIGH | STEP13 audit §1 counterfactual flip to 100% BF-BOF at 1.08 t/t |
| technology_share (Scrap-EAF) | 2070 | NZS | existing_assets | MEDIUM | route-level existing capacity unresolved; free fleet replacement removes incumbent sunk-cost advantage (STEP13 audit §3) |
| technology_share (H2-DRI-EAF=0) | 2070 | CPS/NZS | technology_economics | HIGH | H2-DRI-EAF full-plant economics EXTERNAL_PENDING; M1 deferred (b_elec absent); route not represented |
| technology_share (BF-BOF=0) | 2070 | NZS | technology_economics | HIGH | no CCUS representation; Vol.4 NZS BF-BOF share assumes CCUS (prose p.66) |
| scrap_share_production | 2050/2070 | CPS/NZS | scrap_accounting | HIGH | Mode A has no physical scrap-availability constraint; RES_scrap = 0 because Scrap-EAF scrap intensity is null (STEP13 audit §2) |
| scrap_share_production | 2050 | NZS | optimization_formulation | MEDIUM | linear cost-minimization without an emissions/availability constraint corners on cheapest new-build route (STEP13 audit §1) |
| co2_intensity | 2050/2070 | CPS/NZS | scrap_accounting | HIGH | cornered all-Scrap-EAF mix (0.05 tCO2/t) follows from the missing scrap cost term; with physical intensity the mix flips to BF-BOF (~2.54 tCO2/t) |
| co2_total | 2050 | NZS | scrap_accounting | HIGH | same mechanism as co2_intensity; arithmetic on a degenerate mix (STEP13 audit §8) |
| final_energy_steel | 2025/2070 | CPS/NZS | data_completeness | MEDIUM | model tracks only enabled-route SEC (Scrap-EAF 1.4 GJ/t); Vol.4 boundary includes captive power and all routes (p.66-67) |

Rows that map to no pre-built driver are reported as
`unattributed` with `confidence = None` and an explicit "attribution
deferred" note — an unattributed difference is a finding, never a guess.

---

## 4. What is NOT attributed (and why)

- **H2 = 0 vs Vol.4 H2 (NOT_COMPARABLE):** the comparison is void by
  definition (route not represented). No driver needed; no causality claim
  is made about H2 economics.
- **NZS BF-BOF with CCS (NOT_COMPARABLE):** void by CCUS boundary.
- **Coal / final-energy / electricity (NOT_COMPARABLE / UNRESOLVED):** void
  by boundary or by missing model quantities.
- **Investment contradiction (CPS 3.4 vs 4.5 T):** this is a Vol.4-internal
  inconsistency recorded in the register, not a model difference.

---

## 5. Ablation (per-layer contributions)

Because the control mix is a corner and the +scrap layer is vacuous (the
Scrap-EAF scrap intensity is null, so the Mode-B scrap availability
constraint never binds), the ablation chain cannot be decomposed numerically
beyond the first jump:

| Layer | Objective (M USD) | 2070 mix | Delta from previous | Interpretation |
|---|---|---|---|---|
| control | 506,663.09 | 100% Scrap-EAF | — | base corner |
| + scrap (Mode B) | 506,663.09 | 100% Scrap-EAF | 0.00 | vacuous: scrap intensity null ⇒ constraint not binding |
| + deployment | infeasible | — | n/a | no route-level existing capacity under construction lead times |
| + learning | deferred | — | n/a | steel-route learning rates EXTERNAL_PENDING |

The **+scrap → +deployment → +learning** steps require data that the project
has explicitly refused to fabricate: a sourced Scrap-EAF scrap intensity
(Step 13), route-level existing capacity (Step 14 §6), and steel learning
rates (Step 14 §8). Until those exist, per-layer cost deltas are not
scientifically reportable.

## 6. Rule

**No silent reconciliation.** A difference is either (a) MATCH/CLOSE after
harmonization, or (b) attributed with evidence and confidence, or (c)
declared NOT_COMPARABLE / UNRESOLVED with the reason. There is no path that
silently changes model or Vol.4 numbers to make them agree.