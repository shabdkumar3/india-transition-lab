# STEP 13 — SCIENTIFIC SANITY AUDIT

**Model:** India Steel Transition Model (NITI Aayog Vol.4-preserving framework)
**Audit target:** Step 13 Uncertainty/Sensitivity outputs, in particular the 100% Scrap-EAF 2050 result
**Audit date:** 2026-08-13
**Status:** AUDIT COMPLETE — **the 100% Scrap-EAF result is NOT scientifically interpretable.**
**Remediation:** COMPLETE on 2026-08-13 — see STEP13_REMEDIATION_REPORT.md. Classifications in §8 are UNCHANGED; the remediation makes the data gating provenance-visible but does not manufacture new physics.
**Hard stops observed:** No parameters invented, Vol.4 untouched, M1 untouched, Step 14 NOT started.

---

## 0.1 Remediation status (added 2026-08-13)

| Audit finding | Remediation | Status |
|---|---|---|
| 0.1 — five Step 13 docs missing | Recreated from actual code/data (UNCERTAINTY_MODEL_SPEC / UNCERTAINTY_DATA_REGISTER / UNCERTAINTY_VALIDATION / ROBUSTNESS_ANALYSIS / STEP13_COMPLETION_REPORT) | RESOLVED |
| 1 — Scrap-EAF scrap intensity NULL | Provenance gate surfaces it as `pending_allowance`; diagnostic override config (`diagnostic_scrap_intensity.yaml`, 1.08 t/t, EXPLICIT_DIAGNOSTIC_OVERRIDE) makes the flip reproducible from config, not in-memory | ADDRESSED (data gap remains) |
| 2 — no scrap availability constraint in Mode A | Documented as a hard limitation in data_limitations; dynamic scrap remains a Mode B gate | ADDRESSED (documentation only) |
| 3 — free fleet replacement | Surfaced as `existing_route_capacity_available=False` / `route_transition_interpretability=False`; Task-5 wording in interpretation | ADDRESSED (data gap remains) |
| 4 — missing route economics | Surfaced as `technology_space_completeness=INCOMPLETE` | ADDRESSED (data gap remains) |
| 6.1 — EXTERNAL_PENDING working values leak into the cost basis silently | RESOLVED by provenance gate: every intensity passes `resolve_intensity`; EXTERNAL_PENDING/UNKNOWN require an explicit allowance or override or the load FAILS. The registry docstring was corrected to state eligibility is enforced at the optimization layer. | RESOLVED |
| 7 — invariant mix misread as robustness | Robustness_analysis.md + data_completeness in every metrics payload; "invariant ≠ robust" is now explicit | RESOLVED |

---

## 0. Repository state reconciliation (context vs actual)

| Check | Expected | Actual |
|---|---|---|
| `python -m pytest -q` | 254 passing | **254 passed** |
| `import steel_model` | OK | OK |
| Baseline objective (BASE) | 506,663.0862 M USD | 506,663.0862 M USD (verified, matches closed-form all-Scrap-EAF) |
| Step 13 docs | 5 artifacts (UNCERTAINTY_MODEL_SPEC.md, UNCERTAINTY_DATA_REGISTER.md, UNCERTAINTY_VALIDATION.md, ROBUSTNESS_ANALYSIS.md, STEP13_COMPLETION_REPORT.md) | **MISSING.** CHANGELOG claims they were created in "the artifacts directory"; no `artifacts/` directory and no such files exist. Only `uncertainty_registry.yaml`, `sensitivity.py`, tests, and `data/sensitivity/*` outputs are present. |
| Mode A / Mode B | dynamic scrap gated OFF in Mode A | Confirmed (`baseline.yaml` → `dynamic_scrap.enabled: false`) |
| M1 | DEFERRED, no synthetic leakage | Confirmed (`b_elec.base_value = null`, `m1_enabled = False`) |
| Route economics subset | BF-BOF / NG-DRI-EAF / Scrap-EAF only | Confirmed |

