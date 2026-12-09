# -*- coding: utf-8 -*-
"""
apply_v1v4_extraction.py — ONE-OFF in-place update of the six canonical
workbooks with indicators extracted from a full read of:
  - NITI Vol.4 "Sectoral Insights: Industry"  (repo pdf soyrces/... (1).pdf, 192 pp)
  - NITI Vol.1 "Scenarios...An Overview"      (sources/national/...Vol1.pdf, 256 pp)

Run:  python extracted_data/apply_v1v4_extraction.py   (from reference_data_workflow/)

This script does NOT rebuild schemas; it appends REAL rows to existing sheets,
updates specific cells of existing rows (scenario register, gap GAP-REAL-001,
source-register notes for REF-001/REF-004), and preserves all styling.
Full-text page-marked dumps used as reading evidence:
  extracted_data/VOL4_fulltext_pypdf.txt, extracted_data/VOL1_fulltext_pypdf.txt
"""
import os
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Border, Side

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def headers_of(ws):
    return [c.value for c in next(ws.iter_rows(min_row=1, max_row=1))]


def sheet_rows(ws):
    out = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        if all(v is None for v in row):
            continue
        out.append(row)
    return out


def append_row(ws, values):
    hcount = len(headers_of(ws))
    r = ws.max_row + 1
    for j, v in enumerate(values[:hcount], 1):
        c = ws.cell(row=r, column=j, value=v)
        c.border = BORDER
        c.alignment = Alignment(vertical="top", wrap_text=False)
    return r


def find_row(ws, key_col, key_val):
    hs = headers_of(ws)
    j = hs.index(key_col) + 1
    for i in range(2, ws.max_row + 1):
        if ws.cell(row=i, column=j).value == key_val:
            return i, hs
    return None, hs


def set_cell(ws, row_i, header, value):
    hs = headers_of(ws)
    ws.cell(row=row_i, column=hs.index(header) + 1, value=value)


V4 = "REF-004"
V1 = "REF-001"
SC4C, SC4N = "SC-NITIV4-001", "SC-NITIV4-002"
SC1C, SC1N = "SC-NITIV1-001", "SC-NITIV1-002"

# ----------------------------------------------------------------------------
# 1. quant_observations
# ----------------------------------------------------------------------------
dx = load_workbook(os.path.join(ROOT, "data_extraction.xlsx"))
q = dx["quant_observations"]
QH = headers_of(q)

def Q(oid, ref, scen, sector, ind, val, unit, yr, loc, excerpt, caveats,
      tech="all routes", scope="national production (as defined by source model)"):
    append_row(q, [oid, ref, scen, sector, ind, val, unit, None, None, None, None,
                   yr, "India", tech, scope, loc, excerpt, "Complete",
                   "none (value as printed)", caveats, "In review", "REAL"])

V4S = "REF-004 §3.2.1 p.63 (PDF p.91-92)"
V4SRES = "REF-004 §3.2.1 p.66-68 (PDF p.94-96)"
V4C = "REF-004 §3.2.2 p.69 (PDF p.97)"
V4CRES = "REF-004 §3.2.2 p.71-72 (PDF p.99-100)"
V4A = "REF-004 §3.2.3 p.74-77 (PDF p.102-105)"
V4T = "REF-004 §3.2.4 p.79-81 (PDF p.107-109)"
V4F = "REF-004 §3.2.8 p.94-96 (PDF p.122-124)"
V4X = "REF-004 §3.3 p.102-106 (PDF p.130-134)"
V1E = "REF-001 §4.1 p.48 (PDF p.94-95)"
V1I = "REF-001 §5.3 p.86-89 (PDF p.132-135)"

SAME = "single demand S-curve; same production in both scenarios (source: Vol.4 §3.1; Vol.1 §5.3 p.87 'both the scenarios use the same production projections')"

# --- Steel ---
Q("QO-REAL-003", V4, SC4C, "Steel", "crude steel production", 144.29, "Mt", 2024, V4S,
  "'India's total crude steel production is projected to rise from 144.29 Mt in 2024 to 624 Mt by 2050 and 821 Mt by 2070 (see Figure 3.3).'",
  "base year; " + SAME)
Q("QO-REAL-004", V4, SC4C, "Steel", "crude steel production", 624, "Mt", 2050, V4S,
  "same sentence as QO-REAL-003", SAME)
Q("QO-REAL-005", V4, SC4C, "Steel", "crude steel production", 821, "Mt", 2070, V4S,
  "same sentence as QO-REAL-003", SAME)
Q("QO-REAL-006", V4, SC4C, "Steel", "final energy consumption", 69, "Mtoe", 2025, V4SRES,
  "'final energy consumption is projected to rise from 69 Mtoe in 2025 to 251 Mtoe in 2070 (3.6x) under Current Policy Scenario (CPS) and to 155 Mtoe under Net Zero Scenario (NZS) (see Figure 3.4)'",
  "§2.2.1 p.16 prints 68.8 Mtoe for 2025 (rounding variant)")
Q("QO-REAL-007", V4, SC4C, "Steel", "final energy consumption", 251, "Mtoe", 2070, V4SRES,
  "same sentence as QO-REAL-006", "CPS value")
Q("QO-REAL-008", V4, SC4N, "Steel", "final energy consumption", 155, "Mtoe", 2070, V4SRES,
  "same sentence as QO-REAL-006", "NZS value; 'about 38% lower than under CPS'")
Q("QO-REAL-009", V4, SC4C, "Steel", "CO2 emission intensity", 2.54, "tCO2/t crude steel", 2025, V4SRES,
  "'In CPS, emission intensity reduces by 44% in 2050 and 62% by 2070 over 2.54 tonnes CO2/tonne of crude steel in 2025.'",
  "§2.2.1 p.15: 2.54 tCO2/tCS for FY 2023-24 (IEEFA & JMK Research 2023); BF-BOF route average 2.36 tCO2/tcs")
for oid, scen, val, yr in [("QO-REAL-010", SC4C, 44, 2050), ("QO-REAL-011", SC4C, 62, 2070),
                           ("QO-REAL-012", SC4N, 74, 2050), ("QO-REAL-013", SC4N, 95, 2070)]:
    Q(oid, V4, scen, "Steel", "CO2 intensity reduction vs 2025", val, "% reduction vs 2025", yr, V4SRES,
      "same sentence as QO-REAL-009", "percentage as printed; absolute values NOT printed in text (Figure 3.6 chart only)")
Q("QO-REAL-014", V4, SC4N, "Steel", "green hydrogen final energy", 81, "Mtoe", 2070, V4SRES,
  "'Green hydrogen becomes a core energy carrier, reaching 81 Mtoe (over 50% of final energy).'", "NZS")

# --- Cement ---
Q("QO-REAL-015", V4, SC4C, "Cement", "cement production", 451, "Mt", 2025, V4C,
  "'Cement production is projected to increase from 451 Mt in 2025 to 1,590 Mt by 2050, and then gradually level off around 1,985 Mt by 2070 (see Figure 3.7).'",
  "base year; " + SAME + "; §2.2.2 p.21: FY25 actual output 453 Mt (IBEF 2025)")
Q("QO-REAL-016", V4, SC4C, "Cement", "cement production", 1590, "Mt", 2050, V4C,
  "same sentence as QO-REAL-015",
  "Table E1 (p.xxiii) prints 1592 for 2050 — 2 Mt internal difference")
Q("QO-REAL-017", V4, SC4C, "Cement", "final energy consumption", 27, "Mtoe", 2025, V4CRES,
  "'Total final energy use rises from about 27 Mtoe in 2025 to around 86 Mtoe in 2050 and 98 Mtoe in 2070 under Current Policy Scenario, and 81 Mtoe in 2050 and 89 Mtoe in 2070 under Net Zero Scenario (see Figure 3.9).'",
  "§2.2.2 p.22: 18 Mtoe (2020) and 27 Mtoe (2025)")
Q("QO-REAL-018", V4, SC4C, "Cement", "final energy consumption", 86, "Mtoe", 2050, V4CRES, "same sentence as QO-REAL-017", "CPS")
Q("QO-REAL-019", V4, SC4C, "Cement", "final energy consumption", 98, "Mtoe", 2070, V4CRES, "same sentence as QO-REAL-017", "CPS")
Q("QO-REAL-020", V4, SC4N, "Cement", "final energy consumption", 81, "Mtoe", 2050, V4CRES, "same sentence as QO-REAL-017", "NZS")
Q("QO-REAL-021", V4, SC4N, "Cement", "final energy consumption", 89, "Mtoe", 2070, V4CRES, "same sentence as QO-REAL-017", "NZS")
Q("QO-REAL-022", V4, SC4C, "Cement", "CO2 emission intensity", 0.61, "tCO2/t cement", 2025, V4CRES,
  "'In Current Policy Scenario (CPS), intensity is projected to fall by 10% in 2050 and by 21% in 2070 from 0.61 tCO2/t cement in 2025 (see Figure 3.10).'",
  "base year for both scenarios; absolute 2050/2070 intensities NOT printed (chart only)")
