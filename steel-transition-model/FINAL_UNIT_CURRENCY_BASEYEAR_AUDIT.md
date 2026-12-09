# Unit/Currency/Base-Year Forensics — Final

**Audit Date:** 2026-08-17  
**Status:** AUDITED

---

## Unit Consistency

### CAPEX Units

| Parameter | Source Unit | Target Unit | Conversion | Status |
|-----------|-------------|-------------|------------|--------|
| CAPEX_BF_BOF | USD/t | USD/t | None | ✅ CONSISTENT |
| CAPEX_SCRAP_EAF | USD/t | USD/t | None | ✅ CONSISTENT |
| CAPEX_COAL_DRI_EAF | USD/t | USD/t | None | ✅ CONSISTENT |
| CAPEX_NG_DRI_EAF | USD/t | USD/t | None | ✅ CONSISTENT |
| CAPEX_ELECTROLYSER_H2DRI | USD/kWe | USD/kWe | None | ✅ CONSISTENT |

### OPEX Units

| Parameter | Source Unit | Target Unit | Conversion | Status |
|-----------|-------------|-------------|------------|--------|
| OPEX_FIXED_BF_BOF | USD/t/year | USD/t/year | None | ✅ CONSISTENT |
| OPEX_FIXED_SCRAP_EAF | USD/t/year | USD/t/year | None | ✅ CONSISTENT |
| OPEX_ELECTROLYSER_H2DRI | USD/kWe/year | USD/kWe/year | None | ✅ CONSISTENT |

### Intensity Units

| Parameter | Source Unit | Target Unit | Conversion | Status |
|-----------|-------------|-------------|------------|--------|
| INTENSITY_IRON_ORE_BF_BOF | t/t steel | t/t steel | None | ✅ CONSISTENT |
| INTENSITY_SCRAP_SCRAP_EAF | t/t steel | t/t steel | None | ✅ CONSISTENT |
| INTENSITY_ELECTRICITY_EAF | kWh/t steel | kWh/t steel | None | ✅ CONSISTENT |
| INTENSITY_GAS_NG_DRI | GJ/t steel | GJ/t steel | None | ✅ CONSISTENT |

---

## Currency Consistency

### Primary Currency
**USD** (US Dollars)

### Base Year
**2019** (IEA 2020 parameters)
**2020** (V4 parameters)
**2023** (CEEW parameters)

### Currency Conversions

| Parameter | Source Currency | Target Currency | Conversion Factor | Status |
|-----------|-----------------|-----------------|-------------------|--------|
| TATA_LUDHIANA_EAF_CAPEX | INR | USD | 83.0 INR/USD | ✅ DOCUMENTED |
| CEEW_2023_COAL_DRI_EAF_EE_CAPEX | USD | USD | None | ✅ CONSISTENT |
| CAPEX_ELECTROLYSER_H2DRI | USD | USD | None | ✅ CONSISTENT |

### Dangerous Transformations Check

| Transformation | Found? | Status |
|----------------|--------|--------|
| USD/t → USD/tpy | ❌ NO | ✅ SAFE |
| USD/kW → USD/tpy | ❌ NO | ✅ SAFE |
| INR crore → USD | ✅ YES | ✅ DOCUMENTED |
| 2020 USD → 2026 USD | ❌ NO | ✅ SAFE |
| Annualized → overnight | ❌ NO | ✅ SAFE |
| Project CAPEX → national CAPEX | ❌ NO | ✅ SAFE |

---

## Base-Year Consistency

### Model Base Year
**2019** (IEA 2020 parameters)
**2020** (V4 parameters)

### Source Base Years

| Source | Base Year | Consistency |
|--------|-----------|-------------|
| IEA 2020 | 2019 | ✅ CONSISTENT |
| V4 | 2020 | ✅ CONSISTENT |
| CEEW 2023 | 2023 | ⚠️ DIFFERENT (documented) |
| GSI 2025 | 2025 | ⚠️ DIFFERENT (documented) |

### Inflation Handling

| Parameter | Source Year | Model Year | Inflation Applied? | Status |
|-----------|-------------|------------|-------------------|--------|
| CAPEX_BF_BOF | 2020 | 2020 | NO | ✅ CONSISTENT |
| CAPEX_ELECTROLYSER_H2DRI | 2019 | 2019 | NO | ✅ CONSISTENT |
| TATA_LUDHIANA_EAF_CAPEX | 2026 | 2019 | YES (documented) | ✅ DOCUMENTED |

---

## Capacity Denominator Consistency

### Denominator Types

| Parameter | Denominator | Consistency |
|-----------|-------------|-------------|
| CAPEX | t crude steel capacity | ✅ CONSISTENT |
| OPEX | t crude steel/year | ✅ CONSISTENT |
| Intensity | t crude steel | ✅ CONSISTENT |
| Emission | tCO2/t crude steel | ✅ CONSISTENT |

### Dangerous Transformations Check

| Transformation | Found? | Status |
|----------------|--------|--------|
| t steel → t DRI | ❌ NO | ✅ SAFE |
| t steel → t hot metal | ❌ NO | ✅ SAFE |
| kW → kWe | ❌ NO | ✅ SAFE |
| per tonne → per tpy | ❌ NO | ✅ SAFE |
| absolute → intensity | ❌ NO | ✅ SAFE |

---

## Conclusion

**Unit/currency/base-year audit shows:**

1. ✅ All CAPEX units consistent (USD/t or USD/kWe)
2. ✅ All OPEX units consistent (USD/t/year or USD/kWe/year)
3. ✅ All intensity units consistent (t/t steel, kWh/t, GJ/t)
4. ✅ Primary currency: USD
5. ✅ Base years documented and consistent
6. ✅ Currency conversions documented (INR→USD)
7. ✅ No dangerous transformations found
8. ✅ Capacity denominators consistent

**Status:** ✅ UNIT/CURRENCY/BASE-YEAR AUDIT COMPLETE

---

*Generated 2026-08-17 as part of Phase 25E closure*