**Finding 0.1 (documentation):** The five Step 13 documentation artifacts referenced by CHANGELOG.md do not exist in the repository. This audit document is the first Step 13 audit artifact.

---

## 1. ROUTE ECONOMICS AUDIT — why Scrap-EAF wins

Effective cost per tonne produced (CAP charged at `ACT/availability` = demand/0.90 at optimum, since all CAPEX is positive):

| Component (USD/t) | BF-BOF | NG-DRI-EAF | Scrap-EAF |
|---|---|---|---|
| CAPEX/0.90 (ann. 46/73/95) | 81.11 | 105.56 | 51.11 |
| FOM | 68.00 | 87.00 | 43.00 |
| VOM | 0.00 | 0.00 | 0.00 |
| iron ore @ 80 | 116.00 | 112.00 | 0.00 (null) |
| scrap @ 250 | 37.50 | 50.00 | **0.00 (NULL)** |
| natural gas @ 6/1.055 per GJ | 0.00 | 60.85 | 0.00 |
| electricity @ 45 | 2.25 | 24.75 | 18.00 |
| coal (coking/non-coking) | 0.00 (null) | 0.00 (null) | 0.00 (null) |
| **Effective total** | **≈ 304.86** | **≈ 440.16** | **≈ 112.11** |

**Mathematical reason for dominance.** The MILP minimizes the discounted system cost
(`Σ df(t)·[capex·CAP + (FOM+VOM)·ACT + Σ price·RES]`). With all other terms frozen and
identical availability (0.90) across routes, the per-tonne cost ranking is
Scrap-EAF (≈112) ≪ BF-BOF (≈305) ≪ NG-DRI-EAF (≈440). A linear cost-minimization with an
unconstrained least-cost route therefore corners onto 100% Scrap-EAF from 2024 onward.

**But the ~112 USD/t figure is only that low because two cost terms are structurally absent:**

1. **Scrap charge intensity for Scrap-EAF is NULL** (`configs/resources/steel_intensities.yaml`,
   record `Scrap-EAF/scrap`, `value: null`, provenance `EXTERNAL_PENDING`). The `RES` row
   coefficient enters as 0.0, so the ~250 USD/t × 1.05–1.15 t/t scrap cost term
   (≈ 262–288 USD/t) does not exist. **If it did, Scrap-EAF (≈ 374–400 USD/t) would NOT be
   least-cost; BF-BOF would win.**
2. **VOM is 0.0 for every route** (EXTERNAL_PENDING) — removes a real operating cost from all routes.

**Counterfactual proof (run in-memory, nothing modified):**

| Experiment | 2050 mix | Objective (M USD) |
|---|---|---|
| BASE (scrap intensity null) | 100% Scrap-EAF | 506,663.09 |
| Scrap-EAF scrap intensity = 1.08 t/t (mid of documented 1.05–1.15 working range) | **100% BF-BOF** | 1,377,757.03 |
| Scrap-EAF scrap intensity = 1.15 t/t | 100% BF-BOF | 1,377,757.03 |

Break-even scrap price at 1.08 t/t ≈ **178 USD/t** — below the frozen base price (250) and
below the low bound of the IEA range (200). At any defensible scrap price/intensity
combination, Scrap-EAF loses. The dominance is therefore **an artifact of the missing
scrap cost term, not an economic conclusion.**

---

## 2. SCRAP CONSTRAINT AUDIT (Mode A vs Mode B)

- **Mode A deliberately disables dynamic scrap.** `configs/optimization/baseline.yaml`
  → `dynamic_scrap.enabled: false`. This is the documented Step 8 hard stop / Step 9 gate.
- In Mode A the scrap balance row is **not present**. The only scrap-related row is
  `RES_scrap,t = Σ ACT·Intensity(·,scrap)`, and since Scrap-EAF's scrap intensity is null,
  `RES_scrap ≡ 0` for the entire horizon. There is **no physical scrap availability
  constraint and no scrap cost** anywhere in Mode A.
