# -*- coding: utf-8 -*-
"""
build_workbooks.py — Generate the reference_data_workflow workbooks.

Creates the six canonical workbooks described in USAGE.txt with:
  * fixed header rows (frozen, bold, filled, filterable)
  * controlled-vocabulary dropdowns (data validation)
  * sensible column widths
  * seed data: registered references (repo-derived + downloaded + link-only),
    verified scenarios, illustrative mock records (clearly labelled).

Run:  python reference_data_workflow/scripts/build_workbooks.py
Run from any cwd; paths are resolved relative to this file's parent folder.

NOTE: This script (re)generates the six workbooks in place. It is the format
definition authority. Data-entry workbooks (extraction, comparison, gaps) keep
their data when researchers edit them; re-running the script would overwrite
those edits, so it is intended for initial setup / schema changes only.
"""
import os
import sys
from datetime import date

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # reference_data_workflow/
TODAY = date.today().isoformat()

HDR_FILL = PatternFill("solid", fgColor="1F4E79")
HDR_FONT = Font(bold=True, color="FFFFFF", size=10)
MOCK_FONT = Font(color="9C0006")
MOCK_FILL = PatternFill("solid", fgColor="FDE9D9")
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def sheet(wb, name, headers, widths, dropdowns=None, mock=False):
    """Create a formatted sheet. dropdowns: {header: '"a,b,c"' or 'list ref'}."""
    ws = wb.create_sheet(name)
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}1"
    for j, h in enumerate(headers, 1):
        c = ws.cell(row=1, column=j, value=h)
        c.fill = HDR_FILL
        c.font = HDR_FONT
        c.alignment = Alignment(vertical="center", wrap_text=True)
        c.border = BORDER
        ws.column_dimensions[get_column_letter(j)].width = widths[j - 1]
    ws.row_dimensions[1].height = 30
    if dropdowns:
        for header, formula in dropdowns.items():
            if header not in headers:
                continue
            j = headers.index(header) + 1
            col = get_column_letter(j)
            dv = DataValidation(type="list", formula1=formula, allow_blank=True,
                                showErrorMessage=False)
            ws.add_data_validation(dv)
            dv.add(f"{col}2:{col}2000")
    if mock:
        ws.cell(row=1, column=1).fill = PatternFill("solid", fgColor="9C0006")
        ws.cell(row=1, column=1).comment = None
    return ws


def add_rows(ws, rows, mock_rows=0):
    """Legacy behaviour kept for scenario_register: rows AFTER the first
    mock_rows rows get the mock styling."""
    for i, row in enumerate(rows, 2):
        for j, v in enumerate(row, 1):
            c = ws.cell(row=i, column=j, value=v)
            c.alignment = Alignment(vertical="top", wrap_text=False)
            c.border = BORDER
            if mock_rows and i > mock_rows + 1:
                c.font = MOCK_FONT
                c.fill = MOCK_FILL


def colour_mock_rows(ws, n_cols):
    """Colour a row with the MOCK style when its first cell ID contains
    'MOCK'. Robust to REAL rows appended after mock seeds."""
    for i in range(2, ws.max_row + 1):
        v = ws.cell(row=i, column=1).value
        if isinstance(v, str) and "MOCK" in v:
            for j in range(1, n_cols + 1):
                c = ws.cell(row=i, column=j)
                c.font = MOCK_FONT
                c.fill = MOCK_FILL


# ----------------------------------------------------------------------------
# Reference register
# ----------------------------------------------------------------------------
REF_HEADERS = [
    "Reference_ID", "Full_Title", "Institution_Author", "Publication_Year",
    "Version_Edition", "Scope_Level", "Sector", "Geography",
    "Source_Category", "Original_URL", "Access_Date", "Local_File_Path",
    "File_Format", "Download_Status", "Content_Review_Status",
    "Scenarios_Verified", "Time_Horizon_Verified", "Key_Topics",
    "Relevance_Notes", "Repo_Relative_Path_Original", "Researcher_Reviewer",
    "Review_Status", "Inclusion_Reason",
]
REF_WIDTHS = [12, 46, 26, 9, 10, 12, 14, 12, 16, 42, 11, 42, 8, 14, 14,
              26, 16, 30, 44, 30, 14, 12, 40]
REF_DV = {
    "Scope_Level": '"National,State,Plant-level,Cross-sector,Global with India focus"',
    "Sector": '"All five,Steel,Cement,Aluminium,Fertiliser,Textiles,Cross-sector"',
    "Download_Status": '"Downloaded,Link-only,Download failed,Not yet checked,Access restricted,Internal file"',
    "Content_Review_Status": '"Not reviewed,Partial review - sections listed in Notes,Full review,Extracted"',
    "Review_Status": '"Needs review,In review,Reviewed"',
    "Source_Category": '"Government,National institute,International organisation,Research institute,Industry association,Database,Internal"',
}

