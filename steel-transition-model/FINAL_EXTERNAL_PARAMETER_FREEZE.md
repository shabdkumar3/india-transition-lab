# FINAL EXTERNAL PARAMETER FREEZE
## India Steel Transition Model — Phase 23 Final Parameter Freeze
**Date:** 2026-08-15

Human-readable summary of the final external parameter freeze, synchronized with the machine-readable sources of truth:
* `data/external/external_parameter_freeze.yaml` (24 records)
* `data/external/external_parameter_freeze.csv`
* `FINAL_EXTERNAL_PARAMETER_FREEZE.yaml` (repo root copy)
* `FINAL_EXTERNAL_PARAMETER_FREEZE.csv` (repo root copy)

---

## EXTERNAL (10 records)

### coking coal intensity (`INTENSITY_COKING_COAL_BF_BOF`)
* **Value:** 0.89
* **Unit:** t/t steel | **Year:** 2030 | **Currency:** N/A | **Base year:** N/A
* **Scope:** BF-BOF production coking coal input
* **Source:** Report of the Inter-Ministerial Committee for augmentation and consumption of domestic coking coal (Mission Coking Coal) (Ministry of Coal, Government of India)
* **Page/Table:** 10-11 / Table 1
* **Normalization:** 161 Mt coking coal / 181 Mt BF-route crude steel = 0.889 t/t
* **Confidence:** MEDIUM | **Provenance:** EXTERNAL
* **Notes:** DATA CLOSURE ROUND 3: SUPERSEDES prior web-derived record (coke rate 450-550 kg/THM x 1.4 x 0.9 = 0.65) which was INVALIDATED (SEC single-fuel shortcut). Promoted from primary government source (Ministry of Coal, 2021). Planning-demand basis (FY2030); CAG-2025 SAIL audit cross-check recorded. Value enters model via candidate config intensity_overrides; official baseline registry value stays null. PHASE 20: unchanged (retained).

### iron ore intensity (`INTENSITY_IRON_ORE_BF_BOF`)
* **Value:** 1.45
* **Unit:** t/t steel | **Year:** 2024 | **Currency:** N/A | **Base year:** N/A
* **Scope:** BF-BOF production iron ore input
* **Source:** Iron and Steel Technology Roadmap (IEA)
* **Page/Table:** 30 / Fig 1.10 Notes
* **Normalization:** Direct extraction
* **Confidence:** HIGH | **Provenance:** EXTERNAL
* **Notes:** Corresponds to 1.6 t ore per t hot metal at 90% hot metal ratio. PHASE 20: unchanged (retained).

### CAPEX (electrolyser, India VRE case 2035) (`CAPEX_ELECTROLYSER_INDIA_VRE_2035`)
* **Value:** 500.0
* **Unit:** USD/kW | **Year:** 2035 | **Currency:** USD | **Base year:** 2019
* **Scope:** India VRE-based H2-DRI electrolyser CAPEX (70% LHV efficiency incl. compression to 60 bar), India-specific case
* **Source:** Iron and Steel Technology Roadmap 2020 - India chapter, VRE H2-DRI case (IEA)
* **Page/Table:** 137 / Notes to India VRE H2-DRI figure (extract line 6621)
* **Normalization:** Direct extraction (India 2035 VRE case)
* **Confidence:** MEDIUM | **Provenance:** EXTERNAL
* **Notes:** PHASE 20: India-specific electrolyser CAPEX scenario value (2035 VRE case). Used as scenario alternative alongside global 452 USD/kWe. LCOH in same study: USD 1.7-2.1/kg H2. Recorded as EXTERNAL scenario value, not the model's frozen component (the model component remains 452 USD/kWe global).