for oid, scen, val, yr in [("QO-REAL-023", SC4C, 10, 2050), ("QO-REAL-024", SC4C, 21, 2070),
                           ("QO-REAL-025", SC4N, 26, 2050), ("QO-REAL-026", SC4N, 39, 2070)]:
    Q(oid, V4, scen, "Cement", "CO2 intensity reduction vs 2025", val, "% reduction vs 2025", yr, V4CRES,
      "same sentence as QO-REAL-022; NZS part: 'Under NZS, emission intensity is projected to fall by 26% by 2050 and 39% by 2070 as compared to its value in 2025'",
      "percentage as printed; 'Remaining emissions (majorly process) in NZS will be captured through carbon capture'")

# --- Aluminium ---
Q("QO-REAL-027", V4, SC4C, "Aluminium", "aluminium production", 38, "Mt", 2070, V4A,
  "'Modelling results suggest that per-capita consumption could reach ~23-24 kg by 2070. With this, the total aluminium production in India is projected to reach around 38 million tonnes by 2070 (see Figure 3.12).'",
  SAME + "; 2050 value in Figure 3.12 (chart) only, not in text")
Q("QO-REAL-028", V4, SC4C, "Aluminium", "final energy consumption", 7.2, "Mtoe", 2025, V4A,
  "'Under the Current Policy Scenario (CPS), total final energy use is expected to grow by almost six times from about 7.2 Mtoe in 2025 to 44 Mtoe in 2070. Under the Net Zero Scenario, it would increase five times relative to 2025, reaching 37 Mtoe in 2070, a reduction of 16% compared to CPS'",
  "base year")
Q("QO-REAL-029", V4, SC4C, "Aluminium", "final energy consumption", 44, "Mtoe", 2070, V4A, "same sentence as QO-REAL-028", "CPS")
Q("QO-REAL-030", V4, SC4N, "Aluminium", "final energy consumption", 37, "Mtoe", 2070, V4A, "same sentence as QO-REAL-028", "NZS (-16% vs CPS)")
Q("QO-REAL-031", V4, SC4C, "Aluminium", "CO2 emission intensity", 23.5, "tCO2/t aluminium", 2025, V4A,
  "'From an average intensity of 23.5 tCO2/t aluminium in 2025, the Current Policy Scenario (CPS) reduces emissions intensity by about 36% by 2050 and around 58% by 2070, while NZS could achieve a 58% reduction by 2050 and around 90% by 2070 (see Figure 3.14).'",
  "§2.2.3 p.27: same 23.5 tCO2/t; global average ~16 tCO2/t; 57% of emissions from energy (captive coal), rest process/PFC")
for oid, scen, val, yr in [("QO-REAL-032", SC4C, 36, 2050), ("QO-REAL-033", SC4C, 58, 2070),
                           ("QO-REAL-034", SC4N, 58, 2050), ("QO-REAL-035", SC4N, 90, 2070)]:
    Q(oid, V4, scen, "Aluminium", "CO2 intensity reduction vs 2025", val, "% reduction vs 2025", yr, V4A,
      "same sentence as QO-REAL-031", "percentage as printed; absolutes in Figure 3.14 chart only")

# --- Textile ---
Q("QO-REAL-036", V4, SC4C, "Textiles", "textile (fibre) production", 8, "Mt", 2020, V4T,
  "'total fibre production is projected to increase from around 8 million tonnes (Mt) in 2020 to 53 Mt by 2050 and 61 Mt by 2070 (see Figure 3.15)'",
  "FIBRE basis; " + SAME)
Q("QO-REAL-037", V4, SC4C, "Textiles", "textile (fibre) production", 53, "Mt", 2050, V4T, "same sentence as QO-REAL-036", "fibre basis")
Q("QO-REAL-038", V4, SC4C, "Textiles", "textile (fibre) production", 61, "Mt", 2070, V4T, "same sentence as QO-REAL-036", "fibre basis")
Q("QO-REAL-039", V4, SC4C, "Textiles", "final energy consumption", 7.8, "Mtoe", 2025, V4T,
  "'Total final energy use increases from about 7.8 Mtoe in 2025 to 5.4 times under Current Policy Scenario (CPS) versus 4.5 times under Net Zero Scenario (NZS) by 2070 (see Figure 3.16).'",
  "§2.2.5 p.32: 6.6 Mtoe (2020) → 8 Mtoe (2025); absolute 2070 Mtoe NOT printed (chart only)")
Q("QO-REAL-040", V4, SC4C, "Textiles", "final energy multiple of 2025", 5.4, "x 2025 level", 2070, V4T, "same sentence as QO-REAL-039", "CPS")
Q("QO-REAL-041", V4, SC4N, "Textiles", "final energy multiple of 2025", 4.5, "x 2025 level", 2070, V4T, "same sentence as QO-REAL-039", "NZS")
for oid, scen, val, yr, cav in [
        ("QO-REAL-042", SC4C, 41, 2050, "CPS: 'reduces by around 41% by 2050 and about 66% by 2070 over 2025 levels'"),
        ("QO-REAL-043", SC4C, 66, 2070, "CPS: same sentence"),
        ("QO-REAL-044", SC4N, 64, 2050, "NZS: 'the reduction reaches 64% by 2050'"),
        ("QO-REAL-045", SC4N, 100, 2070, "NZS: 'effectively 100% by 2070, approaching Net Zero emissions per tonne of textile output'")]:
    Q(oid, V4, scen, "Textiles", "CO2 intensity reduction vs 2025", val, "% reduction vs 2025", yr, V4T,
      cav, "2025 BASE INTENSITY NOT STATED IN TEXT (Figure 3.17 chart only, y-axis 0-6 tCO2/t)")

# --- Fertiliser ---
Q("QO-REAL-046", V4, SC4C, "Fertiliser", "urea production", 31.41, "Mt", "2023-24 (FY)", V4F,
  "'Production of urea, DAP and complex fertilisers during 2023-24 was 31.41 Mt, 4.29 Mt, and 9.54 Mt, respectively.'", "actual; base for projections")
Q("QO-REAL-047", V4, SC4C, "Fertiliser", "DAP production", 4.29, "Mt", "2023-24 (FY)", V4F, "same sentence as QO-REAL-046", "actual")
Q("QO-REAL-048", V4, SC4C, "Fertiliser", "complex fertiliser production", 9.54, "Mt", "2023-24 (FY)", V4F, "same sentence as QO-REAL-046", "actual")
Q("QO-REAL-049", V4, SC4C, "Fertiliser", "final energy consumption", 19, "Mtoe", 2025, V4F,
  "'Under the Current Policy Scenario (CPS), total final energy consumption by fertiliser would rise from 19 Mtoe in 2025 to about 25 Mtoe (treating green hydrogen and captive electricity consumption as part of fuel rather than energy required to generate them) in 2070 (Figure 3.29). Under the Net Zero Scenario (NZS), energy demand in 2070 would be lower..., reaching around 23.5 Mtoe in 2070.'",
  "boundary note: GH2 and captive electricity counted as fuel, not as energy used to generate them")
Q("QO-REAL-050", V4, SC4C, "Fertiliser", "final energy consumption", 25, "Mtoe", 2070, V4F, "same sentence as QO-REAL-049", "CPS")
Q("QO-REAL-051", V4, SC4N, "Fertiliser", "final energy consumption", 23.5, "Mtoe", 2070, V4F, "same sentence as QO-REAL-049", "NZS")
Q("QO-REAL-052", V4, SC4C, "Fertiliser", "CO2 emission intensity", 0.56, "tCO2/t fertiliser", 2025, V4F,
  "'Considering this sink of CO2 during the urea production process, the average emission intensity of fertiliser production is estimated at around ~0.56 t CO2/t of fertiliser production (Figure 3.30).'",
  "NET of urea CO2 uptake (0.73 tCO2/t urea, QO-REAL-055); basis: per tonne of fertiliser production")
Q("QO-REAL-053", V4, SC4C, "Fertiliser", "CO2 intensity reduction vs 2025", 32, "% reduction vs 2025", 2050, V4F,
  "'Under the Current Policy Scenario (CPS), emissions intensity would decrease by about 32% by 2050... This reduction would deepen substantially to 88% by 2070'", "CPS")
Q("QO-REAL-054", V4, SC4C, "Fertiliser", "CO2 intensity reduction vs 2025", 88, "% reduction vs 2025", 2070, V4F, "same sentence as QO-REAL-053", "CPS; NZS: 'could shift to a net sink' — no % printed")
Q("QO-REAL-055", V4, SC4C, "Fertiliser", "CO2 utilised as feedstock (urea synthesis)", 0.73, "tCO2/t urea", "2025 (study assumption)", V4F,
  "'resulting in the utilisation of approximately 0.73 tCO2/t urea produced (as considered in this study)'", "study assumption for the urea CO2 sink")

# --- Cross-sector (Vol.4 §3.3) ---
Q("QO-REAL-056", V4, SC4C, "Cross-sector", "industry final energy consumption", 369, "Mtoe", 2025, V4X,
  "'India's industry sector consumed about 302 Mtoe of energy in 2020 and 369 Mtoe in 2025'; Table 3.10 prints 370 for 2025",
  "internal variant: 369 vs 370 (Table 3.10); Vol.1 §5.3 prints 369")
