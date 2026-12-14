// Auto-extracted from reference_data_workflow/ workbooks. Do not edit by hand.
// Regenerate via the scratch script that reads source_register.xlsx,
// data_extraction.xlsx, and gap_register.xlsx.

export interface Source {
  id: string; title: string; institution: string; year: number | null;
  scope: string; sector: string; geography: string; category: string; url: string;
}
export const SOURCES: Source[] = [
  // NOTE: this array includes 3 entries tagged category:"Internal"
  // (REF-020, REF-021, REF-022 -- this project's own repo files/workbooks,
  // not external publications) and 1 entry (REF-023) that is an evidence
  // extract from REF-004, not an independent source. Any UI claim of
  // "N external/cited/published sources" must use EXTERNAL_SOURCES below,
  // never SOURCES.length directly -- conflating internal project documents
  // with external published evidence was flagged as a real bug 2026-12-14.
  {
    "id": "REF-001",
    "title": "Scenarios Towards Viksit Bharat and Net Zero: An Overview (Vol. 1)",
    "institution": "NITI Aayog",
    "year": 2026,
    "scope": "National",
    "sector": "Cross-sector",
    "geography": "India",
    "category": "Government",
    "url": "https://www.niti.gov.in/sites/default/files/2026-02/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-%20An-Overview-Vol1.pdf"
  },
  {
    "id": "REF-002",
    "title": "India Energy Outlook 2021 (World Energy Outlook Special Report)",
    "institution": "International Energy Agency (IEA)",
    "year": 2021,
    "scope": "National",
    "sector": "Cross-sector",
    "geography": "India",
    "category": "International organisation",
    "url": "https://www.iea.org/reports/india-energy-outlook-2021"
  },
  {
    "id": "REF-003",
    "title": "CO2 Baseline Database for the Indian Power Sector - User Guide Version 21.0",
    "institution": "Central Electricity Authority (CEA), Ministry of Power",
    "year": 2025,
    "scope": "National",
    "sector": "Cross-sector",
    "geography": "India",
    "category": "Government",
    "url": "https://cea.nic.in/wp-content/uploads/baseline/2025/12/User_Guide_V_21.0.pdf"
  },
  {
    "id": "REF-004",
    "title": "Scenarios Towards Viksit Bharat and Net Zero - Sectoral Insights: Industry (Vol. 4)",
    "institution": "NITI Aayog",
    "year": 2026,
    "scope": "National",
    "sector": "Cross-sector",
    "geography": "India",
    "category": "Government",
    "url": "https://www.niti.gov.in/sites/default/files/2026-02/Scenarios-Towards-Viksit-Bharat-and-Net-Zero-Sectoral-Insights-Industry.pdf"
  },
  {
    "id": "REF-005",
    "title": "Iron and Steel Technology Roadmap",
    "institution": "International Energy Agency (IEA)",
    "year": 2020,
    "scope": "Cross-sector",
    "sector": "Steel",
    "geography": "Global (India coverage)",
    "category": "International organisation",
    "url": "https://www.iea.org/reports/iron-and-steel-technology-roadmap"
  },
  {
    "id": "REF-006",
    "title": "Greening the Steel Sector in India: Roadmap and Action Plan",
    "institution": "Ministry of Steel (MoS), GoI (chapters by CEEW)",
    "year": 2024,
    "scope": "National",
    "sector": "Steel",
    "geography": "India",
    "category": "Government",
    "url": "https://steel.gov.in/sites/default/files/2025-03/GSI%20Report.pdf"
  },
  {
    "id": "REF-007",
    "title": "Advancing India's Green Steel Transition: Leveraging Industrial Clusters to Decarbonise SMEs",
    "institution": "CEEW",
    "year": 2026,
    "scope": "National",
    "sector": "Steel",
    "geography": "India",
    "category": "Research institute",
    "url": "https://www.ceew.in/sites/default/files/sustainable-energy-transition-for-india-sms-steel-sector.pdf"
  },
  {
    "id": "REF-008",
    "title": "Technology Roadmap: Low-Carbon Transition in the Cement Industry",
    "institution": "IEA and WBCSD (CSI)",
    "year": 2018,
    "scope": "Cross-sector",
    "sector": "Cement",
    "geography": "Global (India coverage)",
    "category": "International organisation",
    "url": "https://www.iea.org/reports/technology-roadmap-low-carbon-transition-in-the-cement-industry"
  },
  {
    "id": "REF-009",
    "title": "Roadmap for Cement Sector Decarbonisation",
    "institution": "NITI Aayog (with WRI India)",
    "year": 2026,
    "scope": "National",
    "sector": "Cement",
    "geography": "India",
    "category": "Government",
    "url": "https://www.niti.gov.in/sites/default/files/2026-01/Roadmap_for_Cement_Sector_Decarbonaisation.pdf"
  },
  {
    "id": "REF-010",
    "title": "Evaluating Net-zero for the Indian Aluminium Industry: Marginal Abatement Cost Curves of Carbon Mitigation Technologies",
    "institution": "CEEW",
    "year": 2024,
    "scope": "National",
    "sector": "Aluminium",
    "geography": "India",
    "category": "Research institute",
    "url": "https://www.ceew.in/sites/default/files/how-can-low-carbon-sustainable-aluminium-reduce-carbon-emissions-in-india.pdf"
  },
  {
    "id": "REF-011",
    "title": "Aluminium Sector Greenhouse Gas Pathways to 2050 (1.5DS report, exec summary, data calculation, dataset)",
    "institution": "International Aluminium Institute (IAI)",
    "year": 2021,
    "scope": "Cross-sector",
    "sector": "Aluminium",
    "geography": "Global",
    "category": "Industry association",
    "url": "https://international-aluminium.org/resources/aluminium-sector-greenhouse-gas-pathways-to-2050-2021/"
  },
  {
    "id": "REF-012",
    "title": "Roadmap for Aluminium Sector Decarbonisation",
    "institution": "NITI Aayog (with WRI India)",
    "year": 2026,
    "scope": "National",
    "sector": "Aluminium",
    "geography": "India",
    "category": "Government",
    "url": "https://www.niti.gov.in/sites/default/files/2026-01/Roadmap_for_Aluminium_Sector_Decarbonisation.pdf"
  },
  {
    "id": "REF-013",
    "title": "Ammonia Technology Roadmap: Towards more sustainable nitrogen fertiliser production",
    "institution": "International Energy Agency (IEA)",
    "year": 2021,
    "scope": "Cross-sector",
    "sector": "Fertiliser",
    "geography": "Global (India coverage)",
    "category": "International organisation",
    "url": "https://www.iea.org/reports/ammonia-technology-roadmap"
  },
  {
    "id": "REF-014",
    "title": "Economic Feasibility of Green Ammonia Use in India's Fertiliser Sector",
    "institution": "CEEW",
    "year": 2024,
    "scope": "National",
    "sector": "Fertiliser",
    "geography": "India",
    "category": "Research institute",
    "url": "https://www.ceew.in/sites/default/files/ammonia-new1.pdf"
  },
  {
    "id": "REF-015",
    "title": "Low-Carbon Thermal Energy Roadmap for the Textile Industry",
    "institution": "Global Efficiency Intelligence (GEI) and Apparel Impact Institute (Aii)",
    "year": 2025,
    "scope": "Cross-sector",
    "sector": "Textiles",
    "geography": "China, India, Vietnam, Bangladesh, Indonesia",
    "category": "Research institute",
    "url": "https://apparelimpact.org/resources/report-low-carbon-thermal-energy-roadmap-for-the-textile-industry/"
  },
  {
    "id": "REF-016",
    "title": "Textile Sector - Energy Efficiency and Decarbonization Opportunities (Knowledge Note, Pakistan Sustainable Energy Series)",
    "institution": "World Bank",
    "year": 2025,
    "scope": "National",
    "sector": "Textiles",
    "geography": "Pakistan (methods transferable)",
    "category": "International organisation",
    "url": "https://documents1.worldbank.org/curated/en/099062425092510999/pdf/P507230-64c0d0bd-6281-4f76-9a13-a1a15448ae7f.pdf"
  },
  {
    "id": "REF-017",
    "title": "CCUS in Clean Energy Transitions",
    "institution": "International Energy Agency (IEA)",
    "year": 2020,
    "scope": "Cross-sector",
    "sector": "Cross-sector",
    "geography": "Global (India coverage)",
    "category": "International organisation",
    "url": "https://www.iea.org/reports/ccus-in-clean-energy-transitions"
  },
  {
    "id": "REF-018",
    "title": "Green Hydrogen Cost Reduction: Scaling up Electrolysers to Meet the 1.5C Climate Goal",
    "institution": "IRENA",
    "year": 2020,
    "scope": "Cross-sector",
    "sector": "Cross-sector",
    "geography": "Global (India coverage)",
    "category": "International organisation",
    "url": "https://www.irena.org/publications/2020/Nov/Green-hydrogen-cost-reduction"
  },
  {
    "id": "REF-019",
    "title": "Roadmap for Green Transition of MSMEs",
    "institution": "NITI Aayog",
    "year": 2026,
    "scope": "National",
    "sector": "Cross-sector",
    "geography": "India",
    "category": "Government",
    "url": "https://www.niti.gov.in/sites/default/files/2026-01/Roadmap_for_Green_Transition_of_MSMEs.pdf"
  },
  {
    "id": "REF-021",
    "title": "PROJECT_STATE.md (India Transition Lab project state document)",
    "institution": "India Transition Lab project (internal)",
    "year": 2026,
    "scope": "Cross-sector",
    "sector": "All five",
    "geography": "India",
    "category": "Internal",
    "url": "(repo file, no external URL)"
  },
  {
    "id": "REF-022",
    "title": "unified-frontend/lib/sectors.ts (frontend sector configuration)",
    "institution": "India Transition Lab project (internal)",
    "year": 2026,
    "scope": "Cross-sector",
    "sector": "All five",
    "geography": "India",
    "category": "Internal",
    "url": "(repo file, no external URL)"
  },
  {
    "id": "REF-023",
    "title": "NITI Aayog (2026) Vol. 4 Table E1 - Exec Summary Indicator Snapshot (evidence extract; parent document REF-004)",
    "institution": "NITI Aayog",
    "year": 2026,
    "scope": "National",
    "sector": "Cement",
    "geography": "India",
    "category": "Government",
    "url": "(extract of REF-004; same file)"
  },
  {
    "id": "REF-020",
    "title": "ITL Complete Data Reference sheets (India_Transition_Lab_Data_Reference_Sheet.xlsx / ITL_Data_Reference_v2.xlsx)",
    "institution": "India Transition Lab project (internal)",
    "year": 2025,
    "scope": "Cross-sector",
    "sector": "All five",
    "geography": "India",
    "category": "Internal",
    "url": "(internal workbook, no external URL)"
  },
  {
    "id": "REF-024",
    "title": "Carbon Credit Trading Scheme (CCTS) — BEE Notification for Iron and Steel Sector 2026",
    "institution": "Bureau of Energy Efficiency (BEE), Government of India",
    "year": 2026,
    "scope": "National",
    "sector": "Steel",
    "geography": "India",
    "category": "Government policy document",
    "url": "https://beeindia.gov.in/show_content.php?lang=1&level=1&ls_id=189&lid=294"
  },
  {
    "id": "REF-025",
    "title": "What does the Carbon Credit Trading Scheme mean for the Indian steel sector?",
    "institution": "LSE Grantham Research Institute on Climate Change and the Environment",
    "year": 2025,
    "scope": "National",
    "sector": "Steel",
    "geography": "India",
    "category": "Policy brief / research paper",
    "url": "https://www.lse.ac.uk/granthaminstitute/wp-content/uploads/2025/08/What-does-the-CCTS-mean-for-the-Indian-steel-sector.pdf"
  },
  {
    "id": "REF-026",
    "title": "National Green Hydrogen Mission (NGHM) — Framework, Targets and Cost Trajectories",
    "institution": "Ministry of New and Renewable Energy (MNRE), Government of India",
    "year": 2023,
    "scope": "National",
    "sector": "Cross-sector",
    "geography": "India",
    "category": "Government policy document",
    "url": "https://mnre.gov.in/hydrogen/"
  }
];