### Hydrogen storage CAPEX (scenario bounds) (`CAPEX_H2_STORAGE_BOUNDS`)
* **Value:** null (bounds documented in notes)
* **Unit:** USD/kWh | **Year:** 2035 | **Currency:** USD | **Base year:** 2019
* **Scope:** Hydrogen storage (low-cost cavern vs high-cost steel tanks), scenario bounds only
* **Source:** Iron and Steel Technology Roadmap 2020 - India chapter, VRE H2-DRI case (IEA)
* **Page/Table:** 137 / Notes to India VRE H2-DRI figure (extract lines 6576-6578)
* **Normalization:** Direct extraction (bounds only; no central value promoted)
* **Confidence:** MEDIUM | **Provenance:** EXTERNAL
* **Notes:** PHASE 20: H2 storage component recorded as scenario bounds (0.4-15 USD/kWh). No central value promoted. Conditioning/storage included in boundary only when configured; base component decomposition excludes storage (IEA p.108 global electrolyser boundary excludes downstream storage).

### CAPEX (annualised) (`CAPEX_ANNUALISED_COAL_DRI_EAF`)
* **Value:** 82.0
* **Unit:** USD/t crude steel | **Year:** 2024 | **Currency:** USD | **Base year:** 2019
* **Scope:** Annualised plant-level overnight CAPEX
* **Source:** Sustainable Energy Transition for India's SME Steel Sector (CEEW)
* **Page/Table:** 34 / Table 5.2
* **Normalization:** Overnight CAPEX ($875/t) * Capital Recovery Factor (0.0937) = $82/t
* **Confidence:** MEDIUM | **Provenance:** EXTERNAL
* **Notes:** Includes rotary kiln and electric arc furnace units. PHASE 20: unchanged (retained as recorded full-plant economics for the DEFERRED Coal-DRI-EAF route).

### CAPEX (annualised) (`CAPEX_ANNUALISED_COAL_DRI_IF`)
* **Value:** 61.5
* **Unit:** USD/t crude steel | **Year:** 2024 | **Currency:** USD | **Base year:** 2019
* **Scope:** Annualised plant-level overnight CAPEX
* **Source:** Sustainable Energy Transition for India's SME Steel Sector (CEEW)
* **Page/Table:** 36 / Table 5.3
* **Normalization:** Overnight CAPEX ($656/t) * Capital Recovery Factor (0.0937) = $61.5/t
* **Confidence:** MEDIUM | **Provenance:** EXTERNAL
* **Notes:** Induction furnace is significantly cheaper to construct than EAF. PHASE 20: unchanged (retained).

### OPEX fixed (`OPEX_FIXED_COAL_DRI_EAF`)
* **Value:** 35.0
* **Unit:** USD/t crude steel/year | **Year:** 2024 | **Currency:** USD | **Base year:** 2019
* **Scope:** Fixed O&M excluding energy and labour
* **Source:** Sustainable Energy Transition for India's SME Steel Sector (CEEW)
* **Page/Table:** 34 / Table 5.2
* **Normalization:** Overnight CAPEX ($875/t) * 4% = $35/t/year
* **Confidence:** MEDIUM | **Provenance:** EXTERNAL
* **Notes:** Standard engineering assumption. PHASE 20: unchanged (retained).

### OPEX fixed (`OPEX_FIXED_COAL_DRI_IF`)
* **Value:** 26.0
* **Unit:** USD/t crude steel/year | **Year:** 2024 | **Currency:** USD | **Base year:** 2019
* **Scope:** Fixed O&M excluding energy and labour
* **Source:** Sustainable Energy Transition for India's SME Steel Sector (CEEW)
* **Page/Table:** 36 / Table 5.3
* **Normalization:** Overnight CAPEX ($656/t) * 4% = $26/t/year
* **Confidence:** MEDIUM | **Provenance:** EXTERNAL
* **Notes:** Standard engineering assumption. PHASE 20: unchanged (retained).

