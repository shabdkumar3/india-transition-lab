# UNCERTAINTY DATA REGISTER — Step 13

**Model:** India Steel Transition Model
**Status:** RECREATED 2026-08-13 from actual config/data (was missing despite CHANGELOG claim — see STEP13_SCIENTIFIC_SANITY_AUDIT.md Finding 0.1).
**Source of truth for bounds:** `configs/optimization/uncertainty_registry.yaml`.

---

## 1. Uncertainty parameters (as registered)

| parameter_id | base | lower | upper | unit | provenance | basis |
|---|---|---|---|---|---|---|
| `discount_rate` | 0.08 | 0.05 | 0.12 | fraction | PROJECT_PROPOSAL | IEA-ISTR-2020 |
| `price_iron_ore` | 80 | 60 | 100 | USD/t | EXTERNAL | IEA-ISTR-2020 |
| `price_scrap` | 250 | 200 | 300 | USD/t | EXTERNAL | IEA-ISTR-2020 |
| `price_natural_gas` | 6 | 2 | 10 | USD/MBtu | EXTERNAL | IEA-ISTR-2020 |
| `price_electricity` | 45 | 30 | 90 | USD/MWh | EXTERNAL | IEA-ISTR-2020 |
| `price_hydrogen` | 1.9 | 1.2 | 3.5 | USD/kg | EXTERNAL | IEA-ISTR-2020 |
| `price_coking_coal` | 140 | 75 | 155 | USD/tce | EXTERNAL | IEA-ISTR-2020 |
| `price_non_coking_coal` | 70 | 35 | 80 | USD/tce | EXTERNAL | IEA-ISTR-2020 |
| `capex_BF-BOF` | 73 | 52 | 94 | USD/t | EXTERNAL | IEA-ISTR-2020 |
| `capex_NG-DRI-EAF` | 95 | 53 | 136 | USD/t | EXTERNAL | IEA-ISTR-2020 |
| `capex_Scrap-EAF` | 46 | 34 | 58 | USD/t | EXTERNAL | IEA-ISTR-2020 |
| `fom_BF-BOF` | 68 | **—** | **—** | USD/t/yr | EXTERNAL_PENDING | no range |
| `sec_BF-BOF` | 20 | **—** | **—** | GJ/t | EXTERNAL_PENDING | no range |
| `sec_H2-DRI-EAF` | 12.8 | **—** | **—** | GJ/t | EXTERNAL_PENDING | no range |
| `scrap_collection_rate` | 0.80 | **—** | **—** | fraction | DEFERRED | proposal-level only |
| `b_elec` | **null** | **—** | **—** | — | DEFERRED | M1 data gap |

OAT-eligible (both bounds present): the 11 rows with numeric bounds. The last
five rows are **ineligible** and never enter the OAT loop.

## 2. Intensity provenance status (gating input)

Resolved from `configs/resources/steel_intensities.yaml` (Step 13 remediation):

| route / resource | value | provenance | gate status in baseline |
|---|---|---|---|
| BF-BOF / iron_ore | 1.45 | EXTERNAL_PENDING | pending_allowance (explicit) |
| BF-BOF / scrap | 0.15 | V4 | eligible |
| BF-BOF / coking_coal | null | EXTERNAL_PENDING | pending_allowance (explicit) |
| BF-BOF / electricity_route | 0.05 | V4 | eligible |
| NG-DRI-EAF / iron_ore | 1.40 | EXTERNAL_PENDING | pending_allowance (explicit) |
| NG-DRI-EAF / scrap | 0.20 | V4 | eligible |
| NG-DRI-EAF / natural_gas | 10.7 | V4 | eligible |
| NG-DRI-EAF / electricity_route | 0.55 | DERIVED | eligible |
| Scrap-EAF / scrap | **null** | EXTERNAL_PENDING | pending_allowance (explicit) |
| Scrap-EAF / electricity_route | 0.40 | DERIVED | eligible |
| H2-DRI-EAF / iron_ore | 1.40 | EXTERNAL_PENDING | gated (route disabled in baseline) |
| H2-DRI-EAF / hydrogen | 55.0 | V4 | gated (route disabled) |

Structurally absent records (no registry claim, e.g. coal on Scrap-EAF) are
surfaced as `absent`; the coefficient is 0 as the physical default, never
fabricated.

## 3. Diagnostic override (Step 13 remediation, Task 2)

`configs/optimization/diagnostic_scrap_intensity.yaml` injects
`Scrap-EAF/scrap = 1.08` with provenance `EXPLICIT_DIAGNOSTIC_OVERRIDE`.
This is a **diagnostic counterfactual only** — not a Vol.4 or registry fact,
never a frozen value.