REFS = [
    # id, title, inst, year, ver, scope, sector, geo, cat, url, adate, local, fmt, dl, review, scen, horizon, topics, notes, repopath, revstat, reason
    dict(id="REF-001", title="Scenarios Towards Viksit Bharat and Net Zero: An Overview (Vol. 1)",
         inst="NITI Aayog", year=2026, ver="Study report, launch edition", scope="National", sector="Cross-sector",
         geo="India", cat="Government", url="https://www.niti.gov.in/sites/default/files/2026-02/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-%20An-Overview-Vol1.pdf",
         local="sources/national/NITI_2026_Scenarios_Viksit_Bharat_NetZero_Overview_Vol1.pdf", fmt="PDF",
         dl="Downloaded", review="Partial review - sections listed in Notes",
         scen="Current Policy Scenario (CPS); Net Zero Scenario (NZS)", hor="2025-2070",
         topics="National energy/emissions pathways; grid EF; investment needs; sectoral anchors",
         notes="PP.31-34 (Exec Summary) reviewed: scenario pair CPS/NZS used across the 11-volume series; grid EF 0.72 kgCO2/kWh in 2025 declining to 0-0.23 by 2070; investment USD 14.7tn (CPS) vs USD 22.7tn (NZS). Checked against local existing repo copy 'pdf soyrces/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Sectoral-Insights-Industry (1).pdf' (Vol.4 embed).",
         repo="", rev="Reviewed", why="Top-level national scenario framework; defines CPS/NZS for all sector volumes."),
    dict(id="REF-002", title="India Energy Outlook 2021 (World Energy Outlook Special Report)",
         inst="International Energy Agency (IEA)", year=2021, ver="First edition", scope="National", sector="Cross-sector",
         geo="India", cat="International organisation", url="https://www.iea.org/reports/india-energy-outlook-2021",
         local="sources/national/IEA_2021_India_Energy_Outlook.pdf", fmt="PDF",
         dl="Downloaded", review="Not reviewed",
         scen="Stated Policies Scenario (STEPS) indicated at report level (p.60 'India Vision' hit); full scenario set not yet extracted",
         hor="to 2040 (report horizon)", topics="India energy system; industrial energy demand; COVID-era outlook",
         notes="Direct PDF: https://iea.blob.core.windows.net/assets/1de6d91e-e23f-4e02-b1fb-51fdd6283b22/India_Energy_Outlook_2021.pdf",
         repo="", rev="Needs review", why="Established IEA national baseline; industrial demand chapter for cross-checks."),
    dict(id="REF-003", title="CO2 Baseline Database for the Indian Power Sector - User Guide Version 21.0",
         inst="Central Electricity Authority (CEA), Ministry of Power", year=2025, ver="v21.0 (November 2025)", scope="National", sector="Cross-sector",
         geo="India", cat="Government", url="https://cea.nic.in/wp-content/uploads/baseline/2025/12/User_Guide_V_21.0.pdf",
         local="sources/national/CEA_CO2_Baseline_Database_UserGuide_v21.pdf", fmt="PDF",
         dl="Downloaded", review="Not reviewed",
         scen="Not a scenario study (grid EF dataset)", hor="Annual (station-level data)",
         topics="Grid emission factor; weighted average emission factor; CDM baselines",
         notes="Companion Excel database not downloaded (portal link on CEA CDM page). Grid EF 0.72 tCO2/MWh used across ITL sector models.",
         repo="", rev="Needs review", why="Canonical India grid EF source used by all five sector backends."),
    dict(id="REF-004", title="Scenarios Towards Viksit Bharat and Net Zero - Sectoral Insights: Industry (Vol. 4)",
         inst="NITI Aayog", year=2026, ver="Vol. 4 of the series", scope="National", sector="Cross-sector",
         geo="India", cat="Government",
         url="https://www.niti.gov.in/sites/default/files/2026-02/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Sectoral-Insights-Industry.pdf",
         local="", fmt="PDF", dl="Internal file",
         review="Partial review - sections listed in Notes",
         scen="Current Policy Scenario (CPS); Net Zero Scenario (NZS)", hor="2024/2025-2070",
         topics="Industrial sub-sector pathways (steel, cement, aluminium, textiles, fertilisers, others); TIMES + IESS models",
         notes="192-page PDF present in repo as 'pdf soyrces/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Sectoral-Insights-Industry (1).pdf'. Reviewed: title pages, abbreviations (p.18-19), Exec Summary pp.xxi-xxiii incl. Table E1 (steel 624/821 Mt; cement 1592/1985 Mt; aluminium 28/38 Mt; scrap utilisation; clinker ratio 0.67->0.55). Section-level review, not full document.",
         repo="pdf soyrces/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Sectoral-Insights-Industry (1).pdf",
         rev="Reviewed", why="Core calibration source of the existing ITL sector models (per PROJECT_STATE.md)."),
    dict(id="REF-005", title="Iron and Steel Technology Roadmap",
         inst="International Energy Agency (IEA)", year=2020, ver="ETP series", scope="Cross-sector", sector="Steel",
         geo="Global (India coverage)", cat="International organisation", url="https://www.iea.org/reports/iron-and-steel-technology-roadmap",
         local="sources/steel/IEA_2020_Iron_and_Steel_Technology_Roadmap.pdf", fmt="PDF",
         dl="Downloaded", review="Not reviewed",
         scen="Stated Policies Scenario (STEPS); Sustainable Development Scenario (SDS) - hits on pp.54-57",
         hor="to 2050", topics="Steel routes CAPEX/OPEX; H2-DRI; CCUS; scrap; electrolyser costs",
         notes="Direct PDF: https://iea.blob.core.windows.net/assets/eb0c8ec1-3665-4959-97d0-187ceca189a8/Iron_and_Steel_Technology_Roadmap.pdf. Existing ITL steel model cites IEA ISTR 2020 p.30/p.109.",
         repo="", rev="Needs review", why="Primary cited source for steel route economics in the existing model."),
    dict(id="REF-006", title="Greening the Steel Sector in India: Roadmap and Action Plan",
         inst="Ministry of Steel (MoS), GoI (chapters by CEEW)", year=2024, ver="September 2024 release", scope="National", sector="Steel",
         geo="India", cat="Government", url="https://steel.gov.in/sites/default/files/2025-03/GSI%20Report.pdf",
         local="sources/steel/MoS_CEEW_2024_Greening_the_Steel_Sector_in_India.pdf", fmt="PDF",
         dl="Downloaded", review="Not reviewed",
         scen="Not scenario-based (policy roadmap)", hor="to 2070 (policy horizon)",
         topics="Green steel taxonomy; demand generation; RE; green H2; CCUS; process transition",
         notes="436 pages. Released 10 Sep 2024 per MoS/OECD presentation.",
         repo="", rev="Needs review", why="Official India steel decarbonisation roadmap; policy lever inventory."),
    dict(id="REF-007", title="Advancing India's Green Steel Transition: Leveraging Industrial Clusters to Decarbonise SMEs",
         inst="CEEW", year=2026, ver="Report, June 2026", scope="National", sector="Steel",
         geo="India", cat="Research institute", url="https://www.ceew.in/sites/default/files/sustainable-energy-transition-for-india-sms-steel-sector.pdf",
         local="sources/steel/CEEW_2026_Advancing_India_Green_Steel_Transition_SME_Clusters.pdf", fmt="PDF",
         dl="Downloaded", review="Not reviewed",
         scen="Not scenario-based (cluster survey/MACC analysis)", hor="n/a (current-state assessment)",
         topics="SME/coal-DRI steel clusters; scrap; H2-DRI cost surveys; industrial clusters",
         notes="Shetty, Chakravarty, Yadav, Kotla, Srinivasan, Dadhich (June 2026). 106 pp.",
         repo="", rev="Needs review", why="India-specific coal-DRI and cluster data relevant to Coal-DRI routes."),
    dict(id="REF-008", title="Technology Roadmap: Low-Carbon Transition in the Cement Industry",
         inst="IEA and WBCSD (CSI)", year=2018, ver="2018 edition", scope="Cross-sector", sector="Cement",
         geo="Global (India coverage)", cat="International organisation", url="https://www.iea.org/reports/technology-roadmap-low-carbon-transition-in-the-cement-industry",
         local="sources/cement/IEA_WBCSD_2018_Technology_Roadmap_LowCarbon_Cement.pdf", fmt="PDF",
         dl="Downloaded", review="Not reviewed",
         scen="Reference Technology Scenario (RTS); 2DS; Beyond 2 Degrees Scenario (B2DS) - hits pp.11,18-22",
         hor="to 2050", topics="Kiln efficiency; clinker ratio; alternative fuels; CCUS; cement route CAPEX",
         notes="Direct PDF: https://iea.blob.core.windows.net/assets/cbaa3da1-fd61-4c2a-8719-31538f59b54f/TechnologyRoadmapLowCarbonTransitionintheCementIndustry.pdf",
         repo="", rev="Needs review", why="Source cited by existing cement model for kiln CAPEX/SEC."),
    dict(id="REF-009", title="Roadmap for Cement Sector Decarbonisation",
         inst="NITI Aayog (with WRI India)", year=2026, ver="January 2026", scope="National", sector="Cement",
         geo="India", cat="Government", url="https://www.niti.gov.in/sites/default/files/2026-01/Roadmap_for_Cement_Sector_Decarbonaisation.pdf",
         local="sources/cement/NITI_2026_Roadmap_Cement_Sector_Decarbonisation.pdf", fmt="PDF",
         dl="Downloaded", review="Not reviewed",
         scen="Business as Usual (BAU) vs abatement/MACC framing - hits pp.15-25, 37, 48",
         hor="to 2050/2070", topics="LC3; clinker substitution; alt fuels; CCUS test beds; MACC",
         notes="116 pages. Authors incl. NITI Aayog programme directors + WRI India team.",
         repo="", rev="Needs review", why="Latest official India cement decarbonisation roadmap."),
    dict(id="REF-010", title="Evaluating Net-zero for the Indian Aluminium Industry: Marginal Abatement Cost Curves of Carbon Mitigation Technologies",
         inst="CEEW", year=2024, ver="Report, April 2024", scope="National", sector="Aluminium",
         geo="India", cat="Research institute", url="https://www.ceew.in/sites/default/files/how-can-low-carbon-sustainable-aluminium-reduce-carbon-emissions-in-india.pdf",
         local="sources/aluminium/CEEW_2024_Evaluating_Net_Zero_Indian_Aluminium_Industry.pdf", fmt="PDF",
         dl="Downloaded", review="Not reviewed",
         scen="MACC framing over existing plants (not multi-scenario pathway)", hor="n/a (MACC to net-zero)",
         topics="Smelter emissions intensity; RE power procurement; inert anode; scrap recycling; MACC",
         notes="Sripathy, Nitturu, Yadav, Mallya (April 2024). 30 pp. NOTE: earlier filename said 2023; title page verifies April 2024.",
         repo="", rev="Needs review", why="India-specific aluminium abatement costs and MACC data."),
    dict(id="REF-011", title="Aluminium Sector Greenhouse Gas Pathways to 2050 (1.5DS report, exec summary, data calculation, dataset)",
         inst="International Aluminium Institute (IAI)", year=2021, ver="September 2021", scope="Cross-sector", sector="Aluminium",
         geo="Global", cat="Industry association", url="https://international-aluminium.org/resources/aluminium-sector-greenhouse-gas-pathways-to-2050-2021/",
         local="sources/aluminium/IAI_2021_1.5_Degree_Scenario_Report.pdf", fmt="PDF (+ dataset)",
         dl="Downloaded", review="Not reviewed",
         scen="BAU; Beyond 2 Degrees Scenario (B2DS); 1.5 Degree Scenario (1.5DS)",
         hor="2018-2050", topics="Electricity decarbonisation; inert anode; recycling; material flow",
         notes="Bundle on disk (verified 2026-09-27): IAI_2021_1.5_Degree_Scenario_Report.pdf (3 pp brief); "
         "IAI_2021_GHG_Pathways_Executive_Summary.pdf (2 pp); IAI_2021_GHG_Pathways_Data_Calculation.pdf (2 pp); "
         "IAI_2021_1.5_Degree_Scenario_Dataset.xlsx. NOTE: no separate 'Pathway 1-3' PDFs were found in the "
         "downloaded bundle (earlier note overstated contents - corrected by audit). Existing ITL model cites IAI "
         "2022 pathways App A.",
         repo="", rev="Needs review", why="Sector scenario framework incl. machine-readable dataset (xlsx)."),
    dict(id="REF-012", title="Roadmap for Aluminium Sector Decarbonisation",
         inst="NITI Aayog (with WRI India)", year=2026, ver="January 2026", scope="National", sector="Aluminium",
         geo="India", cat="Government", url="https://www.niti.gov.in/sites/default/files/2026-01/Roadmap_for_Aluminium_Sector_Decarbonisation.pdf",
         local="sources/aluminium/NITI_2026_Roadmap_Aluminium_Sector_Decarbonisation.pdf", fmt="PDF",
         dl="Downloaded", review="Not reviewed",
         scen="MACC framing - hits pp.16,19,50-51", hor="to 2050/2070",
         topics="RE-RTC power; captive coal; inert anode; recycling; CCUS",
         notes="96 pages. Title page/notes verified on download: 'Roadmap for Aluminium Sector Decarbonisation', "
         "NITI Aayog with WRI India, January 2026. Keyword scan only (MACC hits pp.16,19,50-51) - content NOT "
         "yet reviewed; scenario definitions pending full review.",
         repo="", rev="Needs review", why="Latest official India aluminium decarbonisation roadmap."),
    dict(id="REF-013", title="Ammonia Technology Roadmap: Towards more sustainable nitrogen fertiliser production",
         inst="International Energy Agency (IEA)", year=2021, ver="First edition (CC BY-NC 3.0 IGO)", scope="Cross-sector", sector="Fertiliser",
         geo="Global (India coverage)", cat="International organisation", url="https://www.iea.org/reports/ammonia-technology-roadmap",
         local="sources/fertiliser/IEA_2021_Ammonia_Technology_Roadmap.pdf", fmt="PDF",
         dl="Downloaded", review="Not reviewed",
         scen="Stated Policies Scenario (STEPS); Sustainable Development Scenario (SDS) - hits pp.12-14",
         hor="2020-2050", topics="SMR vs electrolysis NH3; CCUS; green ammonia cost; India retrofits",
         notes="Direct PDF: https://iea.blob.core.windows.net/assets/6ee41bb9-8e81-4b64-8701-2acc064ff6e4/AmmoniaTechnologyRoadmap.pdf. Existing ITL fertiliser model cites IEA Ammonia Technology Roadmap 2021 Table 2.",
         repo="", rev="Needs review", why="Primary cited source for fertiliser route emissions/economics."),
    dict(id="REF-014", title="Economic Feasibility of Green Ammonia Use in India's Fertiliser Sector",
         inst="CEEW", year=2024, ver="Report, September 2024", scope="National", sector="Fertiliser",
         geo="India", cat="Research institute", url="https://www.ceew.in/sites/default/files/ammonia-new1.pdf",
         local="sources/fertiliser/CEEW_2024_Economic_Feasibility_Green_Ammonia_India_Fertiliser.pdf", fmt="PDF",
         dl="Downloaded", review="Not reviewed",
         scen="Feasibility/levelised-cost framing; MACC mention p.35", hor="plant lifetime analysis",
         topics="Green NH3 LCOA; urea plants; subsidy interaction; net-negative potential via urea CO2 uptake",
         notes="Kothadiya, Mallya, Yadav (September 2024). 38 pp.",
         repo="", rev="Needs review", why="India green ammonia cost data for Green-H2 route."),
    dict(id="REF-015", title="Low-Carbon Thermal Energy Roadmap for the Textile Industry",
         inst="Global Efficiency Intelligence (GEI) and Apparel Impact Institute (Aii)", year=2025, ver="March 2025", scope="Cross-sector", sector="Textiles",
         geo="China, India, Vietnam, Bangladesh, Indonesia", cat="Research institute", url="https://apparelimpact.org/resources/report-low-carbon-thermal-energy-roadmap-for-the-textile-industry/",
         local="sources/textiles/GEI_Aii_2025_Low_Carbon_Thermal_Roadmap_Textile_Industry.pdf", fmt="PDF",
         dl="Downloaded", review="Not reviewed",
         scen="Technology adoption roadmap (country-level, not labelled scenarios)", hor="to 2035/2050 (check on review)",
         topics="Wet-processing thermal energy; electrification; biomass; heat pumps; steam systems",
         notes="Hasanbeigi, Springer, Wei (March 2025). 108 pp. Direct PDF on squarespace CDN.",
         repo="", rev="Needs review", why="Quantified India textile thermal decarbonisation pathway."),
    dict(id="REF-016", title="Textile Sector - Energy Efficiency and Decarbonization Opportunities (Knowledge Note, Pakistan Sustainable Energy Series)",
         inst="World Bank", year=2025, ver="Knowledge Note", scope="National", sector="Textiles",
         geo="Pakistan (methods transferable)", cat="International organisation", url="https://documents1.worldbank.org/curated/en/099062425092510999/pdf/P507230-64c0d0bd-6281-4f76-9a13-a1a15448ae7f.pdf",
         local="sources/textiles/WorldBank_2025_Textile_Sector_Decarbonization_Note.pdf", fmt="PDF",
         dl="Downloaded", review="Not reviewed",
         scen="Intervention menu, not scenarios", hor="n/a",
         topics="Textile EE measures; fuel switching; benchmarking (Pakistan context)",
         notes="BACKGROUND ONLY for India: Pakistan-focused but same wet-processing technology options; do not use as India data source without verification.",
         repo="", rev="Needs review", why="Methods/checklist reference; flagged non-India geography."),
    dict(id="REF-017", title="CCUS in Clean Energy Transitions",
         inst="International Energy Agency (IEA)", year=2020, ver="Flagship report", scope="Cross-sector", sector="Cross-sector",
         geo="Global (India coverage)", cat="International organisation", url="https://www.iea.org/reports/ccus-in-clean-energy-transitions",
         local="", fmt="PDF", dl="Link-only",
         review="Not reviewed",
         scen="Not scenario register focus (CCUS cost/dataset report)", hor="to 2050/2060",
         topics="CCUS capture cost USD 50-80/tCO2; transport; industrial hubs",
         notes="PDF download not retrieved this session (blob asset URL not confirmed); cited by existing ITL models for CCUS costs. Download page: iea.org/reports/ccus-in-clean-energy-transitions.",
         repo="", rev="Needs review", why="Cited source for CCUS cost assumptions across cement/steel backends."),
    dict(id="REF-018", title="Green Hydrogen Cost Reduction: Scaling up Electrolysers to Meet the 1.5C Climate Goal",
         inst="IRENA", year=2020, ver="November 2020", scope="Cross-sector", sector="Cross-sector",
         geo="Global (India coverage)", cat="International organisation", url="https://www.irena.org/publications/2020/Nov/Green-hydrogen-cost-reduction",
         local="", fmt="PDF", dl="Link-only",
         review="Not reviewed",
         scen="Cost projections, not scenarios", hor="to 2050",
         topics="Electrolyser CAPEX curves; green H2 LCOH; renewable electricity cost",
         notes="irena.org returned HTTP 403 to automated download this session; access manually if needed. Cited by ITL for electrolyser costs.",
         repo="", rev="Needs review", why="Cited source for electrolyser cost learning curves."),
    dict(id="REF-019", title="Roadmap for Green Transition of MSMEs",
         inst="NITI Aayog", year=2026, ver="January 2026", scope="National", sector="Cross-sector",
         geo="India", cat="Government", url="https://www.niti.gov.in/sites/default/files/2026-01/Roadmap_for_Green_Transition_of_MSMEs.pdf",
         local="sources/cross_sector/NITI_2026_Roadmap_Green_Transition_MSMEs.pdf", fmt="PDF",
         dl="Downloaded", review="Not reviewed",
         scen="Policy roadmap, not scenarios", hor="to 2047/2070",
         topics="MSME energy efficiency; RE adoption; finance; clusters (incl. textile/steel SMEs)",
         notes="128 pages. Title page verified on download: 'Roadmap for Green Transition of MSMEs', NITI Aayog, "
         "January 2026. Keyword scan only (no scenario labels expected - policy roadmap); content NOT yet reviewed.",
         repo="", rev="Needs review", why="Cross-sector SME lever inventory complementing sector roadmaps."),
    dict(id="REF-MOCK-A", title="MOCK (fictional) — Illustrative Industrial Transition Scenarios for India",
         inst="Illustrative Research Group A (fictional)", year=2025, ver="MOCK demo file", scope="National", sector="Cross-sector",
         geo="India (fictional)", cat="Internal", url="(none - fictional)",
         local="sources/illustrative/MOCK_IRGA_2025.txt", fmt="TXT",
         dl="Downloaded", review="Full review",
         scen="Current Progress (CP); Net Zero Push (NZ) — both fictional",
         hor="2024-2050 (fictional)", topics="MOCK demonstration of workflow linkage",
         notes="ILLUSTRATIVE MOCK DATA ONLY. Placeholder file under sources/illustrative/. Never cite as real evidence.",
         repo="", rev="Reviewed", why="Demonstrates end-to-end ID linkage with unmistakable fictional data."),
    dict(id="REF-MOCK-B", title="MOCK (fictional) — Illustrative Sector Pathways: Steel",
         inst="Illustrative Research Group B (fictional)", year=2026, ver="MOCK demo file", scope="National", sector="Steel",
         geo="India (fictional)", cat="Internal", url="(none - fictional)",
         local="sources/illustrative/MOCK_IRGB_2026.txt", fmt="TXT",
         dl="Downloaded", review="Full review",
         scen="Steady Growth (SG); Deep Cuts (DC) — both fictional",
         hor="2025-2050 (fictional)", topics="MOCK demonstration of workflow linkage",
         notes="ILLUSTRATIVE MOCK DATA ONLY. Placeholder file under sources/illustrative/. Never cite as real evidence.",
         repo="", rev="Reviewed", why="Demonstrates end-to-end ID linkage with unmistakable fictional data."),
    # ---- internal provenance references (added during 2026-09-27 audit; read-only citations) ----
    dict(id="REF-021", title="PROJECT_STATE.md (India Transition Lab project state document)",
         inst="India Transition Lab project (internal)", year=2026, ver="repo working document", scope="Cross-sector",
         sector="All five", geo="India", cat="Internal", url="(repo file, no external URL)", local="", fmt="MD",
         dl="Internal file", review="Partial review - sections listed in Notes",
         scen="Not a scenario study (project state notes)", hor="2024-2070",
         topics="Project architecture; backend calibration anchors; run commands",
         notes="Registered during the 2026-09-27 audit as a provenance reference for cement-discrepancy evidence. "
         "Reviewed: section 8 'Calibration Anchors (per sector)' only. Cement block (L286-288) states 'Production "
         "2024: 390 Mt | 2070 CPS: ~800 Mt | 2070 NZS: ~700 Mt' and CO2 intensities 0.52/0.12 - WITHOUT an "
         "in-file citation. Evidence rows EV-REAL-002, comparison CMP-REAL-002 and gap GAP-REAL-001 cite this file.",
         repo="PROJECT_STATE.md", rev="Needs review",
         why="Existing project context; holder of the ~800/~700 CPS/NZS cement figures flagged in the audit."),
    dict(id="REF-022", title="unified-frontend/lib/sectors.ts (frontend sector configuration)",
         inst="India Transition Lab project (internal)", year=2026, ver="repo working document", scope="Cross-sector",
         sector="All five", geo="India", cat="Internal", url="(repo file, no external URL)", local="", fmt="TS",
         dl="Internal file", review="Partial review - sections listed in Notes",
         scen="Not a scenario study (frontend config with vol4 demand/intensity constants)", hor="2024-2070",
         topics="Sector configs; vol4 demand anchors; CO2 intensity constants; citations",
         notes="Registered during the 2026-09-27 audit as a provenance reference for cement-discrepancy evidence. "
         "Reviewed: CEMENT and STEEL vol4 blocks only. Cement vol4.demand (L535): {2024: 395, 2050: 1550, 2070: 1900} "
         "with citation 'NITI Aayog (2026). Sectoral Insights: Industry (Vol. 4), Ch. 3.2' (L543-545). Steel vol4.demand "
         "{2024: 144, 2050: 624, 2070: 821} matches Vol.4 Table E1 exactly. The cement values could NOT be located in "
         "the Vol.4 PDF text layer (full 192-page search) - chart-image data may explain this; unverified.",
         repo="unified-frontend/lib/sectors.ts", rev="Needs review",
         why="Existing project context; holder of the 1550/1900 cement figures flagged in the audit."),
    dict(id="REF-023", title="NITI Aayog (2026) Vol. 4 Table E1 - Exec Summary Indicator Snapshot (evidence extract; parent document REF-004)",
         inst="NITI Aayog", year=2026, ver="Vol. 4, Exec Summary p.xxiii (Table E1)", scope="National", sector="Cement",
         geo="India", cat="Government", url="(extract of REF-004; same file)", local="", fmt="PDF (extract)",
         dl="Internal file", review="Partial review - sections listed in Notes",
         scen="Current Policy Scenario (CPS); Net Zero Scenario (NZS)", hor="2050/2070",
         topics="Cement/steel/aluminium output; clinker ratio; scrap; energy; H2; CCUS; investment",
         notes="Registered during the 2026-09-27 audit so comparison/gap/evidence rows can cite the exact evidence "
         "location (Table E1) independently of the whole REF-004 volume. Verbatim text-layer extraction (pypdf, PDF "
         "page 25 = printed p.xxiii): 'Steel (million tonnes) 624 821 624 821'; 'Cement (million tonnes) 1592 1985 "
         "1592 1985'; 'Aluminium (million tonnes) 28 38 28 38'; 'Cement - Cinker Ratio 0.65 0.6 0.62 0.55'. "
         "NOTE: per-sector rows cite REF-004 directly; REF-023 exists for citation convenience only.",
         repo="pdf soyrces/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Sectoral-Insights-Industry (1).pdf",
         rev="Reviewed",
         why="Precise citation target for the 1985 Mt / 1592 Mt Table E1 cement values used in CMP-REAL-001..003 and GAP-REAL-001."),
    dict(id="REF-020", title="ITL Complete Data Reference sheets (India_Transition_Lab_Data_Reference_Sheet.xlsx / ITL_Data_Reference_v2.xlsx)",
         inst="India Transition Lab project (internal)", year=2025, ver="v2 (Sep 2025 builds)", scope="Cross-sector", sector="All five",
         geo="India", cat="Internal",
         url="(internal workbook, no external URL)", local="", fmt="XLSX", dl="Internal file",
         review="Full review",
         scen="Parameter reference; scenarios as per cited sources", hor="2024-2070",
         topics="Parameter-by-source mapping for all 5 sector models; provenance tags (EXTERNAL / PROJECT_PROPOSAL / FROZEN_EXTERNAL)",
         notes="Repo-relative paths: India_Transition_Lab_Data_Reference_Sheet.xlsx; ITL_Data_Reference_v2.xlsx; FINAL_SECTOR_PARAMETER_CATALOG.csv. Reviewed: source list (18 sources NITI-V4..BIS-18189) and steel/cement parameter tables. Superseded duplicates exist (India_Transition_Lab_Data_Sources.xlsx).",
         repo="India_Transition_Lab_Data_Reference_Sheet.xlsx",
         rev="Reviewed", why="Existing repo provenance baseline; source IDs to be reconciled with this register."),
]


