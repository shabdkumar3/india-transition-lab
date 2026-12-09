"""
PHASE 25D — FINAL BACKEND CLOSURE guardrail tests.

Closes the explicit backend guardrail gaps (Gap 22 of the final closure
brief) that were not yet covered by the existing suite:

1. M1 cost/deployment CSV pairing discipline:
   - all rows remain M1_ANCHOR_ONLY (never promoted/frozen)
   - a cost observation is ONLY paired with technology-compatible capacity
     (Alkaline cost -> Alkaline capacity, PEM cost -> PEM capacity);
     NEVER Alkaline/PEM cost with total or unrelated capacity
   - no interpolated/extrapolated rows may be presented as observations
   - every cost row carries currency + base year

2. FINAL_BACKEND_PARAMETER_INVENTORY completeness (Gap 21):
   - every parameter entering the MILP has the full provenance field set
   - EXTERNAL_PENDING intensities stay NULL — never silently zero
   - priced parameters carry currency + base_year metadata
   - inventory values match the LIVE configs (no drift)

3. FINAL_PARAMETER_READINESS_MATRIX:
   - statuses restricted to the Phase-25D taxonomy
   - consistent with the inventory

4. Official baseline immutability snapshot:
   - the official baseline economics / resource prices still carry only the
     frozen IEA-2020-sourced values (guards against candidate->official leakage)
"""

from __future__ import annotations

import csv
import json
import os

import yaml

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

M1_CSV = os.path.join(PROJECT_ROOT, "data", "external", "m1", "electrolyser_cost_deployment.csv")
M1_BOUNDARY_CSV = os.path.join(PROJECT_ROOT, "M1_BOUNDARY_AUDIT.csv")

# Frozen DB-derived values: Zenodo 16417026 V2.0, coding-friendly cost database V1.0,
# CAPEX-<Tech> Electrolysis sheet, Actual_CAPEX_mean row (Nature Scientific Data 2025,
# DOI 10.1038/s41597-025-05951-4). Extracted and verified to 4 decimal places.
NATURE_DB_VALUES = {
    ("Alkaline", 2015): 1164.59, ("Alkaline", 2016): 1138.42, ("Alkaline", 2017): 978.5,
    ("Alkaline", 2019): 1184.5, ("Alkaline", 2020): 983.65, ("Alkaline", 2021): 965.63,
    ("Alkaline", 2022): 978.5,
    ("PEM", 2015): 2621.81, ("PEM", 2016): 1920.81, ("PEM", 2017): 1670.27,
    ("PEM", 2018): 1252.71, ("PEM", 2020): 1217.46, ("PEM", 2021): 992.23,
    ("PEM", 2022): 1234.76, ("PEM", 2023): 1718.2,
}
INVENTORY_CSV = os.path.join(PROJECT_ROOT, "FINAL_BACKEND_PARAMETER_INVENTORY.csv")
READINESS_JSON = os.path.join(PROJECT_ROOT, "FINAL_PARAMETER_READINESS_MATRIX.json")
BASELINE = os.path.join(PROJECT_ROOT, "configs", "optimization", "baseline.yaml")
INTENSITIES = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml")

ALLOWED_OBS_TYPES = {"historical_snapshot", "historical_parameter", "historical_parameter_bounds", "deployment_anchor"}
TECH_TO_CAP_TECH = {"Alkaline": "Alkaline", "PEM": "PEM"}