for oid, scen, val, yr in [("QO-REAL-057", SC4C, 980, 2050), ("QO-REAL-058", SC4C, 1150, 2070),
                           ("QO-REAL-059", SC4N, 890, 2050), ("QO-REAL-060", SC4N, 980, 2070)]:
    Q(oid, V4, scen, "Cross-sector", "industry final energy consumption", val, "Mtoe", yr, V4X,
      "'In Current Policy Scenario (CPS), final energy demand increases from 370 Mtoe in 2025 to 980 Mtoe in 2050 and 1150 Mtoe by 2070... In Net Zero Scenario (NZS)... 890 Mtoe by 2050 (~10% lower) and 980 Mtoe by 2070 (15% lower)'; Table 3.10 Total Energy Demand row",
      "CPS" if scen == SC4C else "NZS")
for oid, scen, val, yr in [("QO-REAL-061", SC4C, 8.4, 2050), ("QO-REAL-062", SC4C, 24, 2070),
                           ("QO-REAL-063", SC4N, 22, 2050), ("QO-REAL-064", SC4N, 42, 2070)]:
    Q(oid, V4, scen, "Cross-sector", "industry green hydrogen demand", val, "Mt", yr, "REF-004 §3.3 p.104 (PDF p.132)",
      "'Under the Current Policy Scenario (CPS), green hydrogen would grow... demand reaches 8.4 Mt in 2050, and 24 Mt in 2070... In Net Zero Scenario (NZS)... Demand rises to 22 Mt in 2050, and 42 Mt in 2070'",
      "CONFLICTS with Vol.1 §5.3 (CPS 5/19 Mt; NZS 17.4/35 Mt) — see GAP-REAL-003")
Q("QO-REAL-065", V4, SC4N, "Cross-sector", "CCUS deployment (NZS)", 100, "MtCO2/yr", 2050, "REF-004 §3.3 p.105-106 (PDF p.133-134)",
  "'rising from pilot volumes in the 2030s to around 100 MtCO2/yr in 2050, then expanding with CO2 hubs, pipelines, and saline storage to roughly 1,000 MtCO2/yr in 2070'",
  "CONFLICTS with Vol.1 §5.3 ('~35 MtCO2/yr by 2050') — see GAP-REAL-003; Table E1 prints '~1000' for 2070")
Q("QO-REAL-066", V4, SC4N, "Cross-sector", "CCUS deployment (NZS)", 1000, "MtCO2/yr", 2070, "REF-004 §3.3 p.105-106 (PDF p.133-134)",
  "same sentence as QO-REAL-065", "Table E1 prints '~1000'")
Q("QO-REAL-067", V4, SC4N, "Cross-sector", "cumulative investment requirement (NZS)", 6.1, "USD trillion (2025-2070)", 2070, "REF-004 §3.3 p.106 (PDF p.134)",
  "'By 2070, under the Net Zero Scenario, the industry sector alone will require cumulative investments of around USD 6.1 trillion, of which roughly USD 2.2 trillion is needed before 2050 and another USD 3.9 trillion after 2050'",
  "industry only; economy-wide NZS 22.7tn / CPS 14.7tn per Vol.1 Exec p.xxx")
Q("QO-REAL-068", V4, SC4C, "Cross-sector", "cumulative investment requirement (CPS)", 3.4, "USD trillion (2025-2070)", 2070, "REF-004 §3.3 p.106 (PDF p.134)",
  "'Current Policy Scenario (CPS) finance requirements are nearly half those under Net Zero Scenario (NZS), at USD 3.4 trillion by 2070'", "industry only")
Q("QO-REAL-069", V4, SC4N, "Cement", "clinker avoided via SCM", 100, "Mt/yr", 2070, "REF-004 §3.3 p.105 (PDF p.133)",
  "'At an output of 1,958 Mt in 2070, nearly 100 Mt of clinker would be avoided annually through higher use of SCM (slag, calcined clay, pozzolans, limestone).'",
  "NOTE: prints 1,958 Mt here vs 1,985 Mt in §3.2.2/Table E1 — internal variant (GAP-REAL-003)")

# --- Vol.1 national / sector base-year rows ---
for oid, val, yr, ind in [("QO-REAL-070", 688, 2025, "final energy demand (all sectors)"),
                          ("QO-REAL-071", 1617, 2050, "final energy demand (all sectors)"),
                          ("QO-REAL-072", 1811, 2070, "final energy demand (all sectors)")]:
    Q(oid, V1, SC1C, "Cross-sector", ind, val, "Mtoe", yr, V1E,
      "'India's final energy demand is projected to grow from 688 Mtoe in 2025 (estimated) to 1,617 Mtoe by 2050 and 1,811 Mtoe by 2070 under Current Policy Scenario'",
      "CPS" if oid != "QO-REAL-070" else "base year; Exec Table E2 prints 1620/1810 (rounding variants)")
for oid, val, yr in [("QO-REAL-073", 1381, 2050), ("QO-REAL-074", 1465, 2070)]:
    Q(oid, V1, SC1N, "Cross-sector", "final energy demand (all sectors)", val, "Mtoe", yr, V1E,
      "'Under Net Zero Scenario, this trajectory is moderated, with final energy demand reaching 1,381 Mtoe in 2050 and 1,465 Mtoe by 2070, a reduction of 19% compared to CPS in 2070'", "NZS")
Q("QO-REAL-075", V1, SC1N, "Cross-sector", "CCUS deployment (NZS)", 35, "MtCO2/yr", 2050, V1I,
  "'In the NZS, carbon capture scales as the last-mile lever: rising from pilot volumes in 2035 to around ~35 MtCO2/yr by 2050, then expanding with CO2 hubs, pipelines, and saline storage to roughly ~1,000 MtCO2/yr by 2070'",
  "CONFLICTS with Vol.4 §3.3 ('around 100 MtCO2/yr in 2050') — see GAP-REAL-003")
Q("QO-REAL-076", V1, SC1N, "Cross-sector", "industry green hydrogen demand", 35, "Mt", 2070, V1I,
  "'In the NZS, GH2 becomes a core decarbonisation fuel. Industrial hydrogen demand rises to 17.4 Mt in 2050 and 35 Mt in 2070, almost double that under CPS.'",
  "CONFLICTS with Vol.4 §3.3 (42 Mt NZS 2070); Vol.1 §4.4.1 p.62 separately says '50 Mt demand by 2070' for industry GH2 — three variants")
Q("QO-REAL-077", V1, SC1C, "Cross-sector", "industry green hydrogen demand", 19, "Mt", 2070, V1I,
  "'In the CPS, GH2 grows as a supplement to fossil-fuel based production routes. Total demand is projected to reach about 5 Million Tonne (M)t in 2050 and 19 Mt in 2070.'",
  "CONFLICTS with Vol.4 §3.3 (24 Mt CPS 2070)")
Q("QO-REAL-078", V1, SC1C, "Cross-sector", "industry final energy consumption", 1147, "Mtoe", 2070, V1I,
  "'Under Current Policy Scenario (CPS), industrial energy consumption is projected to rise from 369 Mtoe in 2025 to 1,147 Mtoe by 2070, a three-fold increase'",
  "THREE variants: Vol.1 text 1,147; Vol.1 Figure 5.10 chart label 1,240; Vol.4 Table 3.10 1,150 — see GAP-REAL-003")
BASE = "REF-001 §5.3.1 p.86 (PDF p.132)"
BEX = "'In 2023, the production in various industrial segments was: Steel-120 MT, Cement-360 MT, Aluminium-5.4 MT, Textiles-7.46 MT, Fertilisers-38 MT, Chlor-alkali-6.54 MT, Ethylene-6.41 MT, and Paper & Pulp-22.43 MT.'"
BCAV = "Vol.1 Exec Summary Table E1 (p.xxvii) prints Steel 127 Mt and Cement 391 Mt for 2023 — internal inconsistency (GAP-REAL-003); Vol.4 model bases differ (steel 144.29 Mt 2024; cement 451 Mt 2025)"
Q("QO-REAL-079", V1, SC1C, "Steel", "crude steel production", 120, "Mt", 2023, BASE, BEX, BCAV)
Q("QO-REAL-080", V1, SC1C, "Cement", "cement production", 360, "Mt", 2023, BASE, BEX, BCAV)
Q("QO-REAL-081", V1, SC1C, "Aluminium", "aluminium production", 5.4, "Mt", 2023, BASE, BEX, BCAV)
Q("QO-REAL-082", V1, SC1C, "Textiles", "textile (fibre) production", 7.46, "Mt", 2023, BASE, BEX, BCAV)
Q("QO-REAL-083", V1, SC1C, "Fertiliser", "fertiliser production (major products)", 38, "Mt", 2023, BASE, BEX, BCAV)

# ----------------------------------------------------------------------------
# 2. assumptions
# ----------------------------------------------------------------------------
a = dx["assumptions"]

def A(aid, ref, scen, topic, wording, value, unit, sector, period, loc, clarity, interp):
    append_row(a, [aid, ref, scen, topic, wording, value, unit, sector, "India", period,
                   loc, clarity, interp, "In review", "REAL"])