def build_reference_register(wb):
    ws = sheet(wb, "references", REF_HEADERS, REF_WIDTHS, REF_DV)
    rows = []
    for r in REFS:
        rows.append([
            r["id"], r["title"], r["inst"], r["year"], r["ver"], r["scope"],
            r["sector"], r["geo"], r["cat"], r["url"], TODAY, r["local"],
            r["fmt"], r["dl"], r["review"], r["scen"], r["hor"], r["topics"],
            r["notes"], r["repo"], "phase1-agent", r["rev"], r["why"],
        ])
    add_rows(ws, rows)
    return ws


# ----------------------------------------------------------------------------
# Scenario register
# ----------------------------------------------------------------------------
SCEN_HEADERS = [
    "Scenario_ID", "Reference_ID", "Original_Scenario_Name", "Abbrev_As_Used",
    "Normalized_Category", "Normalization_Justified", "Source_Definition",
    "Scope_Level", "Sector", "Geography", "Base_Year", "Target_Year_Horizon",
    "Scenario_Boundary", "Model_Methodology_Described", "Key_Assumptions",
    "Source_Location", "Extraction_Status", "Notes", "Review_Status",
]
SCEN_WIDTHS = [12, 12, 34, 12, 20, 34, 60, 12, 12, 12, 10, 14, 40, 30, 46, 24, 14, 30, 12]
SCEN_DV = {
    "Normalized_Category": '"Baseline/policy-continuation,Net-zero/1.5-degree-aligned,Transformational-other,Reference technology,Not comparable"',
    "Scope_Level": '"National,State,Plant-level,Cross-sector,Global with India focus"',
    "Extraction_Status": '"Not started,In progress,Complete,Verified"',
    "Review_Status": '"Needs review,In review,Reviewed"',
}
SCENS = [
    dict(id="SC-NITIV1-001", ref="REF-001", name="Current Policy Scenario", abbr="CPS",
         norm="Baseline/policy-continuation", just="Source's own label; defined as continuation of announced policies (verify wording on full review)",
         defn="Scenario in which existing and announced policies continue; goal of Viksit Bharat 2047 kept sacrosanct (series-wide framing).",
         scope="National", sector="Cross-sector", geo="India", base=2025, target=2070,
         bound="Whole energy system incl. industry; eleven-volume series consistency",
         model="TIMES and IESS in-house models (per Industry volume); methodology Vol.1 overview",
         assum="Non-fossil share 65% by 2050 (power); investment USD 14.7tn; grid EF 0.72 -> 0-0.23 kgCO2/kWh by 2070",
         loc="REF-001 pp.31-34 (Exec Summary); p.72 table", status="In progress"),
    dict(id="SC-NITIV1-002", ref="REF-001", name="Net Zero Scenario", abbr="NZS",
         norm="Net-zero/1.5-degree-aligned", just="Source's own label; India net-zero-2070 aligned pathway",
         defn="Pathway achieving India's Net Zero commitment by 2070 while sustaining Viksit Bharat 2047 development goals.",
         scope="National", sector="Cross-sector", geo="India", base=2025, target=2070,
         bound="Whole energy system incl. industry",
         model="TIMES and IESS in-house models",
         assum="Non-fossil power 80% by 2050, 100% by 2070; investment USD 22.7tn; grid EF -> ~0 by 2070",
         loc="REF-001 pp.31-34; p.72 table", status="In progress"),
    dict(id="SC-NITIV4-001", ref="REF-004", name="Current Policy Scenario", abbr="CPS",
         norm="Baseline/policy-continuation", just="Industry-volume label of the same series-wide scenario pair",
         defn="Industry-sector continuation pathway under current policies (Vol.4 full definition to be extracted from methodology chapter).",
         scope="National", sector="Cross-sector", geo="India", base=2024, target=2070,
         bound="Industrial sub-sectors: steel, cement, aluminium, textiles, petrochemicals, paper & pulp, fertilisers, refinery, chlor-alkali, other manufacturing",
         model="IESS + TIMES (stated in Exec Summary)",
         assum="Steel 624 Mt (2050), 821 Mt (2070); clinker ratio 0.65 (2050)/0.60 (2070); fossil share 72% by 2050",
         loc="REF-004 Exec Summary pp.xxi-xxiii Table E1", status="In progress"),
    dict(id="SC-NITIV4-002", ref="REF-004", name="Net Zero Scenario", abbr="NZS",
         norm="Net-zero/1.5-degree-aligned", just="Industry-volume label of the series-wide NZ scenario",
         defn="Industry-sector pathway to Net Zero 2070 (Vol.4 full definition to be extracted from methodology chapter).",
         scope="National", sector="Cross-sector", geo="India", base=2024, target=2070,
         bound="Same industrial sub-sector boundary as CPS in this volume",
         model="IESS + TIMES (stated in Exec Summary)",
         assum="Steel scrap utilisation 30% (2050)/40% (2070); clinker ratio 0.62/0.55; fossil share 52% (2050)/26% (2070); H2 42 Mt by 2070",
         loc="REF-004 Exec Summary pp.xxi-xxiii Table E1", status="In progress"),
    dict(id="SC-ISTR-001", ref="REF-005", name="Stated Policies Scenario", abbr="STEPS",
         norm="Baseline/policy-continuation", just="IEA's standard label; different from NITI CPS - not equivalent",
         defn="IEA STEPS: sector evolves per policies already enacted (full definition on review of pp.54-57).",
         scope="Cross-sector", sector="Steel", geo="Global", base=2019, target=2050,
         bound="Global iron & steel sector; technology-level detail",
         model="IEA ETP framework (to verify)",
         assum="To be extracted", loc="REF-005 pp.54-57 (to review)", status="Not started"),
    dict(id="SC-ISTR-002", ref="REF-005", name="Sustainable Development Scenario", abbr="SDS",
         norm="Net-zero/1.5-degree-aligned", just="IEA SDS aligned with Paris well-below-2C; not identical to NITI NZS",
         defn="IEA SDS: sector trajectory consistent with Sustainable Development Goals incl. climate (full definition on review).",
         scope="Cross-sector", sector="Steel", geo="Global", base=2019, target=2050,
         bound="Global iron & steel sector",
         model="IEA ETP framework (to verify)",
         assum="To be extracted", loc="REF-005 pp.54-57 (to review)", status="Not started"),
    dict(id="SC-CEMC-001", ref="REF-008", name="Reference Technology Scenario", abbr="RTS",
         norm="Reference technology", just="IEA 2018 ETP label; tracks stated policies + technology trends",
         defn="IEA ETP RTS (definition to be extracted on review; hits pp.11,20-22).",
         scope="Cross-sector", sector="Cement", geo="Global", base=2017, target=2050,
         bound="Global cement industry",
         model="IEA ETP 2017 framework", assum="To be extracted",
         loc="REF-008 pp.11,20-22 (to review)", status="Not started"),
    dict(id="SC-CEMC-002", ref="REF-008", name="Beyond 2 Degrees Scenario", abbr="B2DS",
         norm="Net-zero/1.5-degree-aligned", just="IEA 2018 ETP most ambitious label; distinct from later NZE",
         defn="IEA ETP B2DS (definition to be extracted on review; hits pp.21-22).",
         scope="Cross-sector", sector="Cement", geo="Global", base=2017, target=2050,
         bound="Global cement industry",
         model="IEA ETP 2017 framework", assum="To be extracted",
         loc="REF-008 pp.21-22 (to review)", status="Not started"),
    dict(id="SC-IAI-001", ref="REF-011", name="Business as Usual", abbr="BAU",
         norm="Baseline/policy-continuation", just="IAI pathway baseline",
         defn="IAI BAU: aluminium demand/supply evolves without additional decarbonisation effort (definition to be extracted).",
         scope="Cross-sector", sector="Aluminium", geo="Global", base=2018, target=2050,
         bound="Global aluminium industry incl. primary/secondary split",
         model="IAI material flow analysis + IEA B2DS alignment",
         assum="Primary demand +40% by 2050; recycled post-consumer >3x",
         loc="REF-011 1.5DS report + exec summary (to review)", status="Not started"),
    dict(id="SC-IAI-002", ref="REF-011", name="1.5 Degree Scenario", abbr="1.5DS",
         norm="Net-zero/1.5-degree-aligned", just="IAI's own 1.5C-aligned label",
         defn="IAI 1.5DS based on IEA Net-Zero by 2050 + IAI material flow analysis and demand scenarios.",
         scope="Cross-sector", sector="Aluminium", geo="Global", base=2018, target=2050,
         bound="Global aluminium industry",
         model="IAI material flow analysis; dataset xlsx available",
         assum="Emissions about -80% by 2050 vs BAU; three pathways (electricity, direct emissions, recycling)",
         loc="REF-011 1.5-Degree-Scenario-FINAL.pdf + '1.5 Scenario Dataset.xlsx'", status="Not started"),
    dict(id="SC-AMON-001", ref="REF-013", name="Stated Policies Scenario", abbr="STEPS",
         norm="Baseline/policy-continuation", just="IEA standard label; ammonia-volume context differs from steel STEPS",
         defn="IEA STEPS for global ammonia production (definition to be extracted; hits pp.12-14).",
         scope="Cross-sector", sector="Fertiliser", geo="Global", base=2020, target=2050,
         bound="Global ammonia/N-fertiliser production",
         model="IEA GEC model (to verify)", assum="To be extracted",
         loc="REF-013 pp.12-14 (to review)", status="Not started"),
    dict(id="SC-AMON-002", ref="REF-013", name="Sustainable Development Scenario", abbr="SDS",
         norm="Net-zero/1.5-degree-aligned", just="IEA SDS label",
         defn="IEA SDS for global ammonia production (definition to be extracted; hits pp.12-14).",
         scope="Cross-sector", sector="Fertiliser", geo="Global", base=2020, target=2050,
         bound="Global ammonia/N-fertiliser production",
         model="IEA GEC model (to verify)", assum="To be extracted",
         loc="REF-013 pp.12-14 (to review)", status="Not started"),
    dict(id="SC-CEMR-001", ref="REF-009", name="Business as Usual", abbr="BAU",
         norm="Baseline/policy-continuation", just="NITI cement roadmap BAU label",
         defn="BAU trajectory of India cement sector in the NITI cement decarbonisation roadmap (definition to be extracted; hits pp.17,23,25,37).",
         scope="National", sector="Cement", geo="India", base=2024, target=2070,
         bound="India cement sector incl. clinker/cement production, energy, process emissions",
         model="MACC-based roadmap analysis",
         assum="To be extracted", loc="REF-009 pp.15-25, 37, 48 (to review)", status="Not started"),
    dict(id="SC-ALUMR-001", ref="REF-012", name="Business as Usual (roadmap baseline)", abbr="BAU",
         norm="Baseline/policy-continuation", just="NITI aluminium roadmap baseline framing",
         defn="BAU baseline of India aluminium roadmap against which MACC abatement options are assessed (to be extracted; MACC hits pp.16,19,50-51).",
         scope="National", sector="Aluminium", geo="India", base=2024, target=2070,
         bound="India aluminium sector",
         model="MACC-based roadmap analysis",
         assum="To be extracted", loc="REF-012 pp.16,19,50-51 (to review)", status="Not started"),
    # ---- MOCK rows (clearly labelled) ----
    dict(id="SC-MOCKA-001", ref="REF-MOCK-A", name="Current Progress", abbr="CP",
         norm="Baseline/policy-continuation",
         just="MOCK - demonstrates that a fictional 'CP' is not equivalent to real CPS labels",
         defn="MOCK ILLUSTRATIVE DATA: fictional 'Current Progress' scenario from Illustrative Research Group A (IRGA-2025).",
         scope="National", sector="Cross-sector", geo="India", base=2024, target=2050,
         bound="MOCK: national industry energy use", model="MOCK: fictional 'GRIDE-1' model",
         assum="MOCK: coal price 100 USD/t rising 2%/yr", loc="MOCK: IRGA-2025 p.12 Table 3", status="Complete"),
    dict(id="SC-MOCKA-002", ref="REF-MOCK-A", name="Net Zero Push", abbr="NZ",
         norm="Net-zero/1.5-degree-aligned",
         just="MOCK - fictional NZ scenario; not the same as any real NZS",
         defn="MOCK ILLUSTRATIVE DATA: fictional accelerated decarbonisation scenario of IRGA-2025.",
         scope="National", sector="Cross-sector", geo="India", base=2024, target=2050,
         bound="MOCK: national industry energy use",
         model="MOCK: fictional 'GRIDE-1' model",
         assum="MOCK: carbon price 25 USD/tCO2 in 2030", loc="MOCK: IRGA-2025 p.12 Table 3", status="Complete"),
    dict(id="SC-MOCKB-001", ref="REF-MOCK-B", name="Steady Growth", abbr="SG",
         norm="Baseline/policy-continuation",
         just="MOCK - sector-level fictional baseline",
         defn="MOCK ILLUSTRATIVE DATA: fictional baseline for sector X plants from Illustrative Research Group B (IRGB-2026).",
         scope="National", sector="Steel", geo="India", base=2025, target=2050,
         bound="MOCK: sector X production and energy",
         model="MOCK: fictional spreadsheet model",
         assum="MOCK: demand grows 4%/yr", loc="MOCK: IRGB-2026 p.8 Fig 2", status="Complete"),
    dict(id="SC-MOCKB-002", ref="REF-MOCK-B", name="Deep Cuts", abbr="DC",
         norm="Net-zero/1.5-degree-aligned",
         just="MOCK - fictional deep-decarbonisation case",
         defn="MOCK ILLUSTRATIVE DATA: fictional deep-cuts scenario of IRGB-2026.",
         scope="National", sector="Steel", geo="India", base=2025, target=2050,
         bound="MOCK: sector X production and energy",
         model="MOCK: fictional spreadsheet model",
         assum="MOCK: hydrogen from 2035 at 1.5 USD/kg", loc="MOCK: IRGB-2026 p.9 Table 5", status="Complete"),
]