/** Externally published sources only (excludes this project's own internal
 *  documents: REF-020, REF-021, REF-022). Use this, not SOURCES.length,
 *  for any "N sources/citations/publications" count shown to a reader. */
export const EXTERNAL_SOURCES: Source[] = SOURCES.filter(s => s.category !== "Internal");

/** Unique external publications (collapses REF-023, an evidence extract
 *  of REF-004's Table E1, back into its parent document for counting
 *  purposes -- an extract is not an independent publication). */
export const UNIQUE_EXTERNAL_PUBLICATIONS: Source[] = EXTERNAL_SOURCES.filter(s => s.id !== "REF-023");

export interface DataPoint {
  id: string; ref: string; sector: string; variable: string;
  value: number | string | null; unit: string;
  lower: number | string | null; upper: number | string | null;
}
export const DATA_POINTS: DataPoint[] = [
  {
    "id": "QO-REAL-001",
    "ref": "REF-004",
    "sector": "Cement",
    "variable": "cement production",
    "value": 1592,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-002",
    "ref": "REF-004",
    "sector": "Cement",
    "variable": "cement production",
    "value": 1985,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-003",
    "ref": "REF-004",
    "sector": "Steel",
    "variable": "crude steel production",
    "value": 144.29,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-004",
    "ref": "REF-004",
    "sector": "Steel",
    "variable": "crude steel production",
    "value": 624,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-005",
    "ref": "REF-004",
    "sector": "Steel",
    "variable": "crude steel production",
    "value": 821,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-006",
    "ref": "REF-004",
    "sector": "Steel",
    "variable": "final energy consumption",
    "value": 69,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-007",
    "ref": "REF-004",
    "sector": "Steel",
    "variable": "final energy consumption",
    "value": 251,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-008",
    "ref": "REF-004",
    "sector": "Steel",
    "variable": "final energy consumption",
    "value": 155,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-009",
    "ref": "REF-004",
    "sector": "Steel",
    "variable": "CO2 emission intensity",
    "value": 2.54,
    "unit": "tCO2/t crude steel",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-010",
    "ref": "REF-004",
    "sector": "Steel",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 44,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-011",
    "ref": "REF-004",
    "sector": "Steel",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 62,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-012",
    "ref": "REF-004",
    "sector": "Steel",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 74,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-013",
    "ref": "REF-004",
    "sector": "Steel",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 95,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-014",
    "ref": "REF-004",
    "sector": "Steel",
    "variable": "green hydrogen final energy",
    "value": 81,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-015",
    "ref": "REF-004",
    "sector": "Cement",
    "variable": "cement production",
    "value": 451,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-016",
    "ref": "REF-004",
    "sector": "Cement",
    "variable": "cement production",
    "value": 1590,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-017",
    "ref": "REF-004",
    "sector": "Cement",
    "variable": "final energy consumption",
    "value": 27,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-018",
    "ref": "REF-004",
    "sector": "Cement",
    "variable": "final energy consumption",
    "value": 86,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-019",
    "ref": "REF-004",
    "sector": "Cement",
    "variable": "final energy consumption",
    "value": 98,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-020",
    "ref": "REF-004",
    "sector": "Cement",
    "variable": "final energy consumption",
    "value": 81,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-021",
    "ref": "REF-004",
    "sector": "Cement",
    "variable": "final energy consumption",
    "value": 89,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-022",
    "ref": "REF-004",
    "sector": "Cement",
    "variable": "CO2 emission intensity",
    "value": 0.61,
    "unit": "tCO2/t cement",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-023",
    "ref": "REF-004",
    "sector": "Cement",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 10,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-024",
    "ref": "REF-004",
    "sector": "Cement",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 21,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-025",
    "ref": "REF-004",
    "sector": "Cement",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 26,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-026",
    "ref": "REF-004",
    "sector": "Cement",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 39,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-027",
    "ref": "REF-004",
    "sector": "Aluminium",
    "variable": "aluminium production",
    "value": 38,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-028",
    "ref": "REF-004",
    "sector": "Aluminium",
    "variable": "final energy consumption",
    "value": 7.2,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-029",
    "ref": "REF-004",
    "sector": "Aluminium",
    "variable": "final energy consumption",
    "value": 44,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-030",
    "ref": "REF-004",
    "sector": "Aluminium",
    "variable": "final energy consumption",
    "value": 37,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-031",
    "ref": "REF-004",
    "sector": "Aluminium",
    "variable": "CO2 emission intensity",
    "value": 23.5,
    "unit": "tCO2/t aluminium",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-032",
    "ref": "REF-004",
    "sector": "Aluminium",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 36,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-033",
    "ref": "REF-004",
    "sector": "Aluminium",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 58,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-034",
    "ref": "REF-004",
    "sector": "Aluminium",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 58,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-035",
    "ref": "REF-004",
    "sector": "Aluminium",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 90,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-036",
    "ref": "REF-004",
    "sector": "Textiles",
    "variable": "textile (fibre) production",
    "value": 8,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-037",
    "ref": "REF-004",
    "sector": "Textiles",
    "variable": "textile (fibre) production",
    "value": 53,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-038",
    "ref": "REF-004",
    "sector": "Textiles",
    "variable": "textile (fibre) production",
    "value": 61,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-039",
    "ref": "REF-004",
    "sector": "Textiles",
    "variable": "final energy consumption",
    "value": 7.8,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-040",
    "ref": "REF-004",
    "sector": "Textiles",
    "variable": "final energy multiple of 2025",
    "value": 5.4,
    "unit": "x 2025 level",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-041",
    "ref": "REF-004",
    "sector": "Textiles",
    "variable": "final energy multiple of 2025",
    "value": 4.5,
    "unit": "x 2025 level",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-042",
    "ref": "REF-004",
    "sector": "Textiles",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 41,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-043",
    "ref": "REF-004",
    "sector": "Textiles",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 66,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-044",
    "ref": "REF-004",
    "sector": "Textiles",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 64,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-045",
    "ref": "REF-004",
    "sector": "Textiles",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 100,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-046",
    "ref": "REF-004",
    "sector": "Fertiliser",
    "variable": "urea production",
    "value": 31.41,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-047",
    "ref": "REF-004",
    "sector": "Fertiliser",
    "variable": "DAP production",
    "value": 4.29,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-048",
    "ref": "REF-004",
    "sector": "Fertiliser",
    "variable": "complex fertiliser production",
    "value": 9.54,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-049",
    "ref": "REF-004",
    "sector": "Fertiliser",
    "variable": "final energy consumption",
    "value": 19,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-050",
    "ref": "REF-004",
    "sector": "Fertiliser",
    "variable": "final energy consumption",
    "value": 25,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-051",
    "ref": "REF-004",
    "sector": "Fertiliser",
    "variable": "final energy consumption",
    "value": 23.5,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-052",
    "ref": "REF-004",
    "sector": "Fertiliser",
    "variable": "CO2 emission intensity",
    "value": 0.56,
    "unit": "tCO2/t fertiliser",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-053",
    "ref": "REF-004",
    "sector": "Fertiliser",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 32,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-054",
    "ref": "REF-004",
    "sector": "Fertiliser",
    "variable": "CO2 intensity reduction vs 2025",
    "value": 88,
    "unit": "% reduction vs 2025",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-055",
    "ref": "REF-004",
    "sector": "Fertiliser",
    "variable": "CO2 utilised as feedstock (urea synthesis)",
    "value": 0.73,
    "unit": "tCO2/t urea",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-056",
    "ref": "REF-004",
    "sector": "Cross-sector",
    "variable": "industry final energy consumption",
    "value": 369,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-057",
    "ref": "REF-004",
    "sector": "Cross-sector",
    "variable": "industry final energy consumption",
    "value": 980,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-058",
    "ref": "REF-004",
    "sector": "Cross-sector",
    "variable": "industry final energy consumption",
    "value": 1150,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-059",
    "ref": "REF-004",
    "sector": "Cross-sector",
    "variable": "industry final energy consumption",
    "value": 890,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-060",
    "ref": "REF-004",
    "sector": "Cross-sector",
    "variable": "industry final energy consumption",
    "value": 980,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-061",
    "ref": "REF-004",
    "sector": "Cross-sector",
    "variable": "industry green hydrogen demand",
    "value": 8.4,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-062",
    "ref": "REF-004",
    "sector": "Cross-sector",
    "variable": "industry green hydrogen demand",
    "value": 24,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-063",
    "ref": "REF-004",
    "sector": "Cross-sector",
    "variable": "industry green hydrogen demand",
    "value": 22,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-064",
    "ref": "REF-004",
    "sector": "Cross-sector",
    "variable": "industry green hydrogen demand",
    "value": 42,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-065",
    "ref": "REF-004",
    "sector": "Cross-sector",
    "variable": "CCUS deployment (NZS)",
    "value": 100,
    "unit": "MtCO2/yr",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-066",
    "ref": "REF-004",
    "sector": "Cross-sector",
    "variable": "CCUS deployment (NZS)",
    "value": 1000,
    "unit": "MtCO2/yr",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-067",
    "ref": "REF-004",
    "sector": "Cross-sector",
    "variable": "cumulative investment requirement (NZS)",
    "value": 6.1,
    "unit": "USD trillion (2025-2070)",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-068",
    "ref": "REF-004",
    "sector": "Cross-sector",
    "variable": "cumulative investment requirement (CPS)",
    "value": 3.4,
    "unit": "USD trillion (2025-2070)",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-069",
    "ref": "REF-004",
    "sector": "Cement",
    "variable": "clinker avoided via SCM",
    "value": 100,
    "unit": "Mt/yr",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-070",
    "ref": "REF-001",
    "sector": "Cross-sector",
    "variable": "final energy demand (all sectors)",
    "value": 688,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-071",
    "ref": "REF-001",
    "sector": "Cross-sector",
    "variable": "final energy demand (all sectors)",
    "value": 1617,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-072",
    "ref": "REF-001",
    "sector": "Cross-sector",
    "variable": "final energy demand (all sectors)",
    "value": 1811,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-073",
    "ref": "REF-001",
    "sector": "Cross-sector",
    "variable": "final energy demand (all sectors)",
    "value": 1381,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-074",
    "ref": "REF-001",
    "sector": "Cross-sector",
    "variable": "final energy demand (all sectors)",
    "value": 1465,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-075",
    "ref": "REF-001",
    "sector": "Cross-sector",
    "variable": "CCUS deployment (NZS)",
    "value": 35,
    "unit": "MtCO2/yr",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-076",
    "ref": "REF-001",
    "sector": "Cross-sector",
    "variable": "industry green hydrogen demand",
    "value": 35,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-077",
    "ref": "REF-001",
    "sector": "Cross-sector",
    "variable": "industry green hydrogen demand",
    "value": 19,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-078",
    "ref": "REF-001",
    "sector": "Cross-sector",
    "variable": "industry final energy consumption",
    "value": 1147,
    "unit": "Mtoe",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-079",
    "ref": "REF-001",
    "sector": "Steel",
    "variable": "crude steel production",
    "value": 120,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-080",
    "ref": "REF-001",
    "sector": "Cement",
    "variable": "cement production",
    "value": 360,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-081",
    "ref": "REF-001",
    "sector": "Aluminium",
    "variable": "aluminium production",
    "value": 5.4,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-082",
    "ref": "REF-001",
    "sector": "Textiles",
    "variable": "textile (fibre) production",
    "value": 7.46,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "QO-REAL-083",
    "ref": "REF-001",
    "sector": "Fertiliser",
    "variable": "fertiliser production (major products)",
    "value": 38,
    "unit": "Mt",
    "lower": null,
    "upper": null
  },
  {
    "id": "OBS-STL-001",
    "ref": "REF-006",
    "sector": "Steel",
    "variable": "India average emission intensity",
    "value": "2.54",
    "unit": "tCO₂/tcs",
    "lower": null,
    "upper": null
  },
  {
    "id": "OBS-STL-002",
    "ref": "REF-006",
    "sector": "Steel",
    "variable": "Coal-DRI specific energy consumption (India average)",
    "value": "7.0",
    "unit": "Gcal/t-DRI",
    "lower": null,
    "upper": null
  },
  {
    "id": "OBS-STL-003",
    "ref": "REF-006",
    "sector": "Steel",
    "variable": "Coal-DRI theoretical minimum SEC",
    "value": "5.3",
    "unit": "Gcal/t-DRI",
    "lower": null,
    "upper": null
  },
  {
    "id": "OBS-STL-004",
    "ref": "REF-005",
    "sector": "Steel",
    "variable": "India scrap share in steel production (IEA SDS 2050)",
    "value": "25",
    "unit": "%",
    "lower": null,
    "upper": null
  },
  {
    "id": "OBS-STL-005",
    "ref": "REF-005",
    "sector": "Steel",
    "variable": "India BF-BOF with CCS — share of production (IEA SDS 2050)",
    "value": "20",
    "unit": "% of India production",
    "lower": "15",
    "upper": "25"
  },
  {
    "id": "OBS-STL-006",
    "ref": "REF-024",
    "sector": "Steel",
    "variable": "CCTS required emission intensity reduction range (steel sector)",
    "value": "5.5",
    "unit": "% reduction from baseline",
    "lower": "2.1",
    "upper": "9.3"
  },
  {
    "id": "OBS-STL-007",
    "ref": "REF-024",
    "sector": "Steel",
    "variable": "CCTS Phase 1 carbon credit price range (India)",
    "value": "12.5",
    "unit": "USD/tCO₂e",
    "lower": "5",
    "upper": "47"
  },
  {
    "id": "OBS-STL-008",
    "ref": "REF-026",
    "sector": "Steel",
    "variable": "NGHM official green H₂ cost target 2030",
    "value": "2.0",
    "unit": "USD/kg H₂",
    "lower": "1.2",
    "upper": "2.0"
  },
  {
    "id": "OBS-STL-009",
    "ref": "REF-026",
    "sector": "Steel",
    "variable": "Observed green H₂ auction price India (IOC Jun 2025)",
    "value": "4.67",
    "unit": "USD/kg H₂",
    "lower": "4.4",
    "upper": "4.67"
  },
  {
    "id": "OBS-STL-010",
    "ref": "REF-007",
    "sector": "Steel",
    "variable": "Coal-DRI emission intensity (cluster average)",
    "value": "2.07",
    "unit": "tCO₂/t-DRI",
    "lower": "1.8",
    "upper": "2.36"
  },
  {
    "id": "OBS-STL-011",
    "ref": "REF-007",
    "sector": "Steel",
    "variable": "WHR marginal abatement cost (cluster level)",
    "value": "-87.5",
    "unit": "USD/tCO₂",
    "lower": "-153",
    "upper": "-22"
  },
  {
    "id": "OBS-STL-012",
    "ref": "REF-007",
    "sector": "Steel",
    "variable": "Scrap substitution marginal abatement cost (cluster level)",
    "value": "-5.5",
    "unit": "USD/tCO₂",
    "lower": "-7",
    "upper": "-4"
  },
  {
    "id": "OBS-STL-013",
    "ref": "REF-005",
    "sector": "Steel",
    "variable": "Global steel emission intensity (IEA STEPS 2050)",
    "value": "1.1",
    "unit": "tCO₂/t (global average)",
    "lower": null,
    "upper": null
  },
  {
    "id": "OBS-STL-014",
    "ref": "REF-005",
    "sector": "Steel",
    "variable": "Global steel emission intensity (IEA SDS 2050)",
    "value": "0.6",
    "unit": "tCO₂/t (global average)",
    "lower": null,
    "upper": null
  },
  {
    "id": "OBS-STL-015",
    "ref": "REF-006",
    "sector": "Steel",
    "variable": "Green H₂ breakeven cost for steel shaft furnace (MoS-CEEW)",
    "value": "1.39",
    "unit": "USD/kg H₂",
    "lower": "0.75",
    "upper": "2.02"
  }
];