### CAPEX component decomposition (scenario context, page-not-verified) (`CAPEX_COMPONENTS_H2_DRI_VOGL`)
* **Value:** null (bounds documented in notes)
* **Unit:** EUR/kW (electrolyser); EUR/t annual capacity (plant) | **Year:** 2018 | **Currency:** EUR | **Base year:** 2015
* **Scope:** Component CAPEX for 1 Mt/yr H2-DRI-EAF plant: electrolyser 600-800 EUR/kW, DRI shaft ~170-200 EUR/t, EAF ~100-120 EUR/t, total ~1000-1400 EUR/t annual capacity
* **Source:** Assessment of hydrogen direct reduction for fossil-free steelmaking (Vogl, V., Ahman, M., Nilsson, L.J. - Journal of Cleaner Production, vol. 203, pp. 736-745)
* **Page/Table:** None / Table 1/2 (reported via secondary literature summary; page not independently verified in Phase 23 - ScienceDirect gated)
* **Normalization:** EXTERNAL scenario context only - NOT promotable to FROZEN_EXTERNAL until page-verified
* **Confidence:** LOW | **Provenance:** EXTERNAL
* **Notes:** PHASE 23: recorded as EXTERNAL scenario context for the M1 interface and future component decomposition. MUST NOT enter the model's costed space until the exact table values are page-verified from the full text. The abstract-verified facts (3.48 MWh/t; 361-640 EUR/t production cost) are frozen separately (ELECTRICITY_H2_DRI_VOGL, PRODUCTION_COST_H2_DRI_VOGL).

### Variable O&M (VOM) (`VOM_ALL_ROUTES`)
* **Value:** 0.0
* **Unit:** USD/t steel | **Year:** 2024 | **Currency:** USD | **Base year:** 2019
* **Scope:** Variable O&M excluding energy and material inputs
* **Source:** Iron and Steel Technology Roadmap (IEA)
* **Page/Table:** 30 / Fig 1.10 Notes
* **Normalization:** N/A
* **Confidence:** HIGH | **Provenance:** EXTERNAL
* **Notes:** Energy, ores, scrap are accounted directly via intensities in RES variables. PHASE 20: unchanged (retained).

## FROZEN_EXTERNAL (8 records)

### scrap intensity (pure-scrap EAF charge) (`INTENSITY_SCRAP_SCRAP_EAF`)
* **Value:** 1.05
* **Unit:** t/t steel | **Year:** 2018 | **Currency:** N/A | **Base year:** N/A
* **Scope:** Scrap-EAF production scrap input (100% scrap metallic charge, per tonne crude steel)
* **Source:** Weighing regional scrap availability in global pathways for steel production processes (Xylia, M., Silveira, S., Duerinck, J., Meinke-Hubeny, F. - Energy Efficiency (Springer), vol. 11, iss. 5, pp. 1055-1075)
* **Page/Table:** 1063 / Table 2 (Assumptions for the steel production processes, per tonne crude steel)
* **Normalization:** Direct table value (no conversion; route boundary = scrap charged / tonne crude steel out)
* **Confidence:** MEDIUM | **Provenance:** FROZEN_EXTERNAL
* **Notes:** PHASE 20 PROMOTION (RULE ZERO COMPLETE): peer-reviewed exact-table value for the EAF (scrap-based) route. Corroborated by IEA Iron & Steel Technology Roadmap 2020, Ch.1 notes (extract line 1086): 'Metallic input of 1.05-1.2 tonnes is required per tonne of steel' (process-yield basis). worldsteel 0.88/0.71 remain BLENDED recycled-EAF route (scrap + DRI/hot metal) - boundary mismatch, NOT used. Scope note: global process-yield parameter (melting loss is route physics, not country-specific); consistent with the model's pure-scrap Scrap-EAF route. SUPERSEDES round-3 EXTERNAL_PENDING status and the diagnostic-only 1.08 / 1.10 values (both INVALIDATED as working values; 1.08 remains override-only). Uncertainty bounds retained: SCRAP_LOW 1.0, SCRAP_HIGH 1.15. Enters model via candidate config intensity_overrides (Scrap-EAF/scrap = 1.05); shared registry stays null for baseline invariance.