def build_scenario_register(wb):
    ws = sheet(wb, "scenarios", SCEN_HEADERS, SCEN_WIDTHS, SCEN_DV)
    rows = []
    for s in SCENS:
        rows.append([
            s["id"], s["ref"], s["name"], s["abbr"], s["norm"], s["just"],
            s["defn"], s["scope"], s["sector"], s["geo"], s["base"], s["target"],
            s["bound"], s["model"], s["assum"], s["loc"], s["status"],
            s.get("notes", ""), "Needs review",
        ])
    add_rows(ws, rows, mock_rows=14)  # rows 15-18 are the 4 MOCK scenarios (REF-MOCK-*)
    # mark mock rows
    for i, s in enumerate(SCENS, 2):
        if s["ref"].startswith("REF-MOCK"):
            for j in range(1, len(SCEN_HEADERS) + 1):
                c = ws.cell(row=i, column=j)
                c.font = MOCK_FONT
                c.fill = MOCK_FILL
    return ws


# ----------------------------------------------------------------------------
# Data extraction workbook
# ----------------------------------------------------------------------------
EX_SHEETS = {
    "quant_observations": dict(
        headers=["Observation_ID", "Reference_ID", "Scenario_ID", "Sector",
                 "Indicator_Variable", "Original_Value", "Original_Unit",
                 "Lower_Bound", "Upper_Bound", "Normalized_Value", "Normalized_Unit",
                 "Year_Period", "Geography", "Technology_Process", "Scope_Boundary",
                 "Source_Location", "Source_Excerpt_Or_Paraphrase", "Extraction_Status",
                 "Conversion_Method_Rationale", "Uncertainty_Caveats", "Reviewer_Status", "Mock"],
        widths=[14, 12, 14, 12, 30, 14, 16, 10, 10, 14, 14, 12, 12, 22, 26, 26, 56, 14, 40, 30, 12, 8],
        dv={"Extraction_Status": '"Not started,In progress,Complete,Verified"',
            "Reviewer_Status": '"Needs review,In review,Reviewed"',
            "Mock": '"MOCK,REAL"'}),
    "qual_observations": dict(
        headers=["Qual_ID", "Reference_ID", "Scenario_ID", "Sector_Scope", "Topic",
                 "Source_Statement_Or_Faithful_Summary", "Original_Terminology",
                 "Researcher_Interpretation", "Source_Location", "Status",
                 "Notes_Review", "Mock"],
        widths=[14, 12, 14, 14, 24, 60, 30, 46, 26, 14, 30, 8],
        dv={"Status": '"Not started,In progress,Complete,Verified"',
            "Mock": '"MOCK,REAL"'}),
    "assumptions": dict(
        headers=["Assumption_ID", "Reference_ID", "Scenario_ID", "Topic_Category",
                 "Source_Wording_Or_Faithful_Summary", "Assumption_Value_Description",
                 "Unit", "Sector", "Geography", "Time_Period", "Source_Location",
                 "Clarity_Confidence", "Researcher_Interpretation", "Review_Status", "Mock"],
        widths=[14, 12, 14, 22, 60, 40, 14, 12, 12, 14, 26, 16, 46, 12, 8],
        dv={"Clarity_Confidence": '"Clear,Unclear,Needs review"',
            "Review_Status": '"Needs review,In review,Reviewed"',
            "Mock": '"MOCK,REAL"'}),
    "evidence": dict(
        headers=["Evidence_ID", "Reference_ID", "Scenario_ID", "Linked_IDs",
                 "Source_Location", "URL_Or_Local_File", "Exact_Excerpt_Or_Evidence_Note",
                 "Evidence_Type", "Verification_Status", "Reviewer_Notes", "Mock"],
        widths=[14, 12, 14, 24, 26, 40, 60, 18, 16, 30, 8],
        dv={"Evidence_Type": '"Quote,Table,Figure,Dataset,Derived,Page paraphrase"',
            "Verification_Status": '"Unverified,Verified,Disputed"',
            "Mock": '"MOCK,REAL"'}),
    "model_mapping": dict(
        headers=["Mapping_ID", "Linked_IDs", "Reference_ID", "Scenario_ID",
                 "Proposed_Model_Variable", "Model_Input_Group", "Target_Unit",
                 "Target_Year_Timestep", "Transformation_Required", "Mapping_Status",
                 "Rationale", "Evidence_ID", "Reviewer_Notes", "Mock"],
        widths=[14, 24, 12, 14, 30, 20, 14, 16, 40, 14, 46, 14, 30, 8],
        dv={"Mapping_Status": '"Provisional,Accepted,Rejected,Superseded"',
            "Mock": '"MOCK,REAL"'}),
}