export interface Gap {
  id: string; scope: string; sector: string; topic: string;
  what_sources_report: string; what_is_absent: string;
}
export const GAPS: Gap[] = [
  {
    "id": "GAP-REAL-001",
    "scope": "National",
    "sector": "Cement",
    "topic": "cement production 2070 (CPS) - conflicting repo figures",
    "what_sources_report": "Three different values coexist in the repo: (a) NITI Vol.4 Table E1 (PDF p.25 / printed xxiii) prints 'Cement (million tonnes) 1592 1985 1592 1985' - 1985 Mt in 2070, identical under CPS and NZS; (b) PROJECT_STATE.md L287 states '2070 CPS: ~800 Mt | 2070 NZS: ~700 Mt' with no in-file citation; (c) unified-frontend/lib/sectors.ts L535 has 'demand: {2024: 395, 2050: 1550, 2070: 1900}' citing 'Vol. 4, Ch. 3.2'. | UPDATE 2026-09-27 (§3.2.2 read in full): text prints a SINGLE S-curve — 451 Mt (2025) -> 1,590 (2050) -> ~1,985 (2070) — with identical production in CPS and NZS (§3.1; Vol.1 §5.3 p.87 'both the scenarios use the same production projections'). Table E1 1592/1985 matches text to rounding; §3.3 prints a third minor variant 1,958.",
    "what_is_absent": "Which measure, boundary and source generation each figure represents is unknown: Table E1's exact measure definition (cement vs clinker-basis), PROJECT_STATE.md's provenance, and the Vol.4 location for the sectors.ts values are all unverified. | UPDATE: remaining unknown is now ONLY the provenance of the repo figures: sectors.ts {2024:395, 2050:1550, 2070:1900} and PROJECT_STATE.md {2024:390, CPS ~800, NZS ~700} — no printed Vol.4 value supports any of them; the 'Ch. 3.2' citation is contradicted by the section text itself."
  },
  {
    "id": "GAP-REAL-002",
    "scope": "National",
    "sector": "Cross-sector",
    "topic": "sectors.ts vol4 constants not traceable to cited Vol.4 sections",
    "what_sources_report": "Vol.4 text (read in full for steel/cement/aluminium/textile/fertiliser results sections) prints values that match sectors.ts for steel only; cement/aluminium-intensity/fertiliser/textile-2024 constants do not match any printed text value (CMP-REAL-006..013).",
    "what_is_absent": "Page-level provenance of the sectors.ts vol4 demand/intensity blocks: citation strings 'Ch. 3.2/3.3/3.4/3.5' do not correspond to existing section numbers (results live in §3.2.1-3.2.9); values may come from chart digitisation or an earlier draft."
  },
  {
    "id": "GAP-REAL-003",
    "scope": "National",
    "sector": "Cross-sector",
    "topic": "Vol.1 vs Vol.4 (and intra-Vol.1) internal inconsistencies",
    "what_sources_report": "Industry GH2 2070: CPS 19 (V1 §5.3) vs 24 Mt (V4 §3.3); NZS 35 vs 42 Mt. CCUS 2050 NZS: ~35 (V1) vs ~100 MtCO2/yr (V4). Industry final energy 2070 CPS: 1,147 (V1 text) vs 1,240 (V1 Fig 5.10) vs 1,150 (V4 Table 3.10) Mtoe. Steel scrap 2025 baseline: 18% (V1) / 20% (V4 Table 3.1) / 21% (V4 §2.2.1) / 22% (V4 Fig 3.36, 2020). Vol.1 base-year production: Exec Table E1 127/391 vs §5.3.1 120/360 Mt (2023). Cement 2070: 1,985 (§3.2.2/E1) vs 1,958 (§3.3). Vol.1 industry GH2 2070 also 50 Mt (§4.4.1).",
    "what_is_absent": "Which figure is authoritative per indicator (edition/vintage of model runs) is not stated in either volume."
  },
  {
    "id": "GAP-STL-001",
    "scope": "National",
    "sector": "Steel",
    "topic": "Carbon market mechanism (CCTS intensity vs model absolute carbon price)",
    "what_sources_report": "CCTS (2026) mandates intensity-based compliance with ~$10-15/tCO₂ Phase 1 credit price. LSE Grantham (Aug 2025) confirms targets are insufficient to drive route transitions. BEE requires 2.1-9.3% intensity reduction from 255 steel units.",
    "what_is_absent": "The model uses an absolute carbon price trajectory ($2→$130/tCO₂) with no representation of: (a) the intensity-based compliance mechanism; (b) the weaker near-term carbon signal (~$10-15 vs $25 in CPS 2030); (c) the distinction between compliance units and non-compliance units."
  },
  {
    "id": "GAP-STL-002",
    "scope": "National",
    "sector": "Steel",
    "topic": "Green H₂ cost trajectory optimism vs observed costs and NGHM targets",
    "what_sources_report": "NGHM official 2030 target: $2/kg. Ambitious: ~$1.2/kg. IOC auction Jun 2025: $4.67/kg (current reality). KPMG realistic projection: ~$2/kg by 2030. Only 8,000 tpa commissioned by Feb 2026 vs 5 MTPA target. MoS-CEEW: H₂ viable in steel only below $1/kg.",
    "what_is_absent": "A sensitivity scenario testing delayed H₂ cost reduction is absent. The CPS trajectory ($1.65/kg 2030) sits within the policy target range but is more optimistic than current auction reality. The model has no scenario exploring what happens if H₂ costs remain at $3-4/kg through 2030."
  },
  {
    "id": "GAP-STL-003",
    "scope": "National",
    "sector": "Steel",
    "topic": "CCUS deployment on BF-BOF route (absent from model)",
    "what_sources_report": "IEA SDS India: ~20% of BF-BOF with CCS by 2050 (~70 Mt). MoS-CEEW 2024: CCUS cost ~$35/t current, $20-30 by 2030. CEEW 2026: CCUS dominates volume and CAPEX in cluster decarbonisation (INR 900 crore/tCO₂ captured). Required for residual BF-BOF emissions in net-zero-aligned scenarios.",
    "what_is_absent": "CCUS on BF-BOF is entirely absent from model (explicitly omitted in mode_b_policy.yaml). The ccus override key exists but function unknown."
  },
  {
    "id": "GAP-STL-004",
    "scope": "National",
    "sector": "Steel",
    "topic": "Coal-DRI energy efficiency improvement (CCTS compliance without route switching)",
    "what_sources_report": "India Coal-DRI SEC = 7.0 Gcal/t-DRI vs theoretical 5.3 (24% gap). WHR is cost-saving (-$22 to -$153/tCO₂ MAC). CCTS Phase 1 requires ~5.5% intensity reduction — achievable via WHR alone. LSE Grantham: current CCTS parameters only incentivise incremental EE, not route transitions.",
    "what_is_absent": "sec_improvement is not varied in CPS/NZS baseline scenarios. The model has no scenario testing whether CCTS compliance via EE alone (without H₂-DRI entry) is sufficient to meet the MoS target of 2.2 tCO₂/t by 2030."
  },
  {
    "id": "GAP-STL-005",
    "scope": "National",
    "sector": "Steel",
    "topic": "Scrap utilisation trajectory (CPS below IEA SDS India; potential acceleration under CCTS)",
    "what_sources_report": "IEA SDS India: scrap share ~25% by 2050 (up from 21% in 2019). CEEW 2026: scrap is cost-saving at cluster level (-$4 to -$7/tCO₂). CCTS indirectly incentivises scrap (lower emission intensity for Scrap-EAF vs Coal-DRI). India scrap constrained by collection infrastructure, but in-use stock growing.",
    "what_is_absent": "A \"scrap acceleration\" scenario testing 25-50% by 2070 is absent. CPS flat 20% is actually below the IEA SDS India trajectory."
  }
];