- Therefore 100% Scrap-EAF is feasible **only because scrap use is unconstrained both in
  quantity and in cost**. There is no mechanism that could ever stop Scrap-EAF from
  supplying the whole market.
- Mode B (`mode_b_dynamic_scrap.yaml`) does add `RES_scrap,t − Σ CR·PY·ω(t−τ)·ACT ≤ CR·PY·HistEOL_t`
  but it is gated off in the Step 13 runs (which used the baseline/Mode-A config).
- **Do NOT silently patch Mode A** — the correct scientific move is to state this clearly
  and to require a physical scrap mechanism before any mix interpretation. (Recommended
  path: activate dynamic scrap for mix runs; the step is ready.)

---

## 3. EXISTING ASSET AUDIT — free fleet replacement

- `baseline.yaml` sets `existing_capacity_per_route_mt` to **0.0 for every enabled route**
  (documented limitation: technology-wise existing capacity is EXTERNAL_PENDING; the
  200.333 Mt aggregate is context only and is never used as a route-level split).
- Consequence: the model **builds a brand-new fleet in the base year**. The 2024 solution
  commissions **160.3 Mt of new Scrap-EAF capacity** to serve the 144.29 Mt demand. India's
  real 2024 fleet (~200 Mt aggregate, overwhelmingly BF-BOF) is entirely unrepresented.
- The model therefore **effectively allows replacement of the historical fleet without
  representing it**: no route-level stock, no vintages, no retirement of real plants,
  no sunk-capacity advantage for the incumbent BF-BOF fleet.
- This is a **major structural bias toward the cheapest new-build route** and contributes
  materially to the cornered result. It also inflates base-year investment.

---

## 4. MISSING ROUTE ECONOMICS

Confirmed **EXTERNAL_PENDING** (CAPEX, FOM, VOM all `null` on the technology cards):

- **Coal-DRI-EAF**
- **Coal-DRI-IF**
- **H2-DRI-EAF** (only the electrolyser component, 452 USD/kWe, is frozen — and
  M1→full-plant CAPEX is prohibited without a validated component decomposition)

Effect on the feasible solution space: the optimizer's choice set is restricted to
{BF-BOF, NG-DRI-EAF, Scrap-EAF}. Three of the six canonical routes cannot be selected at
all. In the current no-emissions-constraint baseline this does not change the corner
solution (Scrap-EAF is cheapest), **but the space is structurally incomplete**: a real
NZS pathway, which Vol.4 expects to rely on H2-DRI-EAF, cannot even be represented.
H2 = 0 must be read as "H2-DRI-EAF is not represented", never as an economic rejection.

---

## 5. RESOURCE ACCOUNTING AUDIT

For Scrap-EAF the reported zero ore / zero H2 / zero coal are **legitimate** — they are
explicit Vol.4 zeros on the route card. Electricity is positive (0.40 MWh/t, DERIVED from
Vol.4 SEC 1.4 GJ/t), which is why `electricity ≈ 249.6` (units: Mt·MWh/t = TWh) at 2050.

**The scrap input itself is unresolved**: `Scrap-EAF/scrap` intensity is NULL
(EXTERNAL_PENDING, working range 1.05–1.15 t/t). Consequently the model reports
`RES_scrap = 0` — not because no scrap is used, but because the intensity that would map
Scrap-EAF activity into a scrap quantity is missing. The scrap quantity, the scrap cost,
and (in Mode A) the scrap availability constraint are all absent simultaneously.

---

## 6. OBJECTIVE AUDIT

Formulation (`src/steel_model/optimization/objective.py`) is **internally correct**:

- CAPEX: IEA **annualised** CAPEX charged on installed capacity each year; explicitly NOT
  re-annualised (no CRF) — matches the frozen registry §6 basis. No double count.