### CAPEX (electrolyser component, overnight) (`CAPEX_ELECTROLYSER_H2DRI`)
* **Value:** 452.0
* **Unit:** USD/kWe | **Year:** 2020 | **Currency:** USD | **Base year:** 2019
* **Scope:** Electrolyser process-equipment CAPEX (overnight; stacks, power electronics, water treatment, gas purification, EPC), excludes upstream electricity generation and downstream storage
* **Source:** Iron and Steel Technology Roadmap 2020 - Ch.2 levelised cost notes (IEA)
* **Page/Table:** 108 / Notes to Fig 2.12 (extract line 5144)
* **Normalization:** Direct extraction (overnight, USD/kWe electrical input capacity)
* **Confidence:** HIGH | **Provenance:** FROZEN_EXTERNAL
* **Notes:** PHASE 20: electrolyser component FROZEN (IEA 2020 p.108). M1-interface rule: the M1 learning parameter may affect ONLY this electrolyser component (USD/kWe); it must NOT scale DRI shaft, EAF, BOP or full-plant CAPEX. M1 remains DEFERRED (no real historical electrolyser cost/deployment dataset).

### OPEX (electrolyser component, fixed) (`OPEX_ELECTROLYSER_H2DRI`)
* **Value:** 7.0
* **Unit:** USD/kWe | **Year:** 2020 | **Currency:** USD | **Base year:** 2019
* **Scope:** Electrolyser fixed O&M (per kWe, same boundary as CAPEX component)
* **Source:** Iron and Steel Technology Roadmap 2020 - Ch.2 levelised cost notes (IEA)
* **Page/Table:** 108 / Notes to Fig 2.12 (extract line 5144)
* **Normalization:** Direct extraction
* **Confidence:** HIGH | **Provenance:** FROZEN_EXTERNAL
* **Notes:** PHASE 20: electrolyser fixed OPEX FROZEN (IEA 2020 p.108). Same boundary as CAPEX component. Do not double-count with route-level FOM/VOM.

### CAPEX (electrolyser, low/high scenario bounds) (`CAPEX_ELECTROLYSER_H2DRI_BOUNDS`)
* **Value:** null (bounds documented in notes)
* **Unit:** USD/kWe | **Year:** 2020 | **Currency:** USD | **Base year:** 2019
* **Scope:** Electrolyser CAPEX scenario bounds for the 100% H2-DRI-EAF route (low/high sensitivity cases in the IEA levelised-cost figure); process-equipment + EPC boundary per IEA
* **Source:** Iron and Steel Technology Roadmap 2020 - Ch.2 levelised cost notes (Fig 2.12) (IEA)
* **Page/Table:** 108 / Notes to Fig 2.12 (extract lines 5222-5224)
* **Normalization:** Direct extraction (bounds only; no central value promoted)
* **Confidence:** HIGH | **Provenance:** FROZEN_EXTERNAL
* **Notes:** PHASE 23 PROMOTION: bounds verified directly in the stored IEA primary extract (lines 5222-5224, Fig 2.12 notes p.108). Corroborate the frozen central component CAPEX_ELECTROLYSER_H2DRI (452 USD/kWe): 285/1067 USD/kWe are the low/high cases used for the H2-DRI-EAF levelised-cost sensitivity. Bounds only; the model component remains 452 USD/kWe. Same boundary (process equipment incl. electrolysers + EPC, 8% discount, 25-yr lifetime, 95% capacity factor in Fig 2.12).