# seed rows. MOCK_* rows are illustrative fiction (mock-styled by ID via
# colour_mock_rows); *_REAL_* rows carry values actually read from repo
# documents during the 2026-09 audit, with full provenance.
QUANT_ROWS = [
    ["QO-MOCK-001", "REF-MOCK-A", "SC-MOCKA-001", "Steel", "crude steel production",
     624, "Mt", None, None, 624, "Mt", 2050, "India", "all routes", "national production",
     "MOCK: IRGA-2025 p.12 Table 3", "MOCK: 'Steel output reaches 624 Mt by 2050 under Current Progress.'",
     "Complete", "none (unit as reported)", "MOCK data - no real source", "Needs review", "MOCK"],
    ["QO-MOCK-002", "REF-MOCK-B", "SC-MOCKB-001", "Steel", "crude steel production",
     600, "Mt", 560, 640, 600, "Mt", 2050, "India", "all routes", "national production",
     "MOCK: IRGB-2026 p.8 Fig 2", "MOCK: 'Baseline output 600 Mt (560-640) in 2050.'",
     "Complete", "range mid-point shown as value; bounds in dedicated columns",
     "MOCK data - range preserved in bounds", "Needs review", "MOCK"],
    ["QO-MOCK-003", "REF-MOCK-A", "SC-MOCKA-002", "Steel", "CO2 intensity",
     1.20, "tCO2/t steel", None, None, 1.20, "tCO2/t steel", 2050, "India", "H2-DRI blend",
     "Scope 1+2", "MOCK: IRGA-2025 p.14 Table 4", "MOCK: 'Specific emissions fall to 1.2 tCO2/t under Net Zero Push.'",
     "Complete", "none", "MOCK data", "Needs review", "MOCK"],
    ["QO-MOCK-004", "REF-MOCK-B", "SC-MOCKB-002", "Steel", "CO2 intensity",
     950, "kgCO2/t steel", None, None, 0.95, "tCO2/t steel", 2050, "India", "H2-DRI blend",
     "Scope 1+2", "MOCK: IRGB-2026 p.9 Table 5", "MOCK: 'Deep Cuts reaches 950 kgCO2/t in 2050.'",
     "Complete", "kgCO2/t -> tCO2/t divide by 1000 (documented)",
     "MOCK data", "Needs review", "MOCK"],
    # ---- REAL rows (added during 2026-09-27 audit; provenance verified) ----
    ["QO-REAL-001", "REF-004", "SC-NITIV4-001", "Cement", "cement production",
     1592, "Mt", None, None, 1592, "Mt", 2050, "India", "all routes",
     "national cement production (Vol.4 Exec Summary Indicator Snapshot)",
     "REF-004 PDF p.25 (printed p.xxiii) Table E1",
     "'Cement (million tonnes) 1592 1985 1592 1985' - printed value 1592 Mt in 2050; "
     "identical under CPS and NZS in the same table row (NZS value applies to SC-NITIV4-002 too)",
     "Complete", "none (unit as reported)",
     "Exec-Summary snapshot; identical for CPS and NZS; cross-check against the main cement "
     "chapter pending human review", "Needs review", "REAL"],
    ["QO-REAL-002", "REF-004", "SC-NITIV4-001", "Cement", "cement production",
     1985, "Mt", None, None, 1985, "Mt", 2070, "India", "all routes",
     "national cement production (Vol.4 Exec Summary Indicator Snapshot)",
     "REF-004 PDF p.25 (printed p.xxiii) Table E1",
     "'Cement (million tonnes) 1592 1985 1592 1985' - printed value 1985 Mt in 2070; "
     "identical under CPS and NZS in the same table row (NZS value applies to SC-NITIV4-002 too)",
     "Complete", "none (unit as reported)",
     "CONFLICTS with PROJECT_STATE.md L287 ('2070 CPS: ~800 Mt') and sectors.ts L535 (2070: 1900) - "
     "see GAP-REAL-001 and CMP-REAL-001; no averaging; value chosen = none (unresolved)",
     "Needs review", "REAL"],
]
QUAL_ROWS = [
    ["QL-MOCK-001", "REF-MOCK-A", "SC-MOCKA-002", "Steel", "hydrogen readiness",
     "MOCK: 'Industry will require certified green hydrogen supply corridors before 2040.'",
     "green hydrogen supply corridors",
     "INTERPRETATION (mock): implies infrastructure constraint precedes H2-DRI uptake",
     "MOCK: IRGA-2025 p.15", "Complete", "mock illustration", "MOCK"],
    ["QL-MOCK-002", "REF-MOCK-B", "SC-MOCKB-002", "Steel", "scrap availability",
     "MOCK: 'Scrap collection is assumed to double by 2050 with policy support.'",
     "scrap collection", "INTERPRETATION (mock): endogenous scrap supply considered",
     "MOCK: IRGB-2026 p.10", "Complete", "mock illustration", "MOCK"],
]
ASSUM_ROWS = [
    ["AS-MOCK-001", "REF-MOCK-A", "SC-MOCKA-001", "fuel price",
     "MOCK: 'Coal assumed at USD 100/t escalating 2% annually.'",
     "100 USD/t coal, +2%/yr escalation", "USD/t", "Cross-sector", "India", "2024-2050",
     "MOCK: IRGA-2025 p.12", "Clear", "none", "Needs review", "MOCK"],
    ["AS-MOCK-002", "REF-MOCK-B", "SC-MOCKB-002", "hydrogen cost",
     "MOCK: 'Green hydrogen at USD 1.5/kg from 2035.'",
     "1.5 USD/kg H2 from 2035", "USD/kg", "Steel", "India", "2035-2050",
     "MOCK: IRGB-2026 p.9 Table 5", "Clear", "none", "Needs review", "MOCK"],
    ["AS-MOCK-003", "REF-MOCK-A", "SC-MOCKA-002", "grid emission factor",
     "MOCK: no grid EF statement found in scenario chapter pp.12-16 - NOT REPORTED THERE (annexes not reviewed)",
     "", "", "Cross-sector", "India", "2024-2050",
     "MOCK: IRGA-2025 scenario chapter pp.12-16 (absence verified there only; annexes NOT reviewed)",
     "Unclear",
     "MOCK illustration of a scoped 'not reported in the reviewed pages' case", "Needs review", "MOCK"],
    # ---- REAL rows (added during 2026-09-27 audit; provenance verified) ----
    ["AS-REAL-001", "REF-004", "SC-NITIV4-001", "clinker ratio",
     "Vol.4 Exec Summary Table E1 lists 'Cement - Cinker Ratio 0.65 0.6 0.62 0.55' (CPS 2050/2070, NZS 2050/2070)",
     "0.65 clinker-to-cement ratio in 2050 under CPS", "ratio (t clinker / t cement)", "Cement", "India",
     "2050 (CPS); 2070 CPS = 0.60; NZS 2050/2070 = 0.62/0.55",
     "REF-004 PDF p.25 (printed p.xxiii) Table E1",
     "Clear", "faithful transcription; per-scenario values kept separate (no averaging across scenarios)",
     "Needs review", "REAL"],
]
EVID_ROWS = [
    ["EV-MOCK-001", "REF-MOCK-A", "SC-MOCKA-001", "QO-MOCK-001",
     "MOCK: IRGA-2025 p.12 Table 3", "sources/illustrative/MOCK_IRGA_2025.txt",
     "MOCK: Table 3 row 'Steel' shows 624 Mt in 2050 under Current Progress.",
     "Table", "Verified", "mock chain demo; local path points to the actual mock text file", "MOCK"],
    ["EV-MOCK-002", "REF-MOCK-B", "SC-MOCKB-002", "QO-MOCK-004;AS-MOCK-002",
     "MOCK: IRGB-2026 p.9 Table 5", "sources/illustrative/MOCK_IRGB_2026.txt",
     "MOCK: Table 5 'Deep Cuts' shows 950 kgCO2/t and H2 1.5 USD/kg from 2035.",
     "Table", "Verified", "mock chain demo; local path points to the actual mock text file", "MOCK"],
    # ---- REAL rows (added during 2026-09-27 audit; provenance verified) ----
    ["EV-REAL-001", "REF-004", "SC-NITIV4-001", "QO-REAL-001;QO-REAL-002;AS-REAL-001",
     "REF-004 PDF p.25 (printed p.xxiii) Table E1",
     "pdf soyrces/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Sectoral-Insights-Industry (1).pdf (PDF page 25)",
     "Verbatim extraction: 'Cement (million tonnes) 1592 1985 1592 1985' and 'Cement - Cinker Ratio 0.65 0.6 0.62 0.55' "
     "under 'Table E1: Current Policy Scenario vs Net Zero Scenario - 2050 & 2070'",
     "Table", "Verified",
     "text-layer extraction via pypdf during 2026-09-27 audit; table layout verified visually in same session",
     "REAL"],
    ["EV-REAL-002", "REF-021", "SC-NITIV4-001", "QO-REAL-002",
     "PROJECT_STATE.md section 8 'Calibration Anchors (per sector)', Cement block",
     "PROJECT_STATE.md (line 287)",
     "Verbatim: 'Production 2024: 390 Mt | 2070 CPS: ~800 Mt | 2070 NZS: ~700 Mt' and L288: "
     "'CO2 intensity CPS 2070: 0.52 tCO2/t | NZS 2070: 0.12 tCO2/t'",
     "Page paraphrase", "Verified",
     "existing project file states values WITHOUT an in-file source citation; provenance of the ~800/~700 figures is unknown",
     "REAL"],
    ["EV-REAL-003", "REF-022", "SC-NITIV4-001", "QO-REAL-002",
     "unified-frontend/lib/sectors.ts CEMENT.vol4.demand (line 535); citation string lines 543-545",
     "unified-frontend/lib/sectors.ts (line 535)",
     "Verbatim: 'demand: { 2024: 395, 2050: 1550, 2070: 1900 }' with citation 'NITI Aayog (2026). Sectoral Insights: "
     "Industry (Vol. 4), Ch. 3.2...' - values attributed to Vol.4 Ch. 3.2, which this audit could NOT confirm",
     "Page paraphrase", "Verified",
     "values are in the code file, but the cited Vol.4 'Ch. 3.2' location could not be confirmed by full-document "
     "text search; possible chart-image-only data; DO NOT cite Vol.4 for 1550/1900 until page-verified",
     "REAL"],
]
MAP_ROWS = [
    ["MM-MOCK-001", "QO-MOCK-001", "REF-MOCK-A", "SC-MOCKA-001",
     "demand_anchor_steel_2050", "demand", "Mt", 2050,
     "none - unit matches", "Provisional",
     "maps to ITL demand_anchors pattern (steel backends use {2024:144,2050:500,2070:821} style anchors)",
     "EV-MOCK-001", "provisional only", "MOCK"],
    ["MM-REAL-001", "QO-REAL-002", "REF-004", "SC-NITIV4-001",
     "demand_anchor_cement_2070_CANDIDATE", "demand", "Mt", 2070,
     "none - unit matches; NOT APPLIED until discrepancy GAP-REAL-001 is resolved",
     "Provisional",
     "candidate anchor only; existing backend keeps ~800 (PROJECT_STATE.md) and frontend shows 1900 (sectors.ts); "
     "Table E1 says 1985; a human must decide which measure/boundary each figure represents",
     "EV-REAL-001", "provisional; blocked on GAP-REAL-001 resolution", "REAL"],
    ["MM-MOCK-002", "QO-MOCK-004", "REF-MOCK-B", "SC-MOCKB-002",
     "co2_intensity_target_2050", "emissions", "tCO2/t", 2050,
     "kgCO2/t -> tCO2/t (divide 1000); conversion recorded on QO-MOCK-004",
     "Provisional", "comparison target for model output", "EV-MOCK-002", "provisional only", "MOCK"],
]