A("AS-REAL-002", V4, SC4C, "clinker ratio",
  "Table 3.2 CPS: 'Average clinker-to-cement ratio declines moderately from about 0.67 in 2024 to 0.6 by 2070'; NZS: 'falls to 0.55 by 2070, global best... large-scale deployment of low-clinker binders such as LC3'",
  "0.67 (2024) -> 0.60 by 2070 (CPS) / 0.55 by 2070 (NZS)", "t clinker/t cement", "Cement", "2024-2070",
  "REF-004 Table 3.2 p.71 (PDF p.99); Figure 3.36 p.105", "Clear",
  "matches Table E1 (0.65/0.60 CPS; 0.62/0.55 NZS) and Vol.1 §5.3")
A("AS-REAL-003", V4, SC4C, "CCUS deployment",
  "Table 3.2: CPS 'Only pilot projects are considered'; NZS 'CCUS is deployed at scale from the 2040s onward, capturing process CO2 from large kilns by 2070'",
  "CPS: pilots only; NZS: at scale from 2040s", "n/a", "Cement", "to 2070",
  "REF-004 Table 3.2 p.71 (PDF p.99)", "Clear", "consistent with §3.1: CCUS not embedded in baseline technology mix; sized as residual-gap closure")
A("AS-REAL-004", V4, SC4C, "specific energy consumption (cement)",
  "Table 3.2: CPS 'only 2% improvement... through increased use of Waste Heat Recovery'; NZS '8% improvement in SEC enabling through... advanced precalciner designs, full WHR coverage, oxy-fuel kilns'",
  "CPS: -2%; NZS: -8% (vs 2025)", "% SEC improvement", "Cement", "2025-2070",
  "REF-004 Table 3.2 p.71 (PDF p.99)", "Clear", "§2.2.2 baseline: ~3.1 GJ/t thermal + 50-80 kWh/t electricity")
A("AS-REAL-005", V4, SC4C, "captive/grid electricity (cement)",
  "Table 3.2: captive share CPS 52% (2025) -> 50% (2070); NZS 52% -> 34% (2050) -> 20% (2070); captive coal 90% (2025) -> 52% (2050) -> 40% (2070) CPS; NZS coal 20% (2050), phased out by 2070",
  "see wording", "% of electricity", "Cement", "2025-2070",
  "REF-004 Table 3.2 p.71 (PDF p.99)", "Clear", "faithful transcription")
A("AS-REAL-006", V4, SC4C, "steel scenario assumptions",
  "Table 3.1: BF-BOF dominant till 2050 (CPS) / till 2040, no addition after 2060, remaining BF-BOF w/ CCS (NZS); H2-DRI commercialisation 2035 (CPS) / 2030 (NZS); SEC -12%/-23% by 2050/2070 (CPS) vs -24%/-35-38% (NZS) vs 2025; captive 64%->50%/35%; captive coal 93%->40% (CPS 2070) / phased out (NZS); scrap flat 20% (CPS) / 20%->30%->40% (NZS)",
  "see wording", "various", "Steel", "2025-2070",
  "REF-004 Table 3.1 p.65 (PDF p.93)", "Clear",
  "steel scrap 2025 baseline inconsistent across series: 20% (Table 3.1) / 21% (§2.2.1) / 22% (Fig 3.36, 2020) / 18% (Vol.1 §5.3)")
A("AS-REAL-007", V4, SC4C, "aluminium scenario assumptions",
  "Table 3.3: scrap flat 30% (CPS) / 30%->40% by 2070 (NZS); inert anodes NZS only; SEC +7.5% (CPS) / +15% (NZS) improvement vs 2025; captive 80%->74%/70% (CPS) vs 80%->57%/40% (NZS); captive coal 99%->40% (CPS 2070) / phase-out (NZS); text p.77: NZS captive 2050 = 80% non-fossil (80% RE + 20% nuclear), 2070 = 100% non-fossil (70% RE + 30% nuclear SMRs)",
  "see wording", "various", "Aluminium", "2025-2070",
  "REF-004 Table 3.3 p.76 (PDF p.104) + p.77", "Clear", "faithful transcription")
A("AS-REAL-008", V4, SC4C, "textile scenario assumptions",
  "Table 3.4: MMF share 27% (2023) -> 70% by 2070 (both scenarios; global MMF ~72% in 2022); cotton yield x3 from 450-500 kg/ha; SEC +20% (CPS) / +27% (NZS) improvement vs 2025; thermal electrification via heat pumps/electric boilers (NZS); captive 35%->30% (CPS) / 20% (NZS) by 2070; captive coal 80%->40% (CPS 2070) / 0% (NZS 2070)",
  "see wording", "various", "Textiles", "2025-2070",
  "REF-004 Table 3.4 p.80 (PDF p.108)", "Clear", "MMF shift applies to BOTH scenarios (shared demand-side assumption)")
A("AS-REAL-009", V4, SC4C, "fertiliser scenario assumptions",
  "Table 3.8: SEC +0.4%/yr to 2070 (CPS); NZS +0.6%/yr until reaching CPS-2070 value then saturates; green H2 uptake limited until after 2040 then 70% by 2070 (CPS) vs near 90% by 2070 with strong uptake from 2030 (NZS); captive ~70% of electricity in 2070 both; captive non-fossil 60% (CPS) / 100% (NZS) by 2070",
  "see wording", "various", "Fertiliser", "2025-2070",
  "REF-004 Table 3.8 p.94-95 (PDF p.122-123)", "Clear", "faithful transcription")
A("AS-REAL-010", V4, SC4C, "grid emission factor",
  "Annexure III Table III.1 (kgCO2/kWh): 2020: 0.713; 2025: 0.710; 2050 CPS 0.328 / NZS 0.257; 2070 CPS 0.067 / NZS 0.000",
  "0.713 (2020); 0.710 (2025); CPS 0.328 (2050) / 0.067 (2070); NZS 0.257 (2050) / 0.000 (2070)",
  "kgCO2/kWh", "Cross-sector", "2020-2070",
  "REF-004 Annexure III p.126 (PDF p.154); identical values in Vol.1 Figure 4.13 p.61", "Clear",
  "consistent with ITL/CEA 0.72 kgCO2/kWh base; corrects earlier register note '0-0.23 by 2070'")
A("AS-REAL-011", V4, SC4C, "IPPU emission factors",
  "Table II.1: Cement 0.5292 tCO2/t clinker; Aluminium (prebaked) 1.6 tCO2/t + 1.45 kg CF4/t + 0.44 kg C2F6/t; Soda ash 0.323 tCO2/t; Ethylene naphtha route 1.73 / ethane route 0.76 tCO2/t",
  "see wording", "tCO2 per tonne product", "Cross-sector", "study assumption",
  "REF-004 Annexure II p.125 (PDF p.153)", "Clear", "IPCC Tier 2/3 basis per §3.1; AR5 GWP")
A("AS-REAL-012", V4, SC4C, "cement product composition",
  "Table IV.1 % clinker: OPC 90%, PPC 60%, PSC 25%, PCC 25%, LC3 50% (with 30% calcined clay, 15% low-grade limestone, 5% gypsum)",
  "see wording", "% mix", "Cement", "study assumption",
  "REF-004 Annexure IV p.127 (PDF p.155)", "Clear", "LC3 per BIS IS 18189:2023")
A("AS-REAL-013", V4, SC4C, "fertiliser demand methodology",
  "Annexure V: fertiliser use derived from food-grain requirement; response ratio 1:5.4 (2023-24) -> 1:10 by 2070; NPK use ratio 10.9:4.4:1 (2023-24) -> 4:2:1 by 2047, constant to 2070; nutrient demand (Table V.1): 30.6 Mt (2023-24) -> 49.8 (2049-50) -> 60.1 Mt (2069-70) [N 20.5->34.3; P2O5 8.3->17.2; K2O 1.9->8.6]",
  "see wording", "Mt nutrients", "Fertiliser", "2023-24 to 2069-70",
  "REF-004 Annexure V p.128-129 (PDF p.156-157)", "Clear",
  "NUTRIENT basis — do not compare directly with product-tonne figures without conversion")
A("AS-REAL-014", V4, SC4C, "macroeconomic projections",
  "Table I.1: Population 1347 (2020), 1411 (2025), 1596 (2050), 1621 (2075*); Real GDP growth 7% avg (2025-2050), 3.6% avg (2050-2070)",
  "see wording", "millions / % p.a.", "Cross-sector", "2020-2075",
  "REF-004 Annexure I p.124 (PDF p.152)", "Clear",
  "*table header prints 2075 (not 2070) — anomaly; Vol.1 §3.3.1: peak 1.62bn mid-2060s, ~1.6bn by 2070")
A("AS-REAL-015", V1, SC1C, "circularity baselines (Vol.1)",
  "Vol.1 §5.3 p.88-89: steel scrap/EAF share 18% (2025) -> 40% by 2070; aluminium secondary share 31% (2025) -> 40%; clinker ratio 0.67 (2024) -> 0.60 CPS / 0.55 NZS by 2070; cement production 1,985 Mt",
  "see wording", "% / ratio / Mt", "Cross-sector", "2025-2070",
  "REF-001 §5.3 p.88-89 (PDF p.134-135)", "Unclear",
  "steel scrap 2025: 18% here vs 20/21/22% in Vol.4 — inconsistent baselines (GAP-REAL-003); alu secondary 31% vs Vol.4 Table 3.3 30%")