def _m1_rows() -> list[dict]:
    with open(M1_CSV, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _inventory() -> list[dict]:
    with open(INVENTORY_CSV, encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------------------
# M1 pairing discipline
# ---------------------------------------------------------------------------
def test_m1_all_rows_anchor_only():
    """No M1 observation may ever be promoted to frozen/optimization input."""
    rows = _m1_rows()
    assert rows, "M1 CSV must not be empty"
    assert all(r["status"] == "M1_ANCHOR_ONLY" for r in rows)


def test_m1_required_columns_present():
    required = {
        "year", "technology", "cumulative_installed_capacity_gw", "cost_low",
        "cost_high", "cost_unit", "currency", "base_year", "system_boundary",
        "geography", "source", "page_or_table", "confidence", "observation_type",
        "status",
    }
    for r in _m1_rows():
        assert required.issubset(r.keys()), f"missing columns in row {r.get('year')}"


def test_m1_no_interpolated_rows_presented_as_observation():
    """Deployment anchors are observed points only; interpolation is banned."""
    rows = _m1_rows()
    for r in rows:
        assert r["observation_type"] in ALLOWED_OBS_TYPES, (
            f"row {r['year']}/{r['technology']} has disallowed observation_type "
            f"{r['observation_type']}"
        )


def test_m1_cost_pairs_technology_compatible_capacity_only():
    """
    A cost row that carries cumulative capacity must pair cost and capacity of
    the SAME technology-year. The paired capacity must equal the corresponding
    IEA deployment anchor value — Alkaline/PEM cost is NEVER paired with total
    or unrelated-technology capacity.
    """
    rows = _m1_rows()
    anchors = {
        (int(r["year"]), r["technology"]): float(r["cumulative_installed_capacity_gw"])
        for r in rows if r["observation_type"] == "deployment_anchor"
    }
    paired = [
        r for r in rows
        if r["cumulative_installed_capacity_gw"] and (r["cost_low"] or r["cost_high"])
    ]
    assert paired, "expected at least one paired cost+capacity row"
    for r in paired:
        tech = r["technology"]
        year = int(r["year"])
        cap = float(r["cumulative_installed_capacity_gw"])
        assert tech in ("Alkaline", "PEM"), (
            f"paired row {year}/{tech}: only tech-specific cost rows may carry capacity"
        )
        assert (year, tech) in anchors, (
            f"paired row {year}/{tech}: no compatible {tech} capacity anchor exists"
        )
        assert abs(cap - anchors[(year, tech)]) < 1e-6, (
            f"paired row {year}/{tech}: capacity {cap} does not match the "
            f"{tech}-specific anchor {anchors[(year, tech)]}"
        )
        assert "Total" not in r["technology"]


def test_m1_cost_rows_carry_currency_and_base_year():
    """Every cost observation must state currency + base year (Gap 14)."""
    rows = _m1_rows()
    cost_rows = [r for r in rows if r["cost_low"] or r["cost_high"]]
    assert cost_rows
    for r in cost_rows:
        assert r["currency"], f"row {r['year']}/{r['technology']} missing currency"
        assert r["base_year"], f"row {r['year']}/{r['technology']} missing base_year"


def test_m1_nature_rows_match_database_values_and_base_year():
    """
    The 15 Nature Scientific Data cost rows must equal the frozen Zenodo DB
    Actual_CAPEX_mean values exactly, carry base_year 2024 (the Nature paper
    standardises ALL values to USD 2024), and be tagged system-level.
    """
    rows = _m1_rows()
    nature = [r for r in rows if "Nature Scientific Data" in (r.get("source") or "")]
    assert len(nature) == 15
    for r in nature:
        key = (r["technology"], int(r["year"]))
        assert key in NATURE_DB_VALUES, f"unexpected Nature row {key}"
        assert abs(float(r["cost_low"]) - NATURE_DB_VALUES[key]) < 0.01, (
            f"Nature row {key} cost {r['cost_low']} drifted from DB value {NATURE_DB_VALUES[key]}"
        )
        assert r["base_year"] == "2024", (
            f"Nature row {key}: base_year must be 2024 (Nature paper standardises to USD 2024)"
        )
        assert "system-level" in (r["system_boundary"] or "").lower()


def test_m1_boundary_audit_csv_complete():
    """Every cost row has a per-row boundary classification in M1_BOUNDARY_AUDIT.csv."""
    assert os.path.exists(M1_BOUNDARY_CSV)
    with open(M1_BOUNDARY_CSV, encoding="utf-8") as f:
        audit = list(csv.DictReader(f))
    cost_rows = [r for r in _m1_rows() if r["cost_low"] or r["cost_high"]]
    assert len(audit) == len(cost_rows) == 18
    for a in audit:
        assert a["stack_vs_system"] in ("SYSTEM", "STACK")
        assert a["observed_vs_projected"] in ("OBSERVED", "PARAMETER")
        assert a["boundary_verification"], f"row {a['row_id']} missing verification"
        assert a["base_year"], f"row {a['row_id']} missing base_year"


# ---------------------------------------------------------------------------
# Parameter inventory completeness
# ---------------------------------------------------------------------------
REQUIRED_FIELDS = {
    "parameter_id", "route", "category", "value", "unit", "currency",
    "base_year", "year", "source", "source_org", "page_or_table",
    "boundary_scope", "population", "provenance", "confidence", "status",
}


def test_inventory_rows_complete():
    inv = _inventory()
    assert inv, "inventory must not be empty"
    for r in inv:
        missing = REQUIRED_FIELDS - set(r.keys())
        assert not missing, f"row {r['parameter_id']} missing fields {missing}"


def test_inventory_pending_values_stay_null_never_zero():
    """
    EXTERNAL_PENDING intensities must remain explicitly null — the inventory
    must never silently convert a missing value to 0. VOM is a separate,
    DOCUMENTED absence (must carry an explanatory note).
    """
    inv = _inventory()
    pending = [r for r in inv if r["provenance"] == "EXTERNAL_PENDING"]
    assert pending
    for r in pending:
        if r["category"] == "VOM":
            # documented absence: allowed to be 0.0 ONLY with an explicit note
            assert "DOCUMENTED" in (r["notes"] or "").upper(), (
                f"{r['parameter_id']}: VOM zero must be an explicit documented absence"
            )
        elif r["category"] == "intensity":
            assert r["value"] not in ("0", "0.0"), (
                f"{r['parameter_id']}: EXTERNAL_PENDING intensity recorded as zero"
            )
        elif r["value"] in ("0", "0.0"):
            assert "absence" in (r["notes"] or "").lower() or "none" in (r["value"].lower()), (
                f"{r['parameter_id']}: pending zero without documented absence note"
            )


def test_inventory_priced_parameters_have_currency_and_base_year():
    priced = [
        r for r in _inventory()
        if r["category"] in ("CAPEX", "FOM", "VOM", "resource_price")
    ]
    assert priced
    for r in priced:
        assert r["currency"] not in ("", "N/A"), f"{r['parameter_id']} missing currency"
        assert r["base_year"] not in ("", "N/A"), f"{r['parameter_id']} missing base_year"


def test_inventory_matches_live_baseline_economics():
    """Inventory values must track the live configs (no drift between layers)."""
    with open(BASELINE, encoding="utf-8") as f:
        baseline = yaml.safe_load(f)
    inv = _inventory()
    by_id = {r["parameter_id"]: r for r in inv}
    econ = baseline["economics"]
    for route in ("BF-BOF", "NG-DRI-EAF", "Scrap-EAF"):
        key = f"CAPEX_ANNUALISED_{route.replace('-', '_')}"
        assert float(by_id[key]["value"]) == pytest.approx(float(econ["capex_annualised_usd_per_t"][route]))
        key = f"OPEX_FIXED_{route.replace('-', '_')}"
        assert float(by_id[key]["value"]) == pytest.approx(float(econ["opex_fixed_usd_per_t"][route]))
    # resource prices
    for res, entry in baseline["resource_prices"].items():
        key = f"PRICE_{res.upper()}"
        assert float(by_id[key]["value"]) == pytest.approx(float(entry["value"]))
        assert by_id[key]["currency"] == "USD"
        assert by_id[key]["base_year"] == "2020"


def test_inventory_matches_live_intensities():
    """Pending intensities in the inventory match the shared registry (null stays null)."""
    with open(INTENSITIES, encoding="utf-8") as f:
        intensities = yaml.safe_load(f)
    inv = {r["parameter_id"]: r for r in _inventory()}
    for row in intensities["resource_intensities"]:
        tech = row["technology_id"]
        res = row["resource_id"]
        pid = f"INTENSITY_LIVE_{res.upper()}_{tech.replace('-', '_')}"
        assert pid in inv, f"live intensity row {pid} missing from inventory"
        inv_val = inv[pid]["value"]
        cfg_val = row["value"]
        if cfg_val is None:
            assert inv_val == "", f"{pid}: pending registry null must stay null"
        else:
            assert float(inv_val) == pytest.approx(float(cfg_val))


# ---------------------------------------------------------------------------
# Readiness matrix
# ---------------------------------------------------------------------------
def test_readiness_matrix_taxonomy_and_consistency():
    with open(READINESS_JSON, encoding="utf-8") as f:
        m = json.load(f)
    taxonomy = {"FROZEN", "CANDIDATE", "SCENARIO", "PROJECT_PROPOSAL", "EXTERNAL_PENDING", "DEFERRED"}
    params = m["parameters"]
    assert params, "readiness matrix must not be empty"
    for p in params:
        assert p["readiness"] in taxonomy, f"{p['parameter_id']}: bad readiness {p['readiness']}"
    inv = _inventory()
    assert len(params) == len(inv)
    inv_status = {r["parameter_id"]: r["status"] for r in inv}
    for p in params:
        assert inv_status[p["parameter_id"]] == p["readiness"], (
            f"{p['parameter_id']}: readiness matrix out of sync with inventory"
        )


# ---------------------------------------------------------------------------
# Official baseline immutability snapshot (candidate -> official leakage)
# ---------------------------------------------------------------------------
def test_official_baseline_economics_snapshot_unchanged():
    """
    Guards against candidate values silently entering the official baseline.

    The baseline now has all 6 routes:
    - BF-BOF, NG-DRI-EAF, Scrap-EAF: IEA 2020 FROZEN EXTERNAL values
    - Coal-DRI-EAF, Coal-DRI-IF, H2-DRI-EAF: cross-reference synthesis
      (PROJECT_PROPOSAL) — explicitly documented, provenance-visible.

    This snapshot test guards the frozen numeric values for all 6 routes.
    """
    with open(BASELINE, encoding="utf-8") as f:
        baseline = yaml.safe_load(f)
    assert set(baseline["enabled_routes"]) == {
        "BF-BOF", "Coal-DRI-EAF", "Coal-DRI-IF", "NG-DRI-EAF", "H2-DRI-EAF", "Scrap-EAF"
    }
    # IEA 2020 FROZEN routes — values must be exact
    capex = baseline["economics"]["capex_annualised_usd_per_t"]
    assert capex["BF-BOF"] == 73.0
    assert capex["NG-DRI-EAF"] == 95.0
    assert capex["Scrap-EAF"] == 46.0
    # Cross-reference synthesis routes (PROJECT_PROPOSAL) — must be present with declared values
    assert capex["Coal-DRI-EAF"] == 82.0
    assert capex["Coal-DRI-IF"] == 61.5
    assert capex["H2-DRI-EAF"] == 64.2
    fom = baseline["economics"]["opex_fixed_usd_per_t"]
    assert fom["BF-BOF"] == 68.0
    assert fom["NG-DRI-EAF"] == 87.0
    assert fom["Scrap-EAF"] == 43.0
    assert fom["Coal-DRI-EAF"] == 35.0
    assert fom["Coal-DRI-IF"] == 26.0
    assert fom["H2-DRI-EAF"] == 27.4


def test_official_baseline_resource_prices_snapshot_unchanged():
    """The official resource prices remain the frozen IEA-2020 main cases."""
    with open(BASELINE, encoding="utf-8") as f:
        baseline = yaml.safe_load(f)
    prices = baseline["resource_prices"]
    expected = {
        "iron_ore": 80.0, "scrap": 250.0, "natural_gas": 6.0,
        "electricity": 45.0, "hydrogen": 1.9, "coking_coal": 140.0,
        "non_coking_coal": 70.0,
    }
    for res, val in expected.items():
        assert float(prices[res]["value"]) == pytest.approx(val), (
            f"official price {res} changed: {prices[res]['value']}"
        )


def test_no_silent_none_to_zero_in_objective_inputs():
    """Enabled-route economics must be explicit floats; VOM 0.0 is the ONLY
    permitted zero and it is the documented EXTERNAL_PENDING absence."""
    from steel_model.optimization.model import load_baseline_inputs

    inputs = load_baseline_inputs(BASELINE, INTENSITIES)
    for r in inputs.routes:
        assert inputs.capex_annualised_usd_per_t[r] is not None, f"{r} CAPEX None"
        assert inputs.opex_fixed_usd_per_t[r] is not None, f"{r} FOM None"
        assert inputs.vom_usd_per_t[r] == 0.0


def test_missing_capex_for_enabled_route_raises_never_zero(tmp_path):
    """A missing CAPEX for an enabled route must raise (KeyError), never silently
    default to 0.0 (Gap 10 / 22: no undocumented None->zero in the objective)."""
    import copy

    import yaml as _yaml
    from steel_model.optimization.model import load_baseline_inputs

    with open(BASELINE, encoding="utf-8") as f:
        cfg = _yaml.safe_load(f)
    bad = copy.deepcopy(cfg)
    del bad["economics"]["capex_annualised_usd_per_t"]["BF-BOF"]
    p = tmp_path / "bad_baseline.yaml"
    p.write_text(_yaml.safe_dump(bad), encoding="utf-8")
    with pytest.raises(Exception):
        load_baseline_inputs(str(p), INTENSITIES)


import pytest  # noqa: E402  (imported after helpers for clarity)


# ---------------------------------------------------------------------------
# Phase 25E — final evidence pack guardrails
# ---------------------------------------------------------------------------
M1_FINAL_DATASET_CSV = os.path.join(PROJECT_ROOT, "M1_FINAL_DATASET.csv")
M1_FINAL_AUDIT_CSV = os.path.join(PROJECT_ROOT, "M1_FINAL_AUDIT.csv")
SCRAP_AVAIL_CSV = os.path.join(PROJECT_ROOT, "SCRAP_AVAILABILITY_SERIES.csv")
MASTER_EVIDENCE_CSV = os.path.join(PROJECT_ROOT, "FINAL_MASTER_EVIDENCE_DATA.csv")
IEA_FOH_PDF = os.path.join(PROJECT_ROOT, "data", "external", "iea_future_of_hydrogen_assumptions_annex.pdf")
IEA_FOH_TXT = os.path.join(PROJECT_ROOT, "data", "external", "extracted", "iea_foh_assumptions_annex.txt")


def _csv_rows(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def test_m1_final_dataset_15_compatible_nature_pairs():
    """Phase 25E final compatibility test: exactly 15 Nature SD pairs pass all
    four compatibility dimensions (technology, year, cost boundary, capacity
    metric) and are marked in_fit_set=TRUE; the 3 IEA/IRENA rows are excluded."""
    rows = _csv_rows(M1_FINAL_DATASET_CSV)
    assert len(rows) == 18
    fit = [r for r in rows if r["in_fit_set"] == "TRUE"]
    assert len(fit) == 15, f"expected 15 vetted pairs, got {len(fit)}"
    for r in fit:
        assert r["compatible"] == "TRUE"
        for dim in ("technology_match", "year_match", "cost_boundary_match", "capacity_metric_match"):
            assert r[dim] == "TRUE", f"pair {r['pair_id']}: {dim} failed"
        assert r["base_year"] == "2024", f"pair {r['pair_id']}: base year must be 2024"
        assert r["currency"] == "USD"
        assert r["technology"] in ("Alkaline", "PEM")
    excluded = [r for r in rows if r["in_fit_set"] == "FALSE"]
    assert len(excluded) == 3
    for r in excluded:
        assert r["compatible"] == "FALSE"
        assert int(r["base_year"]) < 2024  # USD 2018/2019 rows must stay out of the fit set


def test_m1_final_dataset_capacity_matches_iea_anchors():
    """Every vetted pair's cumulative capacity must equal the same-technology
    same-year IEA anchor in the master M1 CSV (pairing discipline, 1e-6)."""
    anchors = {
        (int(r["year"]), r["technology"]): float(r["cumulative_installed_capacity_gw"])
        for r in _m1_rows() if r["observation_type"] == "deployment_anchor"
    }
    for r in _csv_rows(M1_FINAL_DATASET_CSV):
        if r["in_fit_set"] == "TRUE":
            key = (int(r["year"]), r["technology"])
            assert key in anchors, f"pair {r['pair_id']}: no IEA anchor"
            assert abs(float(r["cumulative_capacity_gw"]) - anchors[key]) < 1e-6


def test_m1_final_audit_readiness_flags():
    """M1_FINAL_AUDIT must record: COST=TRUE, DEPLOYMENT=TRUE, PAIRED=TRUE,
    M1_READY=FALSE, FITTED=NOT_FITTED (dataset ready, estimator not fitted)."""
    rows = {r["metric"]: r["value"] for r in _csv_rows(M1_FINAL_AUDIT_CSV)}
    assert rows["COST_DATASET_READY"].startswith("TRUE")
    assert rows["DEPLOYMENT_DATASET_READY"].startswith("TRUE")
    assert rows["PAIRED_DATASET_READY"].startswith("TRUE")
    assert rows["M1_READY"].startswith("FALSE")
    assert rows["FITTED"] == "NOT_FITTED"


def test_iea_foh_annex_present_and_steel_table_verified():
    """The downloaded IEA Future of Hydrogen Assumptions Annex must exist and
    its Steel table must contain the exact H2-DRI-EAF CAPEX line (945/855/755)
    and the 'include the electrolyser costs' note (Phase 25E page-verification)."""
    assert os.path.exists(IEA_FOH_PDF), "IEA FOH annex PDF not downloaded"
    assert os.path.exists(IEA_FOH_TXT), "IEA FOH annex extract missing"
    with open(IEA_FOH_TXT, encoding="utf-8", errors="replace") as f:
        text = f.read()
    assert "Hydrogen-based DRI-EAF" in text
    assert "945" in text and "855" in text and "755" in text
    assert "include the electrolyser costs" in text
    assert "47-68 kg/t of DRI" in text
    assert "95% charge of DRI" in text


def test_master_evidence_data_fully_provenanced():
    """FINAL_MASTER_EVIDENCE_DATA rows must carry source, unit, currency,
    base_year, boundary/scope, provenance and confidence (Gap 21)."""
    rows = _csv_rows(MASTER_EVIDENCE_CSV)
    assert len(rows) >= 14
    for r in rows:
        for field in ("value", "unit", "currency", "base_year", "year", "scope", "source", "source_org",
                      "page_table", "provenance", "confidence", "status"):
            assert r.get(field), f"row {r.get('parameter','?')}: missing {field}"
        if r["currency"] not in ("N/A", ""):
            assert r.get("base_year"), f"priced row {r.get('parameter')}: missing base_year"


def test_master_evidence_no_electrolyser_double_count():
    """No H2-DRI-EAF CAPEX evidence row may instruct adding electrolyser on top
    of a CAPEX that already includes it (IEA-FOH 945/855/755 includes electrolyser;
    Nature 716 EUR/tCS includes electrolyser)."""
    rows = _csv_rows(MASTER_EVIDENCE_CSV)
    for r in rows:
        if "H2-DRI-EAF CAPEX" in r.get("parameter", "") and "IEA-FOH" in r.get("source", ""):
            assert "INCLUDES electrolyser" in r.get("scope", "").upper() or "includes electrolyser" in r.get("scope", "").lower()


def test_scrap_availability_series_integrity():
    """SCRAP_AVAILABILITY_SERIES must contain the official FY series (25.58 ->
    33.36 Mt consumption), the policy 2030 scenario, and the derived physical
    ceiling; every row must carry source + status."""
    rows = _csv_rows(SCRAP_AVAIL_CSV)
    assert len(rows) >= 5
    years = {r["year"] for r in rows}
    assert "FY2018-19" in years and "FY2023-24" in years
    by_year = {r["year"]: r for r in rows}
    assert "25.58" in str(by_year["FY2018-19"]["scrap_consumption_mt"])
    assert "33.36" in str(by_year["FY2023-24"]["scrap_consumption_mt"])
    policy = [r for r in rows if r["status"].startswith("SCENARIO_ALTERNATIVE")]
    assert policy, "policy 2030 row must be marked SCENARIO_ALTERNATIVE, never FROZEN"
    for r in rows:
        assert r.get("source") and r.get("status")


def test_new_evidence_sources_registered_in_manifest():
    """The two Phase 25E source additions must be present in the manifest."""
    with open(os.path.join(PROJECT_ROOT, "data", "external", "source_manifest.yaml"), encoding="utf-8") as f:
        manifest = yaml.safe_load(f)
    ids = {s["source_id"] for s in manifest["sources"]}
    assert "IEA-FOH-2019" in ids
    assert "MOC-IMPORTS-FY2024" in ids
    assert "MOS-H2-PILOTS-2024" in ids
    assert "MNRE-NGHM-SIGHT" in ids


# ---------------------------------------------------------------------------
# Phase 25F — H2 status + route economic completeness guardrails
# ---------------------------------------------------------------------------
COMPLETENESS_CSV = os.path.join(PROJECT_ROOT, "FINAL_ROUTE_ECONOMIC_COMPLETENESS.csv")
MASTER_EVIDENCE_YAML = os.path.join(PROJECT_ROOT, "FINAL_MASTER_EVIDENCE_DATA.yaml")


def test_h2_steel_status_is_emerging_pilot_not_commercial():
    """MoS/MNRE evidence: H2 green steel is EMERGING/PILOT/NOT_YET_COMMERCIAL in
    India (7 pilots, Rs 455 crore till FY2029-30). The evidence ledger and master
    evidence data must record this status and must NOT claim commercial status."""
    ledger = _csv_rows(os.path.join(PROJECT_ROOT, "FINAL_EVIDENCE_LEDGER.csv"))
    row = next(r for r in ledger if r["parameter_id"] == "H2_INDIA_PILOT_STATUS_2024")
    assert "NOT_YET_COMMERCIAL" in row["notes"].upper()
    assert "PILOT" in row["notes"].upper()
    assert row["status"] == "CONTEXT_ONLY"
    master = _csv_rows(MASTER_EVIDENCE_CSV)
    mrow = next(r for r in master if r["parameter"] == "India H2 steelmaking status")
    assert "NOT_YET_COMMERCIAL" in mrow["value"].upper()
    # MNRE supply-side context row exists
    srow = next(r for r in master if r["parameter"].startswith("MNRE awarded"))
    assert "412,000" in srow["value"]


def test_h2_pilot_capacity_not_in_existing_fleet():
    """Pilot capacity (7 pilots) must never be registered as existing fleet
    capacity. The fleet register aggregates stay at JPC national values."""
    fleet_csv = os.path.join(PROJECT_ROOT, "data", "external", "assets", "india_steel_fleet_register.csv")
    if not os.path.exists(fleet_csv):
        return  # register regenerated elsewhere; JPC aggregates asserted in data-closure tests
    rows = _csv_rows(fleet_csv)
    for r in rows:
        assert "pilot" not in r.get("technology", "").lower()
        assert "hydrogen" not in r.get("technology", "").lower()


def test_route_economic_completeness_matrix_present_and_honest():
    """FINAL_ROUTE_ECONOMIC_COMPLETENESS.csv: 6 routes; no route may be marked
    economically complete (solver running does not imply completeness); every
    row must carry missing_components."""
    rows = _csv_rows(COMPLETENESS_CSV)
    assert len(rows) == 6
    routes = {r["route"] for r in rows}
    assert routes == {"BF-BOF", "NG-DRI-EAF", "Scrap-EAF", "Coal-DRI-EAF", "Coal-DRI-IF", "H2-DRI-EAF"}
    for r in rows:
        assert r["economically_complete"] == "FALSE", (
            f"route {r['route']} must not be marked complete (documented pending costs)"
        )
        assert r["missing_components"], f"route {r['route']}: missing_components required"


# ---------------------------------------------------------------------------
# Phase 25G — final one-shot evidence guardrails
# ---------------------------------------------------------------------------
def test_ceew_conversion_factors_are_methodology_anchor_not_frozen():
    """CEEW 2023 crude-steel conversion factors (1.25/1.10/1.10/1.10) are
    DERIVED_METHODOLOGY_ANCHOR only — never FROZEN, never a direct observed
    plant intensity. The 1.10 t scrap/t anchor may only be CANDIDATE_DERIVED
    for the Scrap-EAF model slot."""
    ledger = _csv_rows(os.path.join(PROJECT_ROOT, "FINAL_EVIDENCE_LEDGER.csv"))
    row = next(r for r in ledger if r["parameter_id"] == "CEEW_2023_CONVERSION_FACTORS")
    assert row["status"] == "DERIVED_METHODOLOGY_ANCHOR"
    assert "NOT a direct observed" in row["scope"] or "NOT direct observed" in row["scope"]
    scrap = _csv_rows(os.path.join(PROJECT_ROOT, "SCRAP_EAF_EVIDENCE.csv"))
    srow = next(r for r in scrap if r["evidence_id"] == "SCRAP_INT_CEEW_2023_METHOD")
    assert srow["value"] == "1.10"
    assert "CANDIDATE_DERIVED" in srow["notes"]
    assert "NOT a frozen observed Indian fact" in srow["notes"]


def test_gensol_h2_pilot_classified_project_specific():
    """The Gensol/Matrix 50 TPD H2-DRI pilot (Rs 321 crore) must be
    PROJECT_SPECIFIC_EXTERNAL / INDIA_H2_PILOT_CAPEX — never generalised to a
    commercial 1 Mt/yr plant, never added to the existing fleet."""
    ledger = _csv_rows(os.path.join(PROJECT_ROOT, "FINAL_EVIDENCE_LEDGER.csv"))
    row = next(r for r in ledger if r["parameter_id"] == "GENSOL_MATRIX_H2_PILOT_2024")
    assert row["status"] == "CANDIDATE_EXTERNAL"
    assert "50 TPD" in row["value"]
    assert "Do NOT extrapolate" in row["notes"]


def test_gsi_eaf_and_eif_sec_ranges_recorded():
    """GSI 2025 SEC ranges: EAF 420-775 (avg ~480) and EIF 580-800 (avg ~680)
    kWh/t liquid steel must be recorded as observed ranges with FROZEN_EXTERNAL
    provenance and must NOT be mislabelled as t/t intensities."""
    scrap = _csv_rows(os.path.join(PROJECT_ROOT, "SCRAP_EAF_EVIDENCE.csv"))
    eaf = next(r for r in scrap if r["evidence_id"] == "SCRAP_INDIA_EAF_SEC")
    assert "420-775" in eaf["value"] and "480" in eaf["value"]
    assert eaf["provenance"] == "FROZEN_EXTERNAL"
    eif = next(r for r in scrap if r["evidence_id"] == "SCRAP_INDIA_EIF_SEC")
    assert "580-800" in eif["value"] and "680" in eif["value"]
    # EAF charge share stays a charge-share range, never t/t
    share = next(r for r in scrap if r["evidence_id"] == "SCRAP_INDIA_EAF_CHARGE_SHARE")
    assert "40-80" in share["value"]
    assert "CHARGE SHARE" in share["scope"].upper()


def test_scrap_availability_series_has_110_derived_ceilings():
    """SCRAP_AVAILABILITY_SERIES must include the 1.10 t/t-derived physical
    Scrap-EAF ceilings (22.73 / 27.27 / 30.33 Mt steel-equivalent) as
    CANDIDATE_DERIVED bounds — never as official baseline constraints."""
    rows = _csv_rows(SCRAP_AVAIL_CSV)
    derived = [r for r in rows if r["status"] == "CANDIDATE_DERIVED (bound)"]
    assert len(derived) >= 3
    vals = " ".join(r["scrap_consumption_mt"] for r in derived)
    assert "22.73" in vals and "27.27" in vals and "30.33" in vals

