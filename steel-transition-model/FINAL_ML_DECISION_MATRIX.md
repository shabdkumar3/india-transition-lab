# Final ML Decision Matrix

**Step**: 7A — Final ML Candidate Scientific Audit
**Audit date**: 2026-08-13
**Status**: COMPLETE — ML specification frozen for the approved statistical modules only (see ML_SYSTEM_SPEC.md). No training code, no neural networks, no MILP changes.

## Core principle

ML is an ESTIMATION LAYER. It may only estimate a parameter or dynamic
relationship when: (1) genuinely needed, (2) not in Vol.4/TIMES, (3) not
reliably derivable, (4) authoritative external data exhausted, (5) sufficient
historical data exists, (6) target is identifiable, (7) temporal validation is
possible. The MILP remains the DECISION ENGINE; ML output is always a
downstream parameter, never the final technology mix.

## Decision legend

| Decision | Meaning |
|---|---|
| ML_REQUIRED | Only ML can supply this; approved for implementation |
| ML_POSSIBLE | ML could work; conditional on data/validation |
| STATISTICAL_MODEL_PREFERRED | A simple statistical model (OLS/logit/logistic) suffices; no ML |
| EXTERNAL_DATA_REQUIRED | Acquire authoritative data; ML is not the answer |
| DERIVABLE | Deterministic formula/physics resolves it |
| DO_NOT_USE_ML | ML adds no value or is scientifically inappropriate |
| DEFER | Not now; revisit after data/model prerequisites |

---

## Decision matrix