A("AS-REAL-016", V1, SC1C, "modelling framework (Vol.1)",
  "§2.1: soft-linked framework: LTGM (macro) -> sectoral demand models -> TIMES (least-cost optimisation) + IESS; power via NITI TIMES + CEA ORDENA; CGE for macro feedback; §5.3 p.87: 'both the scenarios use the same production projections'",
  "TIMES + IESS + ORDENA + CGE + LTGM; identical production across CPS/NZS", "n/a", "Cross-sector", "2025-2070",
  "REF-001 §2.1 pp.24-28 (PDF p.70-74); §5.3 p.87", "Clear",
  "confirms demand-side identity across scenarios (relevant to cement discrepancy)")

# ----------------------------------------------------------------------------
# 3. evidence
# ----------------------------------------------------------------------------
e = dx["evidence"]

def E(eid, ref, scen, linked, loc, file, note, etype, rnotes):
    append_row(e, [eid, ref, scen, linked, loc, file, note, etype, "Verified", rnotes, "REAL"])

D4 = "extracted_data/VOL4_fulltext_pypdf.txt"
D1 = "extracted_data/VOL1_fulltext_pypdf.txt"
E("EV-REAL-004", V4, SC4C, "QO-REAL-015;QO-REAL-016;QO-REAL-017;QO-REAL-022;QO-REAL-023;QO-REAL-026;AS-REAL-002;AS-REAL-003;AS-REAL-004;AS-REAL-005",
  "REF-004 §3.2.2 Cement, pp.69-74 (PDF pp.97-102)", D4 + " (PDF pages 97-102)",
  "Section read in full 2026-09-27. Key verbatim: production '451 Mt in 2025 to 1,590 Mt by 2050, and then gradually level off around 1,985 Mt by 2070'; intensity 'fall by 10% in 2050 and by 21% in 2070 from 0.61 tCO2/t cement in 2025'; NZS '-26% by 2050 and 39% by 2070'.",
  "Page paraphrase", "full section incl. Table 3.2, Figures 3.7-3.10 captions and barriers text")
E("EV-REAL-005", V4, SC4C, "QO-REAL-003;QO-REAL-004;QO-REAL-005;QO-REAL-006;QO-REAL-009;QO-REAL-013;AS-REAL-006",
  "REF-004 §3.2.1 Steel, pp.63-69 (PDF pp.91-97)", D4 + " (PDF pages 91-97)",
  "Section read in full: production 144.29->624->821 Mt; energy 69->251 CPS / 155 NZS Mtoe; intensity 2.54 (2025), CPS -44%/-62%, NZS -74%/-95%; Table 3.1 scenario assumptions.",
  "Page paraphrase", "full section incl. Table 3.1")
E("EV-REAL-006", V4, SC4C, "QO-REAL-027;QO-REAL-028;QO-REAL-031;QO-REAL-034;AS-REAL-007",
  "REF-004 §3.2.3 Aluminium, pp.74-79 (PDF pp.102-107)", D4 + " (PDF pages 102-107)",
  "Section read in full: ~38 Mt by 2070; energy 7.2->44 CPS / 37 NZS Mtoe; intensity 23.5 (2025), CPS -36%/-58%, NZS -58%/-90%; Table 3.3.",
  "Page paraphrase", "full section incl. Table 3.3")
E("EV-REAL-007", V4, SC4C, "QO-REAL-036;QO-REAL-037;QO-REAL-038;QO-REAL-039;QO-REAL-042;QO-REAL-045;AS-REAL-008",
  "REF-004 §3.2.4 Textile, pp.79-82 (PDF pp.107-110)", D4 + " (PDF pages 107-110)",
  "Section read in full: fibre 8 (2020) -> 53 (2050) -> 61 (2070) Mt; energy 7.8 Mtoe (2025) x5.4 CPS / x4.5 NZS; intensity reductions CPS -41%/-66%, NZS -64%/~100%; Table 3.4. 2025 intensity base NOT printed (chart only).",
  "Page paraphrase", "full section incl. Table 3.4")
E("EV-REAL-008", V4, SC4C, "QO-REAL-046;QO-REAL-049;QO-REAL-052;QO-REAL-054;AS-REAL-009;AS-REAL-013",
  "REF-004 §3.2.8 Fertiliser pp.94-97 (PDF pp.122-125) + Annexure V pp.128-129 (PDF pp.156-157)", D4 + " (PDF pages 122-125, 156-157)",
  "Section + annex read in full: products 31.41/4.29/9.54 Mt (2023-24); energy 19->25 CPS / 23.5 NZS Mtoe; intensity ~0.56 tCO2/t (2025) net of 0.73 tCO2/t-urea sink; CPS -32%/-88%; NZS net sink; nutrient demand 30.6->60.1 Mt.",
  "Page paraphrase", "incl. Table 3.8 and Table V.1")
E("EV-REAL-009", V4, SC4C, "QO-REAL-056;QO-REAL-058;QO-REAL-062;QO-REAL-064;QO-REAL-065;QO-REAL-067;QO-REAL-069;AS-REAL-010;AS-REAL-011;AS-REAL-014",
  "REF-004 §3.3 pp.102-110 (PDF pp.130-138) + Annexures I-III pp.124-126 (PDF pp.152-154)", D4 + " (PDF pages 130-138, 152-154)",
  "Read in full: industry energy 370->980/1150 CPS, 890/980 NZS Mtoe (Table 3.10); GH2 8.4/24 CPS, 22/42 NZS Mt; CCUS ~100 (2050) -> ~1,000 (2070) MtCO2/yr NZS; investment 6.1 NZS / 3.4 CPS USDtn; Limitations list (80% PLF, unconstrained scrap, no non-CO2/PFC abatement, non-fuel raw materials excluded).",
  "Page paraphrase", "incl. Table 3.10, Figures 3.34-3.39 text, Limitations and Future Scope")
E("EV-REAL-010", V1, SC1C, "QO-REAL-070;QO-REAL-072;QO-REAL-073;QO-REAL-075;QO-REAL-077;QO-REAL-078;QO-REAL-079;AS-REAL-015;AS-REAL-016",
  "REF-001 §5.3 pp.86-89 (PDF pp.132-135); §4.1 pp.48-49 (PDF pp.94-95); Exec Summary pp.xxv-xxxi (PDF pp.27-35)", D1 + " (PDF pages 27-35, 94-95, 132-135)",
  "Read in full: base production Steel 120/Cement 360/Alu 5.4/Textiles 7.46/Fertiliser 38 Mt (2023); industry energy 369->1,147 CPS Mtoe (text) vs 1,240 (Fig 5.10); GH2 5/19 CPS, 17.4/35 NZS Mt; CCUS ~35 (2050) -> ~1,000 (2070) MtCO2/yr; final energy 688->1,617/1,811 CPS, 1,381/1,465 NZS Mtoe; Exec Table E1 Steel 127/Cement 391 Mt (2023).",
  "Page paraphrase", "Exec Tables E1-E3 also capture urbanisation 37%->65%, GDP USD 4.18tn (2025) -> 30tn (2047)")

# ----------------------------------------------------------------------------
# 4. assumption_comparison — extracted vs repo values
# ----------------------------------------------------------------------------
ac = load_workbook(os.path.join(ROOT, "assumption_comparison.xlsx"))
cmp_ws = ac["assumption_comparison"]

def C(cid, topic, ref, scen, sector, wording, cat, valdesc, unit, period, boundary,
      status, diff, eid, loc, notes):
    append_row(cmp_ws, [cid, topic, ref, scen, "National", sector, wording, cat, valdesc,
                        unit, period, boundary, status, diff, eid, loc, notes, "In review", "REAL"])

C("CMP-REAL-004", "steel production 2024/2050/2070", V4, SC4C, "Steel",
  "Vol.4 §3.2.1: 144.29 Mt (2024) -> 624 (2050) -> 821 (2070)", "steel production",
  "144.29 / 624 / 821", "Mt", "2024/2050/2070", "national crude steel production",
  "Comparable",
  "MATCH: sectors.ts vol4.demand {2024:144, 2050:624, 2070:821} and PROJECT_STATE.md §8 (144.29/624/821) agree with the printed text.",
  "EV-REAL-005", "REF-004 §3.2.1 p.63", "no conflict; single S-curve shared by CPS/NZS")
C("CMP-REAL-005", "steel CO2 intensity", V4, SC4C, "Steel",
  "Vol.4: base 2.54 tCO2/t (2025); CPS -44% (2050) / -62% (2070); NZS -74% / -95%",
  "steel CO2 intensity", "base 2.54; reductions 44/62/74/95 %", "tCO2/t; % vs 2025", "2025-2070",
  "crude-steel basis, sector average",
  "Not comparable",
  "sectors.ts {cps 2024:2.5347, 2050:1.4224, 2070:0.9652; nzs 0.6604/0.127} is CONSISTENT with the printed percentages (2.54x0.56=1.42; x0.38=0.97; x0.26=0.66; x0.05=0.127). PROJECT_STATE.md §8 (CPS 2050:2.20, 2070:2.05; NZS 1.40/0.25) matches NEITHER Vol.4 nor sectors.ts — provenance unknown; no reconciliation made.",
  "EV-REAL-005", "REF-004 §3.2.1 p.68", "PROJECT_STATE steel intensities flagged for human verification")