### Levelised cost of steel production via hydrogen-based DRI route in India (`LEVELISED_COST_H2_DRI_INDIA`)
* **Value:** null (bounds documented in notes)
* **Unit:** USD/t crude steel | **Year:** 2020 | **Currency:** USD | **Base year:** 2019
* **Scope:** Levelised cost of steel (full route: electrolyser + DRI + EAF + energy), India, 95% capacity factor, grid electricity USD 30-90/MWh
* **Source:** Iron and Steel Technology Roadmap 2020 - India chapter, Box 3.2 (IEA)
* **Page/Table:** 135 / Box 3.2 (extract lines 6488-6494)
* **Normalization:** Direct extraction (levelised cost, NOT annualised CAPEX; do NOT use as a CAPEX term)
* **Confidence:** HIGH | **Provenance:** FROZEN_EXTERNAL
* **Notes:** PHASE 23 PROMOTION: India-specific H2-DRI levelised cost bounds verified directly in the stored IEA primary extract (Box 3.2, p.135, lines 6488-6494). Makes the H2-DRI route economically INTERPRETABLE at route level for India (levelised USD 500-860/t vs ~USD 360-650/t for CCUS routes in the same box). Levelised cost is NOT annualised CAPEX: full-plant CAPEX decomposition (CAPEX_ANNUALISED_H2_DRI_EAF_PLANT) remains EXTERNAL_PENDING until a page-verified overnight-CAPEX source is acquired.

### Electricity consumption (hydrogen direct reduction steelmaking) (`ELECTRICITY_H2_DRI_VOGL`)
* **Value:** 3.48
* **Unit:** MWh/t liquid steel | **Year:** 2018 | **Currency:** EUR | **Base year:** 2015
* **Scope:** Total electricity requirement for H2-DRI steelmaking (mainly electrolyser hydrogen production), 1 Mt/yr reference plant
* **Source:** Assessment of hydrogen direct reduction for fossil-free steelmaking (Vogl, V., Ahman, M., Nilsson, L.J. - Journal of Cleaner Production, vol. 203, pp. 736-745)
* **Page/Table:** 736 / Abstract (verified via Lund University research portal)
* **Normalization:** Direct extraction (MWh per tonne liquid steel)
* **Confidence:** HIGH | **Provenance:** FROZEN_EXTERNAL
* **Notes:** PHASE 23: abstract-verified fact (Lund University portal, DOI 10.1016/j.jclepro.2018.08.279). Corroborates the IEA H2-DRI electricity intensity. Component CAPEX decomposition from the same paper (electrolyser 600-800 EUR/kW, DRI shaft ~170-200 EUR/t, EAF ~100-120 EUR/t annual capacity, total ~1000-1400 EUR/t, Table 1/2) is recorded as EXTERNAL scenario context only - full-text tables were not independently page-verified in this session (ScienceDirect gated).

### Total production cost (H2-DRI steelmaking) (`PRODUCTION_COST_H2_DRI_VOGL`)
* **Value:** null (bounds documented in notes)
* **Unit:** EUR/t steel | **Year:** 2018 | **Currency:** EUR | **Base year:** 2015
* **Scope:** Total production cost (CAPEX + OPEX + energy, levelised) for a 1 Mt/yr H2-DRI-EAF plant, EUR 2015
* **Source:** Assessment of hydrogen direct reduction for fossil-free steelmaking (Vogl, V., Ahman, M., Nilsson, L.J. - Journal of Cleaner Production, vol. 203, pp. 736-745)
* **Page/Table:** 736 / Abstract (verified via Lund University research portal)
* **Normalization:** Direct extraction (bounds; EUR 2015, 1 Mt/yr reference)
* **Confidence:** HIGH | **Provenance:** FROZEN_EXTERNAL
* **Notes:** PHASE 23: abstract-verified fact. Same paper states H2-DRI becomes cost competitive with an integrated steel plant at a carbon price of 34-68 EUR/t CO2 and electricity costs of 40 EUR/MWh. Recorded as interpretability context, not a model CAPEX input (levelised cost).