- FOM+VOM: charged on ACT; VOM = 0 (EXTERNAL_PENDING) so no double count with energy.
- Energy/resource cost: charged **only** through `RES = ACT·intensity` at configured
  converted price; not double-counted inside FOM/VOM. Conversions are config-driven
  (`multiply`/`divide` with explicit factors) — verified correct for gas (÷1.055).
- Discounting: `df(t) = (1+r)^−(t−start)` — correct.
- H2 electrolysis electricity (55 MWh/t H2) is correctly kept at system level and is not
  inside any route's `electricity_route` intensity (no double count).
- No carbon price/constraint in the baseline — CO2 is reported but does not influence the mix.

**Root cause of the low Scrap-EAF cost is therefore a combination of:**
(a) legitimately frozen, low IEA annualised CAPEX+FOM (46/43), and
(b) **missing cost terms** — scrap intensity (null → no 250 USD/t scrap cost), and VOM (0).
It is not a formulation bug. Note also **the asymmetry**: BF-BOF ore (1.45, EXTERNAL_PENDING)
and NG ore (1.40, EXTERNAL_PENDING) working values DO enter the model (see Finding 6.1),
while Scrap-EAF's scrap value is truly null — so the primary routes carry part of their
resource cost but the secondary route carries none.

**Finding 6.1 (provenance-policy inconsistency):** `resource_registry.get_intensity_value`
docstrings "value or None if EXTERNAL_PENDING/UNKNOWN" but the implementation returns
`rec.value` unconditionally. EXTERNAL_PENDING records that retain a working value (e.g.
BF-BOF ore 1.45, NG ore 1.40) therefore silently enter the cost basis, while records with
`value: null` (e.g. Scrap-EAF scrap, all coal) enter as 0. The registry comment in
`steel_intensities.yaml` explicitly says such working values "must not enter production
model as [V4]" — the loader does not enforce this. This should be resolved explicitly
(freeze-as-working-estimate-and-label, or exclude with a loud warning).
**Status (2026-08-13): RESOLVED.** The provenance gate
(`steel_model/schema/provenance_policy.py`) now enforces this in the optimization
loader: every intensity must be eligible or explicitly allowed/overridden, otherwise the
load fails loudly. The baseline config carries the 4 explicit allowances
(`BF-BOF/iron_ore`, `BF-BOF/coking_coal`, `NG-DRI-EAF/iron_ore`, `Scrap-EAF/scrap`); the
registry docstring now states that eligibility is enforced at the optimization layer.

---

## 7. UNCERTAINTY AUDIT — cost sensitivity, NOT technology robustness

The Step 13 OAT and scenario outputs show an **invariant technology mix** (100% Scrap-EAF
in every run, 2030/2050/2070) with changing objectives. **This must not be called
technology robustness.**

- Only **2 of the 11 eligible OAT parameters actually move the objective**:
  `price_electricity` (Scrap-EAF electricity is used) and `capex_Scrap-EAF`.
- All other OAT parameters are **inert**: `price_iron_ore`, `price_natural_gas`,
  `price_hydrogen`, `price_coking_coal`, `price_non_coking_coal`, `capex_BF-BOF`,
  `capex_NG-DRI-EAF` (routes unused) and — critically — **`price_scrap` (200–300 USD/t),
  which has zero effect because the scrap intensity is null.** An inert `price_scrap`
  sensitivity is a direct signature that the scrap cost term is missing from the model.
- The discount rate sensitivity is real (0.05→850,294 / 0.12→303,281 M USD) but is a pure
  present-value scaling that does not test mix robustness.
- What is demonstrated is therefore: **cost sensitivity under a structurally incomplete,
  cornered parameter subset.** The technology mix result is a single degenerate corner of a
  restricted LP, not a robust optimum.

---

## 8. SCIENTIFIC STATUS OF EACH OUTPUT