C("CMP-REAL-006", "cement production trajectory", V4, SC4C, "Cement",
  "Vol.4 §3.2.2 (read in full): 451 (2025) -> 1,590 (2050) -> ~1,985 (2070) Mt; Table E1: 1592/1985; §3.3: 1,958",
  "cement production", "451 / 1590 (1592) / 1985 (1958)", "Mt", "2025/2050/2070",
  "national cement production, single S-curve, both scenarios",
  "Not comparable",
  "sectors.ts {2024:395, 2050:1550, 2070:1900} matches NONE of the printed Vol.4 values despite citing 'Ch. 3.2' — the citation is now definitively inconsistent with the section text. PROJECT_STATE.md {2024:390, CPS-2070 ~800, NZS-2070 ~700} also matches nothing. Provenance of all repo figures remains unknown; GAP-REAL-001 stands, now with stronger evidence.",
  "EV-REAL-004", "REF-004 §3.2.2 p.69; Table E1 p.xxiii; §3.3 p.105",
  "also: Vol.4 internal variants 1590/1592 and 1985/1958 recorded, not reconciled")
C("CMP-REAL-007", "cement CO2 intensity", V4, SC4C, "Cement",
  "Vol.4: base 0.61 tCO2/t (2025); CPS -10%/-21%; NZS -26%/-39%",
  "cement CO2 intensity", "base 0.61; reductions 10/21/26/39 %", "tCO2/t; % vs 2025", "2025-2070",
  "per tonne cement, incl. process emissions",
  "Not comparable",
  "Derived from printed percentages: CPS 0.55 (2050) / 0.48 (2070); NZS 0.45 / 0.37. sectors.ts {cps 0.52/0.40; nzs 0.35/0.08} and PROJECT_STATE.md {cps-2070 0.52; nzs-2070 0.12} differ from the percentages AND from each other. NZS-2070 has three candidate values (0.37 derived / 0.08 sectors.ts / 0.12 PROJECT_STATE). No value chosen.",
  "EV-REAL-004", "REF-004 §3.2.2 p.72-73",
  "Vol.4 notes remaining NZS process emissions are CCUS-abated — boundary of 'intensity incl. capture or not' needs confirmation")
C("CMP-REAL-008", "aluminium production", V4, SC4C, "Aluminium",
  "Vol.4 §3.2.3: ~23-24 kg/capita and ~38 Mt by 2070; 2050 in Figure 3.12 (chart) only",
  "aluminium production", "38 (2070)", "Mt", "2070", "national aluminium production",
  "Partially comparable",
  "2070: 38 Mt MATCHES sectors.ts 38.0. 2050: unverifiable from text (chart only) vs sectors.ts 29.0. 2024 base: sectors.ts 4.5 vs PROJECT_STATE 4.1 vs Vol.1 §5.3.1 5.4 Mt (2023) — inconsistent bases, unresolved.",
  "EV-REAL-006", "REF-004 §3.2.3 p.74-75", "chart digitisation of Fig 3.12 would settle the 2050 value")
C("CMP-REAL-009", "aluminium CO2 intensity", V4, SC4C, "Aluminium",
  "Vol.4: base 23.5 tCO2/t (2025); CPS -36%/-58%; NZS -58%/-90%",
  "aluminium CO2 intensity", "base 23.5; reductions 36/58/58/90 %", "tCO2/t; % vs 2025", "2025-2070",
  "per tonne aluminium, incl. PFCs (CF4/C2F6) per Annexure II",
  "Not comparable",
  "sectors.ts {base 15.828; cps 6.5/4.2; nzs 2.8/0.4} inconsistent with printed percentages and with the 23.5 base. PROJECT_STATE {cps-2070 8.5; nzs-2070 1.2} also differs. Three mutually inconsistent repo sets; none matches Vol.4 text.",
  "EV-REAL-006", "REF-004 §3.2.3 p.77", "sectors.ts aluminium citation 'Ch. 3.3' does not exist (results are §3.2.3) — see GAP-REAL-002")
C("CMP-REAL-010", "textile production", V4, SC4C, "Textiles",
  "Vol.4 §3.2.4: 8 Mt (2020) -> 53 (2050) -> 61 (2070), fibre basis",
  "textile production", "8 / 53 / 61", "Mt (fibre)", "2020/2050/2070",
  "national fibre production",
  "Partially comparable",
  "2050/2070 MATCH sectors.ts {53, 61}. 2024: sectors.ts prints 19 — unsupported by any located Vol.4 text (source: 8 Mt in 2020; Vol.1: 7.46 Mt in 2023; PROJECT_STATE: 7.5). Possible fabric-vs-fibre unit mismatch; unresolved.",
  "EV-REAL-007", "REF-004 §3.2.4 p.79", "sectors.ts textile citation 'Ch. 3.4' does not exist (§3.2.4)")
C("CMP-REAL-011", "textile CO2 intensity", V4, SC4C, "Textiles",
  "Vol.4: CPS -41% (2050) / -66% (2070); NZS -64% / ~-100% vs 2025; 2025 base NOT printed",
  "textile CO2 intensity", "reductions 41/66/64/~100 %; base not printed", "% vs 2025", "2025-2070",
  "per tonne textile output",
  "Needs review",
  "sectors.ts base 3.3323 unverifiable against text (chart y-axis only, 0-6). If base ~3.3-3.5, sectors.ts {cps 2.1/1.4; nzs 0.9/0.12} is broadly consistent with the printed percentages but not exactly derivable; PROJECT_STATE {cps-2070 2.1; nzs-2070 0.3} differs from sectors.ts. Requires chart read or NITI data annex to settle.",
  "EV-REAL-007", "REF-004 §3.2.4 p.81", "sectors.ts citation 'Ch. 3.4' does not exist (§3.2.4)")
C("CMP-REAL-012", "fertiliser production and units", V4, SC4C, "Fertiliser",
  "Vol.4: products 2023-24: urea 31.41 / DAP 4.29 / complex 9.54 Mt; Annexure V nutrients: 30.6 (2023-24) -> 49.8 (2049-50) -> 60.1 Mt (2069-70)",
  "fertiliser production", "products 45.24 total (2023-24); nutrients 30.6/49.8/60.1", "Mt products; Mt nutrients", "2023-24 to 2069-70",
  "products (urea/DAP/complex) vs nutrients (N+P2O5+K2O) — DIFFERENT bases",
  "Not comparable",
  "sectors.ts {2024:30.5, 2050:55, 2070:70}: 30.5 approximates the NUTRIENT total (30.6) but 55/70 match neither the nutrient pathway (49.8/60.1) nor any printed product figure (Figure 3.28 is chart-only). PROJECT_STATE '14 Mt N (2024)' matches nothing extracted. Unit basis must be pinned down before any comparison; no conversion applied.",
  "EV-REAL-008", "REF-004 §3.2.8 p.94; Annexure V Table V.1",
  "sectors.ts fertiliser citation 'Ch. 3.5' does not exist (§3.2.8)")
C("CMP-REAL-013", "fertiliser CO2 intensity", V4, SC4C, "Fertiliser",
  "Vol.4: ~0.56 tCO2/t fertiliser (2025, net of urea sink 0.73 tCO2/t urea); CPS -32% (2050) / -88% (2070); NZS: net sink by 2070",
  "fertiliser CO2 intensity", "base ~0.56; CPS -32%/-88%; NZS net sink", "tCO2/t fertiliser", "2025-2070",
  "per tonne fertiliser production, NET of urea CO2 uptake",
  "Not comparable",
  "sectors.ts {base 2.3489; cps 1.8/1.2; nzs 0.7/0.05} and PROJECT_STATE {cps-2070 1.8; nzs-2070 0.15, 'tCO2/tN'} differ in base, values AND units (per t fertiliser vs per t N; gross vs net of urea sink). Not reconcilable without boundary definitions.",
  "EV-REAL-008", "REF-004 §3.2.8 p.96", "boundary difference (urea sink credit) documented on QO-REAL-052/055")
C("CMP-REAL-014", "grid emission factor", V4, SC4C, "Cross-sector",
  "Annexure III / Vol.1 Fig 4.13: 0.713 (2020), 0.710 (2025); CPS 0.328 (2050) / 0.067 (2070); NZS 0.257 (2050) / 0.000 (2070) kgCO2/kWh",
  "grid EF", "0.713/0.710 -> CPS 0.328/0.067; NZS 0.257/0.000", "kgCO2/kWh", "2020-2070",
  "national grid average",
  "Comparable",
  "ITL/CEA base 0.72 kgCO2/kWh consistent with 2025 value 0.710. Existing scenario-register note '0-0.23 by 2070' was imprecise — corrected to 0.067 (CPS) / 0.000 (NZS).",
  "EV-REAL-009", "REF-004 Annexure III p.126; REF-001 Fig 4.13 p.61", "both volumes agree exactly")