| Parameter | Data availability | External evidence | Derivable? | Statistical alternative | ML justification | Target | Features | Candidate model | Validation | Uncertainty | Downstream use | Decision |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Learning rate — electrolyser component (H2-DRI)** | LIMITED: ~20–40 project/aggregate cost obs, 2000–2024, annual snapshots, global (IRENA/IEA/DOE, Schmidt 2017, David 2024) | IEA 2020 electrolyser CAPEX frozen (285–1067, central 452 USD/kWe) | No — b cannot be derived from physics | YES: OLS on log(CAPEX) vs log(cum. capacity) (Wright's law); walk-forward | Moderate: identifiable b, but data is cross-sector (electrolyser not steel route); structural breaks (manual→automated mfg) | Learning exponent b (or learning rate LR = 1 − 2^(−b)) for electrolyser cost | log(cumulative electrolyser capacity), technology vintage, time | OLS log-log (minimum model); no NN | Temporal split + walk-forward; residual bootstrap intervals | Wide: LR 15–45% across studies; material-price noise; breaks | CAPEX_H2DRI trajectory via CAPEX_t = CAPEX_0 × (CumCap/CumCap_0)^(−b) inside outer sequential loop | **STATISTICAL_MODEL_PREFERRED** |
| **Learning rate — steel routes (BF-BOF, DRI-EAF, Scrap-EAF)** | INSUFFICIENT: no cost-vs-cumulative-capacity series for steel routes; mature industry, 20–40 yr asset lives | IEA 2020 route CAPEX frozen (cross-section only) | No | Literature LR ranges (rough) | NO — cost driven by feedstock/policy/economies-of-scale, not learning-by-doing; plant-level studies (~2000 plants) show scale effects only | n/a | n/a | n/a | n/a | n/a | Keep IEA cross-section FROZEN; parametric sensitivity | **DO_NOT_USE_ML** |
| **Diffusion / route adoption speed** | LIMITED→INSUFFICIENT: India route mix ~15–20 yr (IF post-2004), aggregate 30+ yr; fragmented informal sector; no published Bass fits | IEA 2019 electric-furnace share 56%; MOS AR 2024-25 shares BOF 41.1/EAF 20.8/IF 38.2 | No | Logistic growth curve on share trajectory | NO now — too few observations, no early-adoption phase, structural breaks (IF growth 90s-00s, gas DRI stagnation, recent BF-BOF additions) | Diffusion coefficient, adoption speed, ceiling | time, policy dummies, gas/coal price proxies | Logistic (minimum model); Bass only with longer series | Temporal split; MUST NOT shuffle future into train | High; route mix is policy-driven | Deployment bound / ramp limit in Step 9 (Mode B) | **DEFER** |
| **Deployment ceiling / build-out rate** | INSUFFICIENT: no historical rollout series stored | National Steel Policy 300 Mt target (context) | Partially — parametric ramp limits | Parametric scenario range | NO — policy/industrial-capacity driven; ML adds false precision | n/a | n/a | n/a | n/a | n/a | Step 9 deployment dynamics: parametric ceiling + ramp | **DEFER** (parametric first) |
| **Future CAPEX (full series)** | n/a | IEA projections + CEEW exist (Step 6) | YES — via endogenous learning formula or exo IEA trajectory | IEA/CEEW scenario curves | NO — credible external projections exist; if endogenous learning used, estimate the LEARNING PARAMETER (row 1), not an arbitrary CAPEX series | n/a | n/a | n/a | n/a | n/a | CAPEX_{i,t} parameter to MILP objective | **DO_NOT_USE_ML** |
| **Future OPEX** | INSUFFICIENT | None stored; IEA OPEX is combined fixed+variable excl. energy/labour | Partial — parametric ranges | Scenario ranges | NO — OPEX dominated by energy/labour (non-learning); no historical series | n/a | n/a | n/a | n/a | n/a | FOM/VOM parameters to MILP | **DO_NOT_USE_ML** (parametric) |
| **SEC improvement** | n/a | Vol.4 SEC frozen; thermodynamic/engineering bounds | YES — engineering limits | Technology-roadmap projections | NO — SEC is a technology constant bounded by thermodynamics; Vol.4 values fixed | n/a | n/a | n/a | n/a | n/a | EnergySEC_{i,t} coefficient | **DO_NOT_USE_ML** |
| **Technology lifetime** | SUFFICIENT (literature) | IEA 25-yr investment cycle / 40-yr typical FROZEN | YES — external technical parameter | Engineering/asset literature | NO — lifetime is an external technical parameter; literature exists | n/a | n/a | n/a | n/a | n/a | Lifetime/retirement logic (Step 7 MILP) | **DO_NOT_USE_ML** (EXTERNAL) |
| **Existing technology capacity split** | INSUFFICIENT (stored) | JPC capacity-by-route PENDING; IEA 2018 split context-only | No | Registry lookup (JPC) | NO — this is a data acquisition problem | n/a | n/a | n/a | n/a | n/a | CAP_{i,0} initial condition in MILP | **EXTERNAL_DATA_REQUIRED** |
| **Asset vintages** | INSUFFICIENT | JPC/company/GEM registries exist as sources | No | Plant registries | NO — never fabricate commissioning years via ML; represent uncertainty explicitly if unavailable | n/a | n/a | n/a | n/a | n/a | Surviving-capacity curves (Mode B) | **EXTERNAL_DATA_REQUIRED** |
| **Physical scrap generation** | n/a | Vol.4 stock/cohort logic | YES — stock-flow cohort equation (MODEL_FORMULATION §6) | Cohort accounting | NO — physics/stock-flow, never ML; do not replace the equation | n/a | n/a | n/a | n/a | n/a | EOLScrapGen_t → scrap supply bound | **DERIVABLE** |
| **Scrap collection / processing behaviour** | INSUFFICIENT: no empirical Indian time series; policy targets only (SSRP 50% by 2047; MMRPL ELV sample) | Policy context | No | Statistical share model (logit) | NO now — data too sparse; revisit after JPC/industry scrap series collected | Collection rate, processing yield | policy, price, demographics | Logit/logistic (later) | Temporal split | High; policy-driven | UsableDomesticScrap_t components (Mode B) | **DEFER** |
| **BF-BOF coking coal intensity** | INSUFFICIENT for ML; plant-level coke rates exist in literature (scattered) | JPC coke-rate primary PENDING; working range 0.45–0.70 | YES with anchor — mass balance: coke rate × coke/coal factor × HM/steel | Coke-rate anchor + mass balance | NO — deterministic mass balance once coke rate anchored; ML over a web-cited range adds no value | n/a | n/a | n/a | n/a | n/a | ResourceIntensity(BF-BOF, coking_coal) | **EXTERNAL_DATA_REQUIRED** (then DERIVABLE) |
| **Coal-DRI non-coking coal intensity** | INSUFFICIENT: CEEW web-cited 1.4–1.6 t/t DRI; no stored primary | CEEW-DRI-2024 web-cited | YES with survey — kiln coal balance (coal ash, ore grade) | Plant-survey anchor + kiln balance | NO — deterministic kiln balance; ML over a survey range is false precision | n/a | n/a | n/a | n/a | n/a | ResourceIntensity(Coal-DRI, non_coking_coal) | **EXTERNAL_DATA_REQUIRED** (then DERIVABLE) |
| **Scrap-EAF gross scrap charge** | SUFFICIENT (yield literature) | Yield 88–94% industry benchmarks; IEA p.28 | YES — gross charge = 1 / metallic yield | Yield anchor | NO — trivial deterministic relation | n/a | n/a | n/a | n/a | n/a | ResourceIntensity(Scrap-EAF, scrap) | **DERIVABLE** |
| **DRI ore intensity** | INSUFFICIENT (stored); MIDREX/CEEW benchmarks exist | MIDREX ~1.4 t/t DRI; CEEW web-cited 1.4–1.6 pellet, 1.8–2.0 lump | YES — mass balance from Fe grade + metallisation | Benchmark anchor | NO — mass balance from ore grade; ML over benchmarks adds nothing | n/a | n/a | n/a | n/a | n/a | ResourceIntensity(DRI routes, iron_ore) | **DERIVABLE** (EXTERNAL anchor) |
| **Fuel / resource prices** | n/a | IEA 2020 cross-section FROZEN; World Bank/JPC series for later | NO — scenario assumption | Scenario ranges (parametric) | NO — price forecasting is not a valid ML target for this research; uncertainty ranges more appropriate | n/a | n/a | n/a | n/a | n/a | ResCost_{r,t} in objective | **DO_NOT_USE_ML** (parametric) |

---

## Summary of decisions

| Decision | Count | Candidates |
|---|---|---|
| STATISTICAL_MODEL_PREFERRED | 1 | Electrolyser learning rate (OLS Wright's law) |
| DEFER | 3 | Diffusion/adoption speed, deployment ceiling, scrap collection behaviour |
| DERIVABLE | 3 | Physical scrap generation, Scrap-EAF gross scrap charge, DRI ore intensity |
| EXTERNAL_DATA_REQUIRED | 4 | Tech-wise capacity, asset vintages, BF-BOF coking coal intensity, Coal-DRI non-coking coal intensity |
| DO_NOT_USE_ML | 6 | Steel-route learning, future CAPEX series, future OPEX, SEC, lifetime (external), fuel/resource prices |
| ML_REQUIRED / ML_POSSIBLE | 0 | — |

## Hard boundaries

- No candidate is ML_REQUIRED or ML_POSSIBLE today.
- The only approved estimation module is the electrolyser learning-curve estimator (statistical OLS, log-log), specified in ML_SYSTEM_SPEC.md.
- ML output (b, LR) enters the optimizer ONLY as a parameter inside the outer sequential learning loop; it never sets the final technology mix.
- No double counting: never combine an ML CAPEX prediction with endogenous learning on the same quantity; if endogenous learning is active, base CAPEX must be flat.
- No training code, no neural networks, no new data collection beyond what is specified, no MILP/Vol.4 changes.

---

## Appendix A. Full 16-field per-candidate rationale (audit section 3)

Each candidate audited against the full field set. Fields already in the
13-column matrix (Data availability, External evidence, Derivable?, Target,
Features, Candidate model, Validation, Uncertainty, Downstream use, Decision)
are not repeated here; this appendix supplies the remaining requested fields.

| Candidate | Why needed | Why V4 insufficient | Why not derivable | Why external data insufficient | Data frequency | Geographic scope | Technology scope | Potential leakage | Physical interpretation |
|---|---|---|---|---|---|---|---|---|---|
| Electrolyser learning rate | H2-DRI CAPEX trajectory in Mode B needs a learning exponent | Vol.4 provides no electrolyser learning data (cross-section only) | Learning is empirical, not physical law | IEA 2020 gives cross-section only, not the trajectory | Annual/project snapshots 2000-2024 | Global (Europe/China/US) | Electrolysers (alkaline/PEM), NOT steel routes | Cross-sector transfer (electrolyser → steel H2) | b = cost decline per doubling of cumulative capacity; LR = 1−2^(−b) |
| Steel-route learning rates | Would shape BF-BOF/DRI CAPEX declines | Vol.4 has no route learning data | Steel cost is feedstock/policy/scale driven, not learning-by-doing | No cost-vs-cumulative-capacity series exists for steel routes | n/a (no usable series) | Global plant datasets (~2000 plants) | BF-BOF, DRI-EAF, Scrap-EAF | n/a (not estimated) | No learning-by-doing identified for mature steel routes |
| Diffusion / adoption speed | Step 9 deployment dynamics need adoption parameters | Vol.4/TIMES provide none | Adoption is empirical; not derivable from physics | India route-mix history too short (~15-20 yr; IF post-2004) | Annual | India | EAF/IF route shares | Future observations must not enter training | Adoption speed of route share toward a ceiling |
| Deployment ceiling / build-out rate | Step 9 ramp constraints | Not in Vol.4/TIMES | Policy/industrial-capacity driven | No rollout series stored; NSP 300 Mt target is context | n/a | India | All routes | n/a (parametric) | Build-out ceiling = maximum feasible capacity addition per year |
| Future CAPEX series | Objective needs CAPEX_{i,t} | Vol.4 has none; IEA cross-section frozen | Derivable via learning formula or exo IEA trajectory | IEA/CEEW projections exist → no ML needed | n/a | n/a | n/a | n/a | CAPEX per t steel, 2019 USD |
| Future OPEX | Objective needs FOM/VOM_{i,t} | Vol.4 has none; IEA combined OPEX frozen | Parametric scenario ranges | No historical OPEX series; energy/labour dominated | n/a | n/a | n/a | n/a | O&M per t steel |
| SEC improvement | EnergySEC_{i,t} trajectory | Vol.4 SEC frozen | Engineering/thermodynamic bounds | Technology roadmaps suffice | n/a | n/a | n/a | n/a | GJ/t steel bounded below by thermodynamics |
| Technology lifetime | Retirement logic | Vol.4 none; IEA 25/40 FROZEN | External technical parameter | Engineering literature exists → external | n/a | n/a | n/a | n/a | Years of service before retirement |
| Tech-wise capacity split | CAP_{i,0} initial condition | Vol.4 none | Registry lookup, not derivation | JPC capacity-by-route PENDING; IEA 2018 split context-only | Annual (JPC) | India | All routes | n/a (acquisition) | Mt capacity per route, never from production/PLF |
| Asset vintages | Surviving-capacity curves | Vol.4 none | Plant registries, not derivation | JPC/company/GEM registries are the source | Annual/plant-level | India | All routes | n/a (acquisition) | Commissioning year per plant; represent uncertainty if absent |
| Physical scrap generation | Scrap supply bound | Vol.4 stock logic only | Stock-flow cohort equation (derivable) | Not applicable — physics, not data | Annual | India | All routes | n/a | EOL scrap from historical + solved cohorts |
| Scrap collection behaviour | UsableDomesticScrap components | Vol.4 none | Empirical behaviour, not derivable | No empirical Indian time series (policy targets only) | n/a (sparse) | India | Scrap-EAF | Future observations must not enter training | Collection rate and processing yield fractions |
| BF-BOF coking coal intensity | ResourceIntensity(BF-BOF, coking_coal) | Vol.4 none (multi-fuel BF balance) | Mass balance once coke-rate anchored | JPC coke-rate primary PENDING; web-cited range only | Plant-level (JPC) | India | BF-BOF | n/a (acquisition) | t coking coal / t steel via coke rate × factors |
| Coal-DRI coal intensity | ResourceIntensity(Coal-DRI, non_coking_coal) | Vol.4 none (single-fuel SEC shortcut invalid) | Kiln coal balance once survey acquired | CEEW web-cited 1.4-1.6; no stored primary | Plant survey | India | Coal-DRI routes | n/a (acquisition) | t coal / t DRI via kiln balance |
| Scrap-EAF gross scrap charge | ResourceIntensity(Scrap-EAF, scrap) | Vol.4 none (yield not stated) | Gross charge = 1 / metallic yield (88-94%) | Yield literature sufficient | Literature cross-section | Global/India | Scrap-EAF | n/a | t scrap charged / t steel |
| DRI ore intensity | ResourceIntensity(DRI, iron_ore) | Vol.4 references only; no tabulated value | Mass balance from ore Fe grade + metallisation | MIDREX/CEEW benchmark anchors | Benchmark cross-section | Global/India | DRI routes | n/a | t ore / t DRI |
| Fuel / resource prices | ResCost_{r,t} in objective | Vol.4 none; IEA 2020 cross-section FROZEN | Scenario assumption, not derivable | Price forecasting is not a valid ML target | n/a | n/a | n/a | n/a | USD per unit resource, 2019 basis |