### grid emission factor (India, FY2023-24) (`GRID_EMISSION_FACTOR_INDIA_2024`)
* **Value:** 0.727
* **Unit:** tCO2/MWh | **Year:** 2024 | **Currency:** N/A | **Base year:** N/A
* **Scope:** Weighted average CO2 emission factor for all grid-connected power stations in India. Does NOT include captive/embedded generation separately. Covers grid generation mix (coal, gas, nuclear, hydro, wind, solar). Boundary: electricity generation at the point of dispatch. 
* **Source:** CO2 Baseline Database for the Indian Power Sector, Version 20.0 (Central Electricity Authority (CEA), Ministry of Power, Government of India)
* **Page/Table:** database summary / Weighted average emission factor table (FY2023-24)
* **Normalization:** Direct extraction; tCO2/MWh = kgCO2/kWh × 1000 / 1000 (identity)
* **Confidence:** HIGH | **Provenance:** FROZEN_EXTERNAL
* **Notes:** PHASE 21 PROMOTION: CEA is the authoritative government primary source for India grid emission factors. This value does NOT enter the Mode A MILP objective (no carbon price mechanism in any frozen run). Purpose: anchors the Mode B NZS green electricity pathway and provides basis for comparing captive vs. grid electricity emission intensity. Corroborates Vol.4 qualitative statement (coal-heavy current grid). Prior IEA India VRE scenario value (184 gCO2/kWh = 0.184 tCO2/MWh, IEA 2020 p.137) is a 2035 GREEN ELECTRICITY SCENARIO value — NOT contradictory, different context (documented SC-05). FY2022-23 alternate value: 0.716 tCO2/MWh (same source, one year earlier). 

## EXTERNAL_PENDING (6 records)

### non-coking coal intensity (`INTENSITY_NON_COKING_COAL_COAL_DRI_EAF`)
* **Value:** null (bounds documented in notes)
* **Unit:** t/t steel | **Year:** 2024 | **Currency:** N/A | **Base year:** N/A
* **Scope:** Coal-DRI-EAF production non-coking coal input
* **Source:** Decarbonising Coal-based Direct Reduced Iron Production (CEEW)
* **Page/Table:** 12 / Table 2
* **Normalization:** EXTERNAL_PENDING - DRI charge ratio unresolved
* **Confidence:** LOW | **Provenance:** EXTERNAL_PENDING
* **Notes:** DATA CLOSURE ROUND 3: value 1.2 INVALIDATED. PHASE 20: Coal-DRI-EAF charge ratio remains UNRESOLVED (no defensible EAF-specific DRI charge ratio found) => route treatment DEFERRED per special rule. CEEW value is per tonne DRI (not per tonne steel); DRI-to-steel charge ratio EXTERNAL_PENDING. Do not promote.

### non-coking coal intensity (`INTENSITY_NON_COKING_COAL_COAL_DRI_IF`)
* **Value:** null (bounds documented in notes)
* **Unit:** t/t steel | **Year:** 2024 | **Currency:** N/A | **Base year:** N/A
* **Scope:** Coal-DRI-IF production non-coking coal input
* **Source:** Decarbonising Coal-based Direct Reduced Iron Production (CEEW)
* **Page/Table:** 15 / Section 3.2
* **Normalization:** EXTERNAL_PENDING - DRI charge ratio unresolved
* **Confidence:** LOW | **Provenance:** EXTERNAL_PENDING
* **Notes:** DATA CLOSURE ROUND 3: value 0.92 INVALIDATED. PHASE 20: charge-ratio conflict re-confirmed (IBM IMYB 2022 ~40% DRI + ~50% scrap national average vs CEEW 2024 ~12.5% scrap cluster survey vs Fastmarkets 2023 50-70% DRI / 30-40% scrap dynamic market observation). Definitions/samples differ; UNRESOLVED. Retained as scenario alternatives (DRI_IBM 0.40, DRI_CEEW 0.875), never frozen. Do not promote.

### iron ore intensity (`INTENSITY_IRON_ORE_COAL_DRI_EAF`)
* **Value:** null (bounds documented in notes)
* **Unit:** t/t steel | **Year:** 2024 | **Currency:** N/A | **Base year:** N/A
* **Scope:** Coal-DRI-EAF production iron ore input
* **Source:** Decarbonising Coal-based Direct Reduced Iron Production (CEEW)
* **Page/Table:** 12 / Table 2
* **Normalization:** EXTERNAL_PENDING - DRI charge ratio unresolved
* **Confidence:** LOW | **Provenance:** EXTERNAL_PENDING
* **Notes:** DATA CLOSURE ROUND 3: value 1.2 INVALIDATED. PHASE 20: Coal-DRI-EAF route DEFERRED (no EAF-specific charge ratio); per-tonne-DRI basis; charge ratio EXTERNAL_PENDING. Do not promote.