def build_extraction_workbook(wb):
    for name, spec in EX_SHEETS.items():
        ws = sheet(wb, name, spec["headers"], spec["widths"], spec["dv"])
        seeds = {"quant_observations": QUANT_ROWS, "qual_observations": QUAL_ROWS,
                 "assumptions": ASSUM_ROWS, "evidence": EVID_ROWS,
                 "model_mapping": MAP_ROWS}.get(name, [])
        add_rows(ws, seeds)
        colour_mock_rows(ws, len(spec["headers"]))
    return wb


# ----------------------------------------------------------------------------
# Assumption comparison
# ----------------------------------------------------------------------------
AC_HEADERS = ["Comparison_ID", "Comparison_Topic", "Reference_ID", "Scenario_ID",
              "Scope_Level", "Sector", "Source_Original_Assumption_Wording",
              "Normalized_Comparison_Category", "Original_Value_Description", "Unit",
              "Time_Period", "Boundary_Definition", "Comparability_Status",
              "Key_Difference", "Evidence_ID", "Source_Location", "Researcher_Notes",
              "Review_Status", "Mock"]
AC_WIDTHS = [14, 26, 12, 14, 12, 12, 60, 24, 30, 12, 14, 34, 18, 46, 14, 26, 40, 12, 8]
AC_DV = {"Comparability_Status": '"Comparable,Partially comparable,Not comparable,Needs review"'}
AC_ROWS = [
    ["CMP-MOCK-001", "2050 steel demand", "REF-MOCK-A", "SC-MOCKA-001", "National", "Steel",
     "MOCK: 'Steel output reaches 624 Mt by 2050 under Current Progress.'",
     "steel production 2050", "624", "Mt", "2050", "national production", "Partially comparable",
     "MOCK: point value vs IRGB-2026 range 560-640 Mt; mid-points differ by 24 Mt",
     "EV-MOCK-001", "MOCK: IRGA-2025 p.12 Table 3",
     "MOCK demo: two fictional sources disagree; values preserved, no averaging", "Needs review", "MOCK"],
    ["CMP-MOCK-002", "2050 steel demand", "REF-MOCK-B", "SC-MOCKB-001", "National", "Steel",
     "MOCK: 'Baseline output 600 Mt (560-640) in 2050.'",
     "steel production 2050", "600 (560-640)", "Mt", "2050", "national production", "Partially comparable",
     "MOCK: range reported instead of point value",
     "EV-MOCK-001", "MOCK: IRGB-2026 p.8 Fig 2", "MOCK demo: ranges kept as bounds", "Needs review", "MOCK"],
    ["CMP-MOCK-003", "2050 CO2 intensity", "REF-MOCK-A", "SC-MOCKA-002", "National", "Steel",
     "MOCK: 'Specific emissions fall to 1.2 tCO2/t under Net Zero Push.'",
     "steel CO2 intensity 2050", "1.20", "tCO2/t", "2050", "Scope 1+2", "Partially comparable",
     "MOCK: boundary stated as Scope 1+2; IRGB-2026 does not state scope boundary -> treat with caution",
     "EV-MOCK-002", "MOCK: IRGA-2025 p.14 Table 4", "MOCK demo: boundary mismatch flagged", "Needs review", "MOCK"],
    ["CMP-MOCK-004", "2050 CO2 intensity", "REF-MOCK-B", "SC-MOCKB-002", "National", "Steel",
     "MOCK: 'Deep Cuts reaches 950 kgCO2/t in 2050.'",
     "steel CO2 intensity 2050", "0.95 (converted from 950 kgCO2/t)", "tCO2/t", "2050",
     "not stated by source", "Partially comparable",
     "MOCK: scope boundary NOT REPORTED by source; conversion documented on QO-MOCK-004",
     "EV-MOCK-002", "MOCK: IRGB-2026 p.9 Table 5", "MOCK demo: converted value kept alongside original", "Needs review", "MOCK"],
    ["CMP-MOCK-005", "grid emission factor trajectory", "REF-MOCK-A", "SC-MOCKA-002", "National", "Cross-sector",
     "MOCK: (no statement found in scenario chapter)", "grid EF", "NOT REPORTED", "",
     "2024-2050", "", "Not comparable",
     "MOCK: source does not provide grid EF; cannot compare without inventing values",
     "", "MOCK: IRGA-2025 scenario chapter pp.12-16 (absence verified there only)",
     "MOCK demo: 'Not reported' entry, scoped to reviewed pages", "Needs review", "MOCK"],
    # ---- REAL rows (added during 2026-09-27 audit; provenance verified) ----
    ["CMP-REAL-001", "cement production 2070 (CPS)", "REF-004", "SC-NITIV4-001", "National", "Cement",
     "Table E1 printed value: 'Cement (million tonnes) 1592 1985 1592 1985' -> 1985 Mt in 2070",
     "cement production 2070", "1985", "Mt", "2070",
     "national cement production (measure as printed; boundary detail not stated in Exec Summary)",
     "Not comparable",
     "NOT the same measure/year-context as PROJECT_STATE.md L287 ('2070 CPS: ~800 Mt') or sectors.ts L535 "
     "(2070: 1900); Table E1 also shows identical 2050/2070 values under CPS and NZS; do NOT reconcile or average",
     "EV-REAL-001", "REF-004 PDF p.25 (printed p.xxiii) Table E1",
     "compared as-is; comparability BLOCKED pending identification of what the ~800 and 1900 figures measure",
     "Needs review", "REAL"],
    ["CMP-REAL-002", "cement production 2070 (CPS)", "REF-021", "SC-NITIV4-001", "National", "Cement",
     "PROJECT_STATE.md L287 verbatim: 'Production 2024: 390 Mt | 2070 CPS: ~800 Mt | 2070 NZS: ~700 Mt'",
     "cement production 2070", "~800 (approximate, tilde-marked)", "Mt", "2070",
     "not stated in PROJECT_STATE.md",
     "Not comparable",
     "no in-file citation; approximate marker suggests it may be a derived/placeholder calibration figure; "
     "differs from Vol.4 Table E1 (1985 Mt) and sectors.ts (1900 Mt)",
     "EV-REAL-002", "PROJECT_STATE.md L287",
     "kept as-is with unknown provenance; flagged for human verification against the original calibration source",
     "Needs review", "REAL"],
    ["CMP-REAL-003", "cement production 2070 (CPS)", "REF-022", "SC-NITIV4-001", "National", "Cement",
     "sectors.ts L535 verbatim: 'demand: { 2024: 395, 2050: 1550, 2070: 1900 }'",
     "cement production 2070", "1900", "Mt", "2070",
     "not stated in code (measure/boundary unknown)",
     "Not comparable",
     "code cites 'NITI Aayog (2026) Vol. 4, Ch. 3.2' but that location could not be confirmed by full-document "
     "text search of the local Vol.4 PDF; the 2050 value (1550) is likewise absent from Table E1 (1592)",
     "EV-REAL-003", "unified-frontend/lib/sectors.ts L535 (citation L543-545)",
     "kept as-is; needs page-level verification against Vol.4 Ch. 3.2 (charts may hold the figures)",
     "Needs review", "REAL"],
]