C("CMP-REAL-015", "cross-volume conflicts (Vol.1 vs Vol.4)", V1, SC1C, "Cross-sector",
  "Vol.1 §5.3 vs Vol.4 §3.3: industry GH2 2070 CPS 19 vs 24 Mt, NZS 35 vs 42 Mt; CCUS 2050 NZS ~35 vs ~100 MtCO2/yr; industry energy 2070 CPS 1,147 (V1 text) / 1,240 (V1 Fig 5.10) / 1,150 (V4 Table 3.10) Mtoe",
  "industry GH2; CCUS; industry energy", "see wording", "Mt; MtCO2/yr; Mtoe", "2050/2070",
  "industry sector, both scenarios",
  "Not comparable",
  "Internal inconsistencies between the two NITI volumes (and within Vol.1). Registered as GAP-REAL-003. Values preserved side-by-side; no reconciliation.",
  "EV-REAL-010", "REF-001 §5.3 p.87-89; REF-004 §3.3 p.102-106",
  "candidate explanations: different vintages of the model runs; human sign-off needed on document-of-record")

# ----------------------------------------------------------------------------
# 5. gap_register: update GAP-REAL-001, add GAP-REAL-002/003
# ----------------------------------------------------------------------------
gr = load_workbook(os.path.join(ROOT, "gap_register.xlsx"))
gw = gr["gap_register"]
gi, ghs = find_row(gw, "Gap_ID", "GAP-REAL-001")
assert gi, "GAP-REAL-001 not found"
cur = str(gw.cell(row=gi, column=ghs.index("What_References_Report") + 1).value or "")
set_cell(gw, gi, "What_References_Report", cur +
         " | UPDATE 2026-09-27 (§3.2.2 read in full): text prints a SINGLE S-curve — 451 Mt (2025) -> 1,590 (2050) -> ~1,985 (2070) — with identical production in CPS and NZS (§3.1; Vol.1 §5.3 p.87 'both the scenarios use the same production projections'). Table E1 1592/1985 matches text to rounding; §3.3 prints a third minor variant 1,958.")
cur = str(gw.cell(row=gi, column=ghs.index("What_Appears_Absent") + 1).value or "")
set_cell(gw, gi, "What_Appears_Absent", cur +
         " | UPDATE: remaining unknown is now ONLY the provenance of the repo figures: sectors.ts {2024:395, 2050:1550, 2070:1900} and PROJECT_STATE.md {2024:390, CPS ~800, NZS ~700} — no printed Vol.4 value supports any of them; the 'Ch. 3.2' citation is contradicted by the section text itself.")
cur = str(gw.cell(row=gi, column=ghs.index("Why_Status_Selected") + 1).value or "")
set_cell(gw, gi, "Why_Status_Selected", cur +
         " | UPDATE: status remains 'Unclear' — the discrepancy is real and now text-verified; what each repo figure measures is still unexplained. Chart digitisation of Figure 3.8 was NOT attempted and could not itself explain ~800/~700 (far below any curve point).")
cur = str(gw.cell(row=gi, column=ghs.index("Research_Notes") + 1).value or "")
set_cell(gw, gi, "Research_Notes", cur +
         " | UPDATE 2026-09-27: full evidence chain in CMP-REAL-006/007, EV-REAL-004; QO-REAL-015/016 carry the verified text values.")

append_row(gw, ["GAP-REAL-002", "National", "Cross-sector",
                "sectors.ts vol4 constants not traceable to cited Vol.4 sections",
                "REF-004;REF-022", "SC-NITIV4-001",
                "Vol.4 text (read in full for steel/cement/aluminium/textile/fertiliser results sections) prints values that match sectors.ts for steel only; cement/aluminium-intensity/fertiliser/textile-2024 constants do not match any printed text value (CMP-REAL-006..013).",
                "Page-level provenance of the sectors.ts vol4 demand/intensity blocks: citation strings 'Ch. 3.2/3.3/3.4/3.5' do not correspond to existing section numbers (results live in §3.2.1-3.2.9); values may come from chart digitisation or an earlier draft.",
                "Interpretation gap",
                "EV-REAL-004..008 (verbatim section reads); CMP-REAL-004..013 (value-by-value comparison); sectors.ts L327-336 (steel, matches), L535-543 (cement, conflicts), L737-745 (aluminium, conflicts), L938-946 (textile, partial), L1150-1157 (fertiliser, conflicts)",
                "Unclear",
                "Constants disagree with the cited document's printed text; possible chart-image data cannot be confirmed without digitising Figures 3.8/3.10/3.12/3.14/3.16/3.17/3.28/3.30",
                "High",
                "frontend/anchor values feed model comparisons; wrong provenance undermines calibration claims",
                "steel block matches text exactly, so the file is not uniformly wrong; the other four blocks need re-derivation or source correction",
                "HUMAN REVIEW: identify origin of each vol4 block (git history / chart digitisation / NITI data annex); until then mark sectors.ts constants as unverified against Vol.4",
                "REAL"])

append_row(gw, ["GAP-REAL-003", "National", "Cross-sector",
                "Vol.1 vs Vol.4 (and intra-Vol.1) internal inconsistencies",
                "REF-001;REF-004", "SC-NITIV1-001;SC-NITIV4-001",
                "Industry GH2 2070: CPS 19 (V1 §5.3) vs 24 Mt (V4 §3.3); NZS 35 vs 42 Mt. CCUS 2050 NZS: ~35 (V1) vs ~100 MtCO2/yr (V4). Industry final energy 2070 CPS: 1,147 (V1 text) vs 1,240 (V1 Fig 5.10) vs 1,150 (V4 Table 3.10) Mtoe. Steel scrap 2025 baseline: 18% (V1) / 20% (V4 Table 3.1) / 21% (V4 §2.2.1) / 22% (V4 Fig 3.36, 2020). Vol.1 base-year production: Exec Table E1 127/391 vs §5.3.1 120/360 Mt (2023). Cement 2070: 1,985 (§3.2.2/E1) vs 1,958 (§3.3). Vol.1 industry GH2 2070 also 50 Mt (§4.4.1).",
                "Which figure is authoritative per indicator (edition/vintage of model runs) is not stated in either volume.",
                "Interpretation gap",
                "EV-REAL-009 (Vol.4 §3.3 verbatim); EV-REAL-010 (Vol.1 §5.3/§4.4.1 verbatim); QO-REAL-061..066, 075..078; AS-REAL-006/015",
                "Unclear",
                "Both volumes are the same NITI study; the inconsistencies look like different run vintages between the Feb 2026 volumes, but the documents do not say",
                "High",
                "any anchor taken from the series must pick a document-of-record per indicator",
                "HUMAN REVIEW: choose document-of-record per indicator (likely Vol.4 for industry detail, Vol.1 for economy totals) and record the choice; consider checking NITI errata page",
                "REAL"])

# ----------------------------------------------------------------------------
# 6. research_matrix
# ----------------------------------------------------------------------------
rm = load_workbook(os.path.join(ROOT, "research_matrix.xlsx"))
mw = rm["research_matrix"]

def M(mid, rowdim, coldim, val, unit, ref, scen, oid, comp, mark, notes):
    append_row(mw, [mid, "indicator_by_scenario_year", rowdim, coldim, val, unit,
                    None, None, ref, scen, oid, comp, mark, notes])

M("MX-REAL-002", "steel production", "2070", 821, "Mt", V4, SC4C, "QO-REAL-005", "Comparable", "Reported",
  "matches sectors.ts vol4.demand and PROJECT_STATE.md §8 (CMP-REAL-004)")
M("MX-REAL-003", "steel production", "2050", 624, "Mt", V4, SC4C, "QO-REAL-004", "Comparable", "Reported",
  "matches sectors.ts and PROJECT_STATE.md")
M("MX-REAL-004", "steel CO2 intensity", "2025", 2.54, "tCO2/t crude steel", V4, SC4C, "QO-REAL-009", "Comparable", "Reported",
  "base agreed by PROJECT_STATE; its 2050/2070 values conflict (CMP-REAL-005)")
M("MX-REAL-005", "cement production", "2050", 1590, "Mt", V4, SC4C, "QO-REAL-016", "Not comparable", "Reported",
  "Table E1 prints 1592; sectors.ts 1550 — see GAP-REAL-001")
M("MX-REAL-006", "aluminium production", "2070", 38, "Mt", V4, SC4C, "QO-REAL-027", "Comparable", "Reported",
  "matches sectors.ts 38.0; 2050 chart-only (CMP-REAL-008)")
M("MX-REAL-007", "textile production", "2070", 61, "Mt", V4, SC4C, "QO-REAL-038", "Comparable", "Reported",
  "matches sectors.ts 61; fibre basis")
M("MX-REAL-008", "textile production", "2020", 8, "Mt", V4, SC4C, "QO-REAL-036", "Not comparable", "Reported",
  "sectors.ts 2024:19 and PROJECT_STATE 7.5 (2024) use different years/bases (CMP-REAL-010)")
M("MX-REAL-009", "fertiliser production (urea)", "2023-24", 31.41, "Mt", V4, SC4C, "QO-REAL-046", "Not comparable", "Reported",
  "repo uses nutrient (30.5) or N (14) bases — unit mismatch (CMP-REAL-012)")
M("MX-REAL-010", "grid EF", "2050", 0.257, "kgCO2/kWh", V4, SC4N, "AS-REAL-010", "Comparable", "Reported",
  "NZS 2050; CPS 0.328; identical in both volumes; consistent with CEA 0.72 base (CMP-REAL-014)")
M("MX-REAL-011", "CCUS deployment", "2050", 100, "MtCO2/yr", V4, SC4N, "QO-REAL-065", "Not comparable", "Reported",
  "Vol.1 prints ~35 for 2050 — see GAP-REAL-003")