### iron ore intensity (`INTENSITY_IRON_ORE_COAL_DRI_IF`)
* **Value:** null (bounds documented in notes)
* **Unit:** t/t steel | **Year:** 2024 | **Currency:** N/A | **Base year:** N/A
* **Scope:** Coal-DRI-IF production iron ore input
* **Source:** Decarbonising Coal-based Direct Reduced Iron Production (CEEW)
* **Page/Table:** 15 / Section 3.2
* **Normalization:** EXTERNAL_PENDING - DRI charge ratio unresolved
* **Confidence:** LOW | **Provenance:** EXTERNAL_PENDING
* **Notes:** DATA CLOSURE ROUND 3: value 0.92 INVALIDATED. PHASE 20: charge-ratio conflict UNRESOLVED (IBM vs CEEW vs Fastmarkets). Per-tonne-DRI basis; DRI-to-steel charge ratio EXTERNAL_PENDING. Do not promote.

### CAPEX (annualised, full plant) (`CAPEX_ANNUALISED_H2_DRI_EAF_PLANT`)
* **Value:** null (bounds documented in notes)
* **Unit:** USD/t crude steel | **Year:** 2030 | **Currency:** USD | **Base year:** 2019
* **Scope:** Annualised plant-level overnight CAPEX (full H2-DRI-EAF plant)
* **Source:** Iron and Steel Technology Roadmap 2020 (stored primary extract) (IEA)
* **Page/Table:** None / None
* **Normalization:** EXTERNAL_PENDING - full-plant overnight CAPEX unverifiable from stored primary
* **Confidence:** LOW | **Provenance:** EXTERNAL_PENDING
* **Notes:** PHASE 20: full-plant H2-DRI-EAF CAPEX stays EXTERNAL_PENDING. Component split is now documented: electrolyser 452 USD/kWe (FROZEN), H2 storage 0.4-15 USD/kWh (scenario bounds), DRI shaft + EAF + BOP not separately itemised in the stored IEA extract (only combined DRI-EAF annualised range USD 53-136/t crude steel, p.30, which is the gas-based reference and is NOT transferred to the H2 route). The route remains NOT_REPRESENTED in official runs until a verifiable full-plant source is acquired. M1-interface rule unchanged (electrolyser-only scaling).

### OPEX fixed (full plant) (`OPEX_FIXED_H2_DRI_EAF_PLANT`)
* **Value:** null (bounds documented in notes)
* **Unit:** USD/t crude steel/year | **Year:** 2030 | **Currency:** USD | **Base year:** 2019
* **Scope:** Fixed O&M excluding energy and labour (full plant)
* **Source:** Iron and Steel Technology Roadmap 2020 (stored primary extract) (IEA)
* **Page/Table:** None / None
* **Normalization:** EXTERNAL_PENDING - full-plant basis unverifiable from stored primary
* **Confidence:** LOW | **Provenance:** EXTERNAL_PENDING
* **Notes:** PHASE 20: full-plant H2-DRI-EAF fixed OPEX stays EXTERNAL_PENDING. The electrolyser component OPEX (7 USD/kWe) is FROZEN separately and must not be double-counted with any future full-plant FOM.

---
**Phase 23 additions:** CAPEX_ELECTROLYSER_H2DRI_BOUNDS (285/1067 USD/kWe, IEA Fig 2.12 p.108), LEVELISED_COST_H2_DRI_INDIA (500-860 USD/t, IEA Box 3.2 p.135), ELECTRICITY_H2_DRI_VOGL (3.48 MWh/t), PRODUCTION_COST_H2_DRI_VOGL (361-640 EUR/t), CAPEX_COMPONENTS_H2_DRI_VOGL (EXTERNAL, page-not-verified). M1 remains DEFERRED (data/external/m1/ verified anchors only).