def build_comparison_workbook(wb):
    ws = sheet(wb, "assumption_comparison", AC_HEADERS, AC_WIDTHS, AC_DV)
    add_rows(ws, AC_ROWS)
    colour_mock_rows(ws, len(AC_HEADERS))
    return ws


# ----------------------------------------------------------------------------
# Gap register
# ----------------------------------------------------------------------------
GAP_HEADERS = ["Gap_ID", "Scope_Level", "Sector", "Topic_Indicator", "Related_Reference_IDs",
               "Related_Scenario_IDs", "What_References_Report", "What_Appears_Absent",
               "Gap_Classification", "Evidence_For_Gap", "Missingness_Status",
               "Why_Status_Selected", "Confidence_Review", "Potential_Model_Relevance",
               "Research_Notes", "Follow_Up_Action", "Mock"]
GAP_WIDTHS = [12, 12, 12, 26, 24, 24, 54, 46, 20, 50, 16, 46, 14, 34, 36, 40, 8]
GAP_DV = {
    "Missingness_Status": '"Reported,Not reported,Unclear,Not applicable,Not represented,Needs review"',
    "Confidence_Review": '"Low,Medium,High,Needs review"'}
GAP_ROWS = [
    ["GAP-MOCK-001", "National", "Steel", "grid emission factor trajectory",
     "REF-MOCK-A", "SC-MOCKA-002",
     "MOCK: IRGA-2025 Net Zero Push describes demand and CO2 intensity but no grid EF path.",
     "Grid EF values or trajectory absent from scenario chapter.",
     "Candidate data gap", "MOCK: absence verified while reviewing full scenario chapter (p.12-16) for the mock demo.",
     "Needs review", "Reviewed scenario chapter only (pp.12-16); EF never mentioned there; an annex that may "
     "contain EF tables has NOT been obtained, so absence from the whole document is NOT established.",
     "Medium", "Scope 2 emissions of EAF routes depend on grid EF.",
     "mock demonstration row: status corrected from 'Not reported' to 'Needs review' by 2026-09-27 audit "
     "(unreviewed annex cannot be treated as evidence of absence)",
     "obtain annex tables, then re-classify as 'Not reported' only if the full document truly lacks EF values", "MOCK"],
    ["GAP-MOCK-002", "National", "Steel", "2050 CO2 intensity scope boundary",
     "REF-MOCK-B", "SC-MOCKB-002",
     "MOCK: IRGB-2026 reports 950 kgCO2/t for 2050 Deep Cuts.",
     "Whether value covers Scope 1 only or Scope 1+2 is not stated.",
     "Interpretation gap", "MOCK: definition section searched; no boundary statement found.",
     "Unclear", "Value reported but boundary ambiguous -> could mislead cross-source comparison.",
     "Medium",     "affects comparability with other intensity figures",
     "mock demonstration row (status 'Unclear' retained: value is reported, its boundary definition is ambiguous)",
     "check methodology annex of mock source", "MOCK"],
    # ---- REAL rows (added during 2026-09-27 audit; provenance verified) ----
    ["GAP-REAL-001", "National", "Cement", "cement production 2070 (CPS) - conflicting repo figures",
     "REF-004;REF-021;REF-022", "SC-NITIV4-001",
     "Three different values coexist in the repo: (a) NITI Vol.4 Table E1 (PDF p.25 / printed xxiii) prints "
     "'Cement (million tonnes) 1592 1985 1592 1985' - 1985 Mt in 2070, identical under CPS and NZS; "
     "(b) PROJECT_STATE.md L287 states '2070 CPS: ~800 Mt | 2070 NZS: ~700 Mt' with no in-file citation; "
     "(c) unified-frontend/lib/sectors.ts L535 has 'demand: {2024: 395, 2050: 1550, 2070: 1900}' citing 'Vol. 4, Ch. 3.2'.",
     "Which measure, boundary and source generation each figure represents is unknown: Table E1's exact "
     "measure definition (cement vs clinker-basis), PROJECT_STATE.md's provenance, and the Vol.4 location "
     "for the sectors.ts values are all unverified.",
     "Interpretation gap", "EV-REAL-001 (Vol.4 Table E1 verbatim, PDF p.25); EV-REAL-002 (PROJECT_STATE.md L287 "
     "verbatim); EV-REAL-003 (sectors.ts L535 verbatim). Full-text search of all 192 PDF pages found NO "
     "occurrence of 1,550/1,900 (only a false-positive substring in a reference list on p.188).",
     "Unclear", "Values are reported but mutually inconsistent AND their measures/boundaries cannot be "
     "confirmed as identical; 1985/1592 are identical under CPS and NZS in Table E1, unlike the CPS/NZS "
     "spread in PROJECT_STATE.md - a structural difference, not just rounding.",
     "High", "cement demand anchors drive the cement backend calibration; choosing the wrong figure "
     "mis-calibrates all cement scenario runs",
     "steel cross-check PASSED: sectors.ts L~505 vol4 demand {2024:144, 2050:624, 2070:821} exactly matches "
     "Table E1 steel row - so the cement mismatch is specific to cement, not a systematic extraction error",
     "HUMAN REVIEW REQUIRED: locate the cement production pathway table/chart in Vol.4 Ch. 3 and determine "
     "what PROJECT_STATE.md's ~800/~700 and sectors.ts's 1550/1900 measure (e.g. different scenario vintage, "
     "clinker-basis, capacity vs output); until then no value is adopted and no averaging performed", "REAL"],
]


