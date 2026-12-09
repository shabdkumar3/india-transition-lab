# Coal-DRI Charge Mix — Final Evidence Report (Phase 25C)

## 1. Bottom line

| Route | Phase 25B status | Phase 25C status | Change |
|---|---|---|---|
| Coal-DRI-IF | SCENARIO_ALTERNATIVES (no route-specific value) | **SCENARIO_ALTERNATIVES — official national reference now identified (GSI 59% DRI / 41% scrap, 2023-24)** | PARTIALLY CLOSED (reference value located; FROZEN withheld) |
| Coal-DRI-EAF | DEFERRED | **DEFERRED** (no EAF-specific DRI charge ratio; IF data NOT borrowed) | unchanged |

**No parameter promoted to FROZEN_EXTERNAL.** The GSI value is recorded as the
official national reference candidate for scenario use.

## 2. NEW verified evidence (Phase 25C)

### 2.1 Ministry of Steel, "Greening the Steel Sector in India" (2025) — official national IF charge mix

- **p.30 (Fig 1.9 + Table 1.2 context):** "The majority of the scrap is
  consumed in standalone IF units with an overall charge mix of **41% scrap
  and 59% DRI**. It is estimated that about **90% of the total output from
  coal-based DRI plants**, along with **68% of the total scrap**, is used by
  the IFs. Thus, the coal-DRI sector primarily caters to IFs."
- Scope: **2023-24, national, standalone IF units** — the Coal-DRI-IF route
  population.
- Confidence: HIGH (official Ministry of Steel publication, page-located).

### 2.2 GSI gas DRI-EAF charge mix (NG route, p.181, Fig 8.7 context)

- "This estimation is for a charge mix of **85% DRI, 15% scrap**, and an
  iron-to-steel conversion ratio of 1.11."
- Scope: **gas-based DRI-EAF** (NG route) — recorded for NG-DRI-EAF, NOT
  transferred to coal-DRI-EAF.

### 2.3 GSI energy-performance evidence (Fig ES5, p.7)

- Average SEC of Indian coal DRI-EAF/IF plants: **7.0 Gcal/tcs** vs
  theoretical SEC of 5.3 Gcal/tcs for the average DRI-EAF plant.
- Scope: coal DRI-EAF/IF route aggregate.

### 2.4 National Steel Policy 2017 (policy projection, not observation)

- NSP 2017 charge-mix assumptions (as reproduced in full-document copies;
  official steel.gov.in PDF currently not retrievable — the ministry site has
  reorganized its file paths; page-level verification pending):
  - **DR-EAF:** 63% DRI, 35% hot metal, 2% scrap.
  - **DR-IF:** 80% DRI, 20% scrap.
- Classification per Phase 25C: **NATIONAL_POLICY_SCENARIO** (2030-31 policy
  projection assumptions, NOT current observed plant measurements).

## 3. Full population map (all sources, different populations — do NOT merge)

| Source | Population | DRI share | Scrap share | Other | Year |
|---|---|---|---|---|---|
| **GSI / MoS 2025 (p.30)** | **Standalone IF, national** | **59%** | **41%** | — | 2023-24 |
| IBM IMYB (2022) | National IF average (847 IFs) | ~40% | ~50% | ~10% pig/cast iron | FY2021-22 |
| CEEW 2024 cluster survey | 30-plant cluster sample (Bellary/Raipur/Raigarh) | ~87.5% | ~12.5% | — | 2024 |
| BigMint market reporting | IF market guidance | ~59% | ~41% | — | 2024 |
| Technical literature | DRI-heavy integrated plants | 70-80% | 20-30% | — | various |
| NSP 2017 (policy) | DR-IF policy projection | 80% | 20% | — | 2030-31 |

The IBM vs GSI difference (40% vs 59% DRI national) is a genuine
cross-source discrepancy for the same claimed population (national IF), most
plausibly explained by different vintages and whether pig/cast iron is
counted in the charge. **Documented as SC-16; kept as scenario alternatives.**

## 4. Rule Zero evaluation of the GSI 59/41 value

| Rule Zero criterion | Assessment |
|---|---|
| 1. exact source | ✓ GSI Report, Ministry of Steel, 2025 |
| 2. exact route | ✓ standalone IF (Coal-DRI-IF population) |
| 3. exact system boundary | ✓ national, 2023-24, standalone IF units |
| 4. exact unit | ✓ % of metallic charge |
| 5. exact year | ✓ 2023-24 |
| 6. page/table | ✓ p.30 (Fig 1.9 narrative + Table 1.2 context) |
| 7. normalization | ✓ shares sum to 100% |
| 8. no unresolved contradiction | ✗ IBM (~40% DRI) conflicts for the same population label |
| 9. direct support | ✓ |

**Result: FAILS criterion 8 → kept as SCENARIO_ALTERNATIVE (official national
reference candidate), not FROZEN.** If the IBM-vs-GSI discrepancy is later
resolved (e.g. by JPC charge-mix tables or the IBM sponge-iron yearbook
methodology note), this value may be re-evaluated.

## 5. Resource-intensity derivation

Not performed at FROZEN level. The Phase 25C rule requires ore/coal
intensities to be derived only from a source-supported charge basis AND a
source-supported DRI ore/coal intensity. The GSI charge mix (59/41) is now
source-supported, but the model's CEEW DRI-level intensities (ore 1.4-2.0,
coal 0.9-1.6 t/t DRI) remain per-tonne-DRI, not per-tonne-crude-steel route
values. Derivation stays documented-as-possible but not promoted:

```
ore intensity (t/tcs) = DRI_share x DRI_ore_requirement / steel_output
coal intensity (t/tcs) = DRI_share x DRI_coal_requirement / steel_output
```
with DRI_share = 0.59 (GSI) as the candidate scenario value only.

## 6. Status

- **Coal-DRI-IF:** SCENARIO_ALTERNATIVES — official national reference
  59/41 (GSI 2025) + IBM 40/50/10 + CEEW cluster + policy 80/20. Route
  range for scenario use: DRI 40-80%.
- **Coal-DRI-EAF:** DEFERRED — no EAF-specific charge ratio exists in
  verified sources; IF data not borrowed.