M("MX-REAL-012", "industry final energy", "2070", 1150, "Mtoe", V4, SC4C, "QO-REAL-058", "Not comparable", "Reported",
  "Vol.1 prints 1,147 (text) / 1,240 (chart) — see GAP-REAL-003")

# ----------------------------------------------------------------------------
# 7. scenario_register updates (in place)
# ----------------------------------------------------------------------------
sr = load_workbook(os.path.join(ROOT, "scenario_register.xlsx"))
sw = sr["scenarios"]

UPD = {
    "SC-NITIV1-001": dict(
        defn="VERIFIED 2026-09-27 (Exec p.xxvi): 'The Current Policy Scenario represents a level of effort that is realistically achievable based on historical trends and continuation of current policies (as of 2023), thereby projecting ongoing trends in low-carbon technology deployment.'",
        assum="VERIFIED: final energy 688 (2025) -> 1,617 (2050) / 1,811 (2070) Mtoe; industry share of final energy 54% (2025) -> 63-67% (2070); grid EF 0.710 (2025) -> 0.328 (2050) / 0.067 (2070) kgCO2/kWh; electrification 21%->40%; economy-wide investment USD 14.7tn (Exec p.xxx)",
        loc="REF-001 Exec pp.xxv-xxxi (Tables E1-E3); §4.1 pp.48-49; §4.4 pp.60-62; §5.3 pp.86-89",
        status="Complete",
        notes="Sections read in full 2026-09-27 (see source-register Relevance_Notes). Base-year production per §5.3.1: Steel 120 / Cement 360 / Aluminium 5.4 / Textiles 7.46 / Fertiliser 38 Mt (2023); Exec Table E1 prints 127/391 for 2023 — internal inconsistency (GAP-REAL-003)."),
    "SC-NITIV1-002": dict(
        defn="VERIFIED 2026-09-27 (Exec p.xxvi): 'The Net Zero Scenario reflects an ambitious pathway aligned with India's commitment to achieve Net Zero GHG emissions by 2070. It incorporates both existing and additional policy measures to accelerate demand electrification, enhance circularity, improve energy efficiency, promote the rapid development of low-carbon technologies/fuels and encourage behavioural shifts.'",
        assum="VERIFIED: final energy 1,381 (2050) / 1,465 (2070) Mtoe (-19% vs CPS); grid EF 0.257 (2050) / 0.000 (2070); electrification 42%/60%; industry GH2 17.4 (2050) / 35 Mt (2070); CCUS ~35 (2050) -> ~1,000 MtCO2/yr (2070); economy-wide investment USD 22.7tn; financing gap USD 6.53tn (Exec p.xxx)",
        loc="REF-001 Exec pp.xxv-xxxi; §4.1 pp.48-49; §4.4 pp.60-62; §5.3 pp.86-89",
        status="Complete",
        notes="Read in full 2026-09-27. NOTE: Vol.1 vs Vol.4 conflicts on industry GH2 and CCUS 2050 — GAP-REAL-003."),
    "SC-NITIV4-001": dict(
        defn="VERIFIED 2026-09-27 (§3.1 p.62): 'The CPS represents a continuation of existing policies and initiatives, reflecting the current pace of technology deployment, regulatory enforcement, and voluntary industry efforts. It assumes gradual improvements in energy efficiency, moderate fuel diversification, and incremental uptake of cleaner technologies within the prevailing policy landscape.'",
        assum="VERIFIED: single production S-curve shared with NZS (§3.1; Vol.1 §5.3); steel: BF-BOF dominant till 2050, H2-DRI from 2035, scrap flat 20%; cement: clinker 0.67->0.60, CCUS pilots only, SEC -2%; alu: scrap flat 30%, SEC -7.5%; textile: SEC -20%, MMF 27%->70%; fertiliser: SEC +0.4%/yr, GH2 70% by 2070; grid EF per Annexure III",
        loc="REF-004 §3.1 pp.60-63; §3.2.1-3.2.4, §3.2.8 pp.63-101 (Tables 3.1-3.4, 3.8); §3.3 pp.102-110; Annexures I-V pp.124-129",
        status="Complete",
        notes="CPS definition and scenario assumption tables read in full 2026-09-27. Cement production discrepancy (GAP-REAL-001) unchanged: no printed value supports ~800/~700 or 1550/1900."),
    "SC-NITIV4-002": dict(
        defn="VERIFIED 2026-09-27 (§3.1 p.62): 'The NZS outlines a transformative and more ambitious pathway aligned with India's commitment to reach Net Zero GHG emissions by 2070. It assumes proactive policy interventions, accelerated innovation, and a system-wide shift toward electrification, low-carbon fuels, circular economy principles, and carbon capture technologies.'",
        assum="VERIFIED: same production S-curve as CPS; steel: H2-DRI from 2030, scrap 30%/40%, BF-BOF+CCS residual ~10%; cement: clinker 0.55, CCUS at scale from 2040s, SEC -8%; alu: inert anodes, scrap 40%, captive 100% non-fossil by 2070; textile: coal fully eliminated by 2070; fertiliser: GH2 ~90% by 2070 (net sink possible); CCUS ~100 (2050) -> ~1,000 MtCO2/yr (2070); investment USD 6.1tn",
        loc="REF-004 §3.1 p.62; §3.2.1-3.2.4, §3.2.8; §3.3; Annexures I-III",
        status="Complete",
        notes="Read in full 2026-09-27. CCUS 2050 conflicts with Vol.1 (~35 MtCO2/yr) — GAP-REAL-003."),
}
for sid, u in UPD.items():
    ri, hs = find_row(sw, "Scenario_ID", sid)
    assert ri, sid
    set_cell(sw, ri, "Source_Definition", u["defn"])
    set_cell(sw, ri, "Key_Assumptions", u["assum"])
    set_cell(sw, ri, "Source_Location", u["loc"])
    set_cell(sw, ri, "Extraction_Status", u["status"])
    set_cell(sw, ri, "Notes", u["notes"])
    set_cell(sw, ri, "Review_Status", "In review")

# ----------------------------------------------------------------------------
# 8. source_register: REF-001 / REF-004 notes + verified-scenario fields
# ----------------------------------------------------------------------------
sreg = load_workbook(os.path.join(ROOT, "source_register.xlsx"))
rw = sreg["references"]

r1, rhs = find_row(rw, "Reference_ID", "REF-001")
cur = str(rw.cell(row=r1, column=rhs.index("Relevance_Notes") + 1).value or "")
set_cell(rw, r1, "Relevance_Notes", cur +
         " | REVIEW UPDATE 2026-09-27 (systematic read): Exec Summary pp.xxv-xxxv incl. Tables E1-E3; §2.1 Modelling Framework pp.24-28 (TIMES/IESS/ORDENA/CGE/LTGM); §3.3 Macroeconomic Blueprint pp.38-40; §4.1 Final Energy pp.48-50; §4.4 Emissions & Pillars pp.60-62; §5.3 Industry pp.86-89. Still partial (transport/buildings/power chapters not read).")
set_cell(rw, r1, "Scenarios_Verified", "CPS; NZS (definitions verified Exec p.xxvi; industry results §5.3; grid EF Fig 4.13)")
r4, _ = find_row(rw, "Reference_ID", "REF-004")
cur = str(rw.cell(row=r4, column=rhs.index("Relevance_Notes") + 1).value or "")
set_cell(rw, r4, "Relevance_Notes", cur +
         " | REVIEW UPDATE 2026-09-27 (systematic read): §2.2.1-2.2.5 sector deep-dives pp.12-34 (steel/cement/aluminium/fertiliser/textile baselines); §3.1 Modelling Framework pp.60-63; §3.2.1 Steel pp.63-69; §3.2.2 Cement pp.69-74; §3.2.3 Aluminium pp.74-79; §3.2.4 Textile pp.79-82; §3.2.8 Fertiliser pp.94-97; §3.3 Overall pp.102-110 incl. Limitations; Annexures I-V pp.124-129. Still partial (paper/ethylene/chlor-alkali/refinery sections and Ch.4 skimmed only).")
set_cell(rw, r4, "Scenarios_Verified", "CPS; NZS (definitions verified §3.1 p.62; assumption Tables 3.1-3.4, 3.8-3.9; results §3.2-3.3)")

# ----------------------------------------------------------------------------
for path, wb in [("data_extraction.xlsx", dx), ("assumption_comparison.xlsx", ac),
                 ("gap_register.xlsx", gr), ("research_matrix.xlsx", rm),
                 ("scenario_register.xlsx", sr), ("source_register.xlsx", sreg)]:
    wb.save(os.path.join(ROOT, path))
    print("saved", path)

print("Done. Appended:",
      sum(1 for r in sheet_rows(q) if str(r[0]).startswith("QO-REAL") and r[0] >= "QO-REAL-003"), "new quant rows;",
      "new assumption rows:", sum(1 for r in sheet_rows(a) if r[0] >= "AS-REAL-002"),
      "; new evidence rows: EV-REAL-004..010; new comparison rows: CMP-REAL-004..015;",
      "new gap rows: GAP-REAL-002/003; new matrix rows: MX-REAL-002..012")