def build_gap_workbook(wb):
    ws = sheet(wb, "gap_register", GAP_HEADERS, GAP_WIDTHS, GAP_DV)
    add_rows(ws, GAP_ROWS)
    colour_mock_rows(ws, len(GAP_HEADERS))
    return ws


# ----------------------------------------------------------------------------
# Research matrix (hand-maintained matrix sheet)
# ----------------------------------------------------------------------------
RM_HEADERS = ["Matrix_ID", "Matrix_Type", "Row_Dimension", "Column_Dimension",
              "Cell_Value_Original", "Cell_Unit", "Cell_Value_Normalized",
              "Normalized_Unit", "Reference_ID", "Scenario_ID", "Observation_Assumption_ID",
              "Comparability_Status", "Missingness_Marking", "Notes"]
RM_WIDTHS = [12, 26, 24, 12, 16, 14, 16, 14, 12, 14, 20, 18, 20, 44]
RM_DV = {"Comparability_Status": '"Comparable,Partially comparable,Not comparable,Needs review"',
         "Missingness_Marking": '"Value,Not reported,Unclear,Not applicable,Not represented,Needs review"'}
RM_ROWS = [
    ["MX-001", "indicator_by_scenario_year", "steel production", "2050",
     624, "Mt", 624, "Mt", "REF-MOCK-A", "SC-MOCKA-001", "QO-MOCK-001", "Partially comparable",
     "Reported", "MOCK: point value"],
    ["MX-002", "indicator_by_scenario_year", "steel production", "2050",
     600, "Mt", 600, "Mt", "REF-MOCK-B", "SC-MOCKB-001", "QO-MOCK-002", "Partially comparable",
     "Reported", "MOCK: range 560-640; bounds on observation row"],
    ["MX-003", "indicator_by_scenario_year", "steel CO2 intensity", "2050",
     1.20, "tCO2/t", 1.20, "tCO2/t", "REF-MOCK-A", "SC-MOCKA-002", "QO-MOCK-003", "Partially comparable",
     "Reported", "MOCK: Scope 1+2 stated"],
    ["MX-004", "indicator_by_scenario_year", "steel CO2 intensity", "2050",
     950, "kgCO2/t", 0.95, "tCO2/t", "REF-MOCK-B", "SC-MOCKB-002", "QO-MOCK-004", "Partially comparable",
     "Reported", "MOCK: converted; boundary not stated"],
    ["MX-REAL-001", "indicator_by_scenario_year", "cement production", "2070",
     1985, "Mt", 1985, "Mt", "REF-004", "SC-NITIV4-001", "QO-REAL-002", "Not comparable",
     "Reported",
     "REAL: Vol.4 Table E1 (PDF p.25/xxiii) value, verbatim; NOT comparable with PROJECT_STATE.md ~800 or "
     "sectors.ts 1900 - see GAP-REAL-001/CMP-REAL-001..003; no averaging; unresolved"],
    ["MX-005", "indicator_by_scenario_year", "grid EF", "2050",
     "", "", "", "", "REF-MOCK-A", "SC-MOCKA-002", "AS-MOCK-003", "Not comparable",
     "Not reported", "MOCK: absence preserved, cell NOT filled with a guess"],
]


def build_matrix_workbook(wb):
    ws = sheet(wb, "research_matrix", RM_HEADERS, RM_WIDTHS, RM_DV)
    add_rows(ws, RM_ROWS)
    colour_mock_rows(ws, len(RM_HEADERS))
    return ws


# ----------------------------------------------------------------------------
# main
# ----------------------------------------------------------------------------
def main():
    made = []
    for fname, builder in [
        ("source_register.xlsx", None),
        ("scenario_register.xlsx", None),
        ("data_extraction.xlsx", None),
        ("assumption_comparison.xlsx", None),
        ("gap_register.xlsx", None),
        ("research_matrix.xlsx", None),
    ]:
        wb = Workbook()
        wb.remove(wb.active)
        if fname == "source_register.xlsx":
            build_reference_register(wb)
        elif fname == "scenario_register.xlsx":
            build_scenario_register(wb)
        elif fname == "data_extraction.xlsx":
            build_extraction_workbook(wb)
        elif fname == "assumption_comparison.xlsx":
            build_comparison_workbook(wb)
        elif fname == "gap_register.xlsx":
            build_gap_workbook(wb)
        elif fname == "research_matrix.xlsx":
            build_matrix_workbook(wb)
        path = os.path.join(ROOT, fname)
        wb.save(path)
        made.append(path)
    print("Created:")
    for m in made:
        print("  ", os.path.relpath(m, os.path.dirname(ROOT)))


if __name__ == "__main__":
    main()