| Output | Classification | Rationale |
|---|---|---|
| 2050/2070 technology mix (100% Scrap-EAF) | **D — not suitable for benchmark comparison** | Degenerate corner of a 3-route LP; flips to BF-BOF when the missing scrap intensity is populated (counterfactual proven). |
| Objective / system cost (506,663 M USD) | **C — data-limited** | Correct arithmetic on a frozen subset, but VOM, scrap cost and coal cost terms are absent, and EXTERNAL_PENDING working values leak in (Finding 6.1). |
| CO2 (31.2 Mt in 2050) | **C — data-limited** | Intensities are V4-correct, but the mix that produces it is degenerate, so the number is not a meaningful projection. |
| Electricity (~249.6 TWh in 2050) | **C — data-limited** | Follows mechanically from the degenerate Scrap-EAF mix (0.40 MWh/t). |
| H2 = 0 | **B — diagnostic only** | H2-DRI-EAF is not represented (EXTERNAL_PENDING full-plant economics). Cannot be read as "no hydrogen pathway". |
| OAT / scenario sensitivity | **B — diagnostic only** | Demonstrates cost sensitivity; does not test mix robustness (7 of 9 parameters inert). |
| 2024 capacity build (160.3 Mt new Scrap-EAF) | **D — not suitable** | Artifact of zero existing per-route capacity; real fleet unrepresented. |

---

## 9. BENCHMARK-COMPARISON READINESS (Step 14 gate)

**NOT READY.** No Vol.4 technology-mix, H2, electricity, scrap, CO2, or investment
benchmark comparison is scientifically meaningful while:
1. Scrap-EAF scrap intensity is NULL (missing cost + missing quantity term);
2. Mode A carries no physical scrap availability constraint;
3. Three of six routes are excluded (EXTERNAL_PENDING economics);
4. Route-wise existing capacity/vintages are absent (free fleet replacement in 2024);
5. EXTERNAL_PENDING working values silently enter the cost basis (Finding 6.1).

**Recommended next action (blocking order):**
1. **Scrap mechanics** — acquire a sourced Scrap-EAF scrap intensity (MoS/IEA EAF yield)
   and activate a physical scrap availability mechanism (Mode B dynamic scrap; explicit
   imports allowance decision). This is the single largest driver of the current result
   and provably flips it.
2. **Missing route economics** — freeze Coal-DRI-EAF, Coal-DRI-IF, H2-DRI-EAF full-plant
   economics so the choice set is not degenerate.
3. **Existing fleet** — acquire route-level existing capacity/vintages so the model stops
   building a new fleet in 2024 and stops granting free replacement.
4. **Provenance policy** — resolve the EXTERNAL_PENDING working-value handling
   (loader/registry consistency, loud labelling). **DONE 2026-08-13** (provenance gate; see §0.1).
5. **Re-run Step 13 sensitivity** — report the re-run explicitly as cost sensitivity
   under a complete parameter subset, and only then consider Step 14 (Vol.4 benchmark).

**Do not proceed to Step 14 until items 1–3 are addressed.** Per the hard stops: nothing
has been fabricated, Vol.4 has not been modified, M1 has not been modified, and this audit
does not claim scientific validity from passing tests (254 tests pass, but the pass criteria
only assert feasibility, positivity and objective invariance — none of them test the
physical adequacy of the mix, which is exactly what this audit flags).

---

## 10. VERIFICATION COMMANDS (reproducibility of this audit)

```
python -m pytest -q                      # 254 passed
python -c "import steel_model; print('ok')"
# Counterfactual flip (reproducible from CONFIG after remediation, not in-memory):
python -c "from steel_model.optimization.model import load_baseline_inputs, BaselineMILP; \
  i=load_baseline_inputs('configs/optimization/diagnostic_scrap_intensity.yaml'); \
  r=BaselineMILP(i).solve(); print(r.objective_value)"   # -> 1,377,757.03, 100% BF-BOF
```
