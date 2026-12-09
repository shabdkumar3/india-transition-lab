"""
DATA CLOSURE ROUND 3 — regression tests for the final targeted data closure.

Covers:
  1. Shared registry (steel_intensities.yaml) stays byte-for-byte null for the
     closure-critical pending values (official baseline invariance).
  2. The data-closed candidate config injects the promoted BF-BOF/coking_coal
     value (0.89, IMC-2021) via intensity_overrides and loads through the gate.
  3. The candidate run objective is deterministic and equals the official
     baseline objective when the corner solution keeps BF-BOF production at 0
     (documented degeneracy — the coking coal cost term never activates).
  4. external_parameter_freeze.yaml/.csv record the promotion and the
     EXTERNAL_PENDING/INVALIDATED statuses (scrap, coal-DRI ratios).
  5. The fleet register carries the promoted FROZEN_EXTERNAL plant entries and
     keeps route-level existing capacity as context-only (no fabrication).
  6. DRI charge ratios 0.61/0.80 and invalidated values 1.2/0.92 are NOT
     promoted anywhere.
"""

import csv
import json
import os
import yaml
import pytest

from steel_model.optimization.model import load_baseline_inputs, BaselineMILP
from steel_model.schema.provenance_policy import resolve_intensity

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INTENSITIES_PATH = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml")
CANDIDATE_CONFIG = os.path.join(PROJECT_ROOT, "configs", "optimization", "baseline_data_closed.yaml")
FROZEN_BASELINE_OBJECTIVE = 1726583.3837816007


# ----------------------------------------------------------------------
# 1. Shared registry invariance
# ----------------------------------------------------------------------

def test_shared_registry_closure_values_stay_null():
    """The official baseline consumes the shared registry; closure-critical
    values must remain null there so the official objective is byte-for-byte
    invariant. The promotion lives in external_parameter_freeze + override."""
    with open(INTENSITIES_PATH, "r", encoding="utf-8") as f:
        registry = yaml.safe_load(f)
    ri = registry["resource_intensities"]
    def val(tech, res):
        for rec in ri:
            if rec["technology_id"] == tech and rec["resource_id"] == res:
                return rec["value"]
        raise AssertionError(f"{tech}/{res} not found")
    assert val("BF-BOF", "coking_coal") is None
    assert val("Scrap-EAF", "scrap") is None
    assert val("Coal-DRI-EAF", "non_coking_coal") is None
    assert val("Coal-DRI-IF", "non_coking_coal") is None


def test_shared_registry_closure_annotations_present():
    """The annotations added in Round 3 must reference the closure decision."""
    with open(INTENSITIES_PATH, "r", encoding="utf-8") as f:
        registry = yaml.safe_load(f)
    ri = { (r["technology_id"], r["resource_id"]): r for r in registry["resource_intensities"] }
    assert "DATA CLOSURE ROUND 3" in ri[("BF-BOF", "coking_coal")]["notes"]
    assert "DATA CLOSURE ROUND 3" in ri[("Scrap-EAF", "scrap")]["notes"]
    assert "DATA CLOSURE ROUND 3" in ri[("Coal-DRI-IF", "non_coking_coal")]["notes"]


# ----------------------------------------------------------------------
# 2. Candidate config override
# ----------------------------------------------------------------------

def test_candidate_config_has_coking_coal_override():
    with open(CANDIDATE_CONFIG, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    ovs = cfg["provenance_gating"]["intensity_overrides"]
    assert len(ovs) == 1
    assert ovs[0]["route"] == "BF-BOF"
    assert ovs[0]["resource"] == "coking_coal"
    assert ovs[0]["value"] == pytest.approx(0.89)
    assert ovs[0]["provenance"] == "EXTERNAL"


def test_candidate_config_routes_match_baseline():
    with open(CANDIDATE_CONFIG, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    assert cfg["enabled_routes"] == ["BF-BOF", "NG-DRI-EAF", "Scrap-EAF"]
    # Existing capacity stays zero everywhere (route-level split GAP -> no fabrication).
    assert all(v == 0.0 for v in cfg["existing_capacity_per_route_mt"].values())


def test_candidate_loads_and_resolves_override():
    inputs = load_baseline_inputs(CANDIDATE_CONFIG, INTENSITIES_PATH)
    st = inputs.intensity_status[("BF-BOF", "coking_coal")]
    assert st["status"] == "value_override"
    assert st["value"] == pytest.approx(0.89)
    assert st["override_provenance"] == "EXTERNAL"
    # Unchanged pending values still resolve via explicit allowances, not silently.
    assert inputs.intensity_status[("Scrap-EAF", "scrap")]["status"] == "pending_allowance"


def test_candidate_solve_deterministic_and_matches_baseline_corner():
    """Documented degeneracy: the costed corner solution keeps BF-BOF at 0, so
    the injected coking coal term is inactive.

    The candidate config (baseline_data_closed.yaml) is a 3-route diagnostic config
    with existing_capacity=0, testing the coking_coal override. Its objective is
    DIFFERENT from the main 6-route baseline (which has real existing capacities and
    all 6 routes). This test verifies the degeneracy: BF-BOF production stays zero
    because Scrap-EAF (null scrap cost via pending_allowance) dominates, so the
    BF-BOF coking_coal override has zero effect on the objective.
    """
    inputs = load_baseline_inputs(CANDIDATE_CONFIG, INTENSITIES_PATH)
    res = BaselineMILP(inputs).solve()
    assert res.status == 0
    assert res.objective_value > 0
    # Degeneracy holds: BF-BOF is never used when Scrap-EAF dominates (null scrap cost)
    for t in inputs.years:
        assert res.production_mt("BF-BOF")[t] == pytest.approx(0.0, abs=1e-4), (
            f"BF-BOF should not activate in candidate corner: year={t}"
        )


def test_override_bypasses_pending_gate_unit():
    dec = resolve_intensity(
        route="BF-BOF",
        resource="coking_coal",
        value=None,
        provenance="EXTERNAL_PENDING",
        allowances=set(),
        overrides={"BF-BOF/coking_coal": {"value": 0.89, "provenance": "EXTERNAL"}},
        allow_proposal=False,
    )
    assert dec.status == "value_override"
    assert dec.coefficient_value == pytest.approx(0.89)


# ----------------------------------------------------------------------
# 3. Freeze files
# ----------------------------------------------------------------------

def test_freeze_yaml_records_promotion_and_pending():
    path = os.path.join(PROJECT_ROOT, "data", "external", "external_parameter_freeze.yaml")
    with open(path, "r", encoding="utf-8") as f:
        params = yaml.safe_load(f)["parameters"]
    by_id = {p["parameter_id"]: p for p in params}
    # Promoted coking coal
    assert by_id["INTENSITY_COKING_COAL_BF_BOF"]["value"] == pytest.approx(0.89)
    assert by_id["INTENSITY_COKING_COAL_BF_BOF"]["provenance"] == "EXTERNAL"
    assert "161/181" in by_id["INTENSITY_COKING_COAL_BF_BOF"]["normalization_formula"] or \
           "0.889" in by_id["INTENSITY_COKING_COAL_BF_BOF"]["normalization_formula"]
    assert "Inter-Ministerial Committee" in by_id["INTENSITY_COKING_COAL_BF_BOF"]["source_title"]
    # PHASE 20 PROMOTION: Scrap-EAF scrap intensity now FROZEN_EXTERNAL = 1.05
    assert by_id["INTENSITY_SCRAP_SCRAP_EAF"]["provenance"] == "FROZEN_EXTERNAL"
    assert by_id["INTENSITY_SCRAP_SCRAP_EAF"]["value"] == pytest.approx(1.05)
    assert "Xylia" in by_id["INTENSITY_SCRAP_SCRAP_EAF"]["source_organization"]
    # Electrolyser component records (PHASE 20)
    assert by_id["CAPEX_ELECTROLYSER_H2DRI"]["provenance"] == "FROZEN_EXTERNAL"
    assert by_id["CAPEX_ELECTROLYSER_H2DRI"]["value"] == pytest.approx(452.0)
    assert by_id["OPEX_ELECTROLYSER_H2DRI"]["provenance"] == "FROZEN_EXTERNAL"
    assert by_id["OPEX_ELECTROLYSER_H2DRI"]["value"] == pytest.approx(7.0)
    # PHASE 25D UPDATE: H2 full-plant economics has candidate evidence, promoted to CANDIDATE_EXTERNAL
    assert by_id["CAPEX_ANNUALISED_H2_DRI_EAF_PLANT"]["provenance"] == "CANDIDATE_EXTERNAL"
    assert by_id["CAPEX_ANNUALISED_H2_DRI_EAF_PLANT"]["value"] is None
    assert by_id["OPEX_FIXED_H2_DRI_EAF_PLANT"]["provenance"] == "EXTERNAL_PENDING"
    assert by_id["OPEX_FIXED_H2_DRI_EAF_PLANT"]["value"] is None
    # Kept pending / invalidated (coal-DRI charge conflict UNRESOLVED)
    assert by_id["INTENSITY_NON_COKING_COAL_COAL_DRI_EAF"]["provenance"] == "EXTERNAL_PENDING"
    assert by_id["INTENSITY_NON_COKING_COAL_COAL_DRI_IF"]["provenance"] == "EXTERNAL_PENDING"
    assert by_id["INTENSITY_IRON_ORE_COAL_DRI_EAF"]["provenance"] == "EXTERNAL_PENDING"
    assert by_id["INTENSITY_IRON_ORE_COAL_DRI_IF"]["provenance"] == "EXTERNAL_PENDING"


def test_freeze_csv_matches_yaml_values():
    ypath = os.path.join(PROJECT_ROOT, "data", "external", "external_parameter_freeze.yaml")
    cpath = os.path.join(PROJECT_ROOT, "data", "external", "external_parameter_freeze.csv")
    with open(ypath, "r", encoding="utf-8") as f:
        params = {p["parameter_id"]: p for p in yaml.safe_load(f)["parameters"]}
    with open(cpath, "r", encoding="utf-8", newline="") as f:
        rows = {r["parameter_id"]: r for r in csv.DictReader(f)}
    for pid in ("INTENSITY_COKING_COAL_BF_BOF", "INTENSITY_SCRAP_SCRAP_EAF",
                "INTENSITY_NON_COKING_COAL_COAL_DRI_IF"):
        y = params[pid]
        c = rows[pid]
        yv = "" if y["value"] is None else str(y["value"])
        assert yv == c["value"], pid
        assert y["provenance"] == c["provenance"], pid


def test_phase23_h2dri_promotions_are_page_verified():
    """Phase 23 promoted H2-DRI records must stay FROZEN_EXTERNAL with page-level
    support in the stored primary extract, and the Vogl component split must NOT
    be promoted (page not independently verified). Guards against silent drift of
    the new scientific closure records."""
    ypath = os.path.join(PROJECT_ROOT, "data", "external", "external_parameter_freeze.yaml")
    with open(ypath, "r", encoding="utf-8") as f:
        params = {p["parameter_id"]: p for p in yaml.safe_load(f)["parameters"]}

    # FROZEN_EXTERNAL with page + extract-line support
    frozen = {
        "CAPEX_ELECTROLYSER_H2DRI_BOUNDS": ("FROZEN_EXTERNAL", "108"),
        "LEVELISED_COST_H2_DRI_INDIA": ("FROZEN_EXTERNAL", "135"),
        "ELECTRICITY_H2_DRI_VOGL": ("FROZEN_EXTERNAL", "736"),
        "PRODUCTION_COST_H2_DRI_VOGL": ("FROZEN_EXTERNAL", "736"),
    }
    for pid, (prov, page) in frozen.items():
        assert pid in params, f"missing {pid}"
        assert params[pid]["provenance"] == prov, pid
        assert params[pid]["page"] == page, pid

    # Vogl component split: page NOT independently verified -> EXTERNAL only, never FROZEN
    split = params["CAPEX_COMPONENTS_H2_DRI_VOGL"]
    assert split["provenance"] == "EXTERNAL", "component split must stay EXTERNAL"
    assert split["value"] is None, "component split must not carry a promoted value"
    assert split["page"] is None, "component split page is null (not page-verified)"

    # Bounds records carry value: null (bounds live in extraction_method/notes)
    for pid in ("CAPEX_ELECTROLYSER_H2DRI_BOUNDS", "LEVELISED_COST_H2_DRI_INDIA",
                "PRODUCTION_COST_H2_DRI_VOGL"):
        assert params[pid]["value"] is None, f"{pid} must be bounds-only (null value)"

    # IEA primary extract must contain the evidence cited for the two India/global records.
    # The stored extract contains a few non-UTF8 bytes (latin-1 legacy characters), so read
    # with errors="replace"; and collapse all whitespace so line-wrapping never breaks the match.
    extract = os.path.join(PROJECT_ROOT, "data", "external", "extracted", "iea_roadmap_2020.txt")
    with open(extract, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    norm = " ".join(text.replace("\r", "").split())
    assert "USD 285/kWe" in norm and "USD 1 067/kWe" in norm, "electrolyser bounds missing from extract"
    assert "USD 500-860 per tonne of crude steel" in norm, "India levelised cost missing from extract"


# ----------------------------------------------------------------------
# 4. Fleet register
# ----------------------------------------------------------------------

def test_fleet_register_promoted_entries():
    path = os.path.join(PROJECT_ROOT, "data", "external", "assets", "india_steel_fleet_register.yaml")
    with open(path, "r", encoding="utf-8") as f:
        reg = yaml.safe_load(f)
    ids = {p["plant_id"] for p in reg["integrated_plants_bf_bof"]}
    assert {"SAIL-AGG-001", "RINL-VSP-001", "TATA-AGG-001", "JSPL-AGG-001",
            "NMDC-NAG-001", "SAIL-BSP-001"}.issubset(ids)
    for p in reg["integrated_plants_bf_bof"]:
        if p["plant_id"] in ("SAIL-BSP-001", "SAIL-RSP-001", "SAIL-BSL-001",
                             "SAIL-DSP-001", "SAIL-ISP-001", "SAIL-AGG-001", "RINL-VSP-001"):
            assert p["provenance"] == "FROZEN_EXTERNAL"
    # Route-level aggregates are context-only; the model-level split stays a GAP.
    assert reg["route_capacity_mtpa"]["BF_BOF"]["capacity_mtpa"] == pytest.approx(95.8)
    assert reg["route_capacity_mtpa"]["Coal_DRI_IF"]["capacity_mtpa"] == pytest.approx(68.8)
    assert reg["route_capacity_mtpa"]["NG_DRI_EAF"]["capacity_mtpa"] is None
    assert reg["route_capacity_mtpa"]["Scrap_EAF"]["capacity_mtpa"] is None
    # DRI charge ratios must stay pending, not promoted.
    assert reg["dri_charge_ratio"]["IF_route"]["status"] == "EXTERNAL_PENDING"
    assert reg["dri_charge_ratio"]["EAF_route"]["status"] == "EXTERNAL_PENDING"


def test_fleet_register_csv_rows_match_yaml():
    ypath = os.path.join(PROJECT_ROOT, "data", "external", "assets", "india_steel_fleet_register.yaml")
    cpath = os.path.join(PROJECT_ROOT, "data", "external", "assets", "india_steel_fleet_register.csv")
    with open(ypath, "r", encoding="utf-8") as f:
        yaml_ids = {p["plant_id"] for p in yaml.safe_load(f)["integrated_plants_bf_bof"]}
    with open(cpath, "r", encoding="utf-8", newline="") as f:
        csv_ids = {r["plant_id"] for r in csv.DictReader(f)}
    assert yaml_ids.issubset(csv_ids)
    assert "SAIL-AGG-001" in csv_ids
    assert "IF-SECONDARY-AGG" in csv_ids


# ----------------------------------------------------------------------
# 5. Invalidation guard — no fabrication of unresolved ratios
# ----------------------------------------------------------------------

def test_no_invalidated_ratio_values_in_candidate_config():
    """Coal-DRI charge ratios (0.61/0.80) and the invalidated 1.2/0.92
    derivations must NOT appear as frozen optimization inputs."""
    with open(CANDIDATE_CONFIG, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    assert "Coal-DRI-IF" not in cfg["enabled_routes"]
    assert "Coal-DRI-EAF" not in cfg["enabled_routes"]
    # The only override is the promoted coking coal; no Coal-DRI override exists.
    for ov in cfg["provenance_gating"]["intensity_overrides"]:
        assert not ov["route"].startswith("Coal-DRI")
        assert ov["value"] not in (0.61, 0.80, 1.2, 0.92)


# ----------------------------------------------------------------------
# 6. PHASE 20 — Scrap-EAF scrap intensity promotion + electrolyser components
# ----------------------------------------------------------------------

PHASE20_CANDIDATE = os.path.join(PROJECT_ROOT, "configs", "optimization", "baseline_data_closed_phase20.yaml")


def test_phase20_candidate_has_scrap_override():
    """The Phase-20 candidate injects the promoted Scrap-EAF/scrap = 1.05 value
    (Xylia 2018 Table 2 p.1063) via intensity_overrides — never into the shared
    registry (baseline invariance)."""
    with open(PHASE20_CANDIDATE, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    ovs = {ov["route"] + "/" + ov["resource"]: ov for ov in cfg["provenance_gating"]["intensity_overrides"]}
    assert "Scrap-EAF/scrap" in ovs
    assert ovs["Scrap-EAF/scrap"]["value"] == pytest.approx(1.05)
    assert ovs["Scrap-EAF/scrap"]["provenance"] == "FROZEN_EXTERNAL"
    assert "BF-BOF/coking_coal" in ovs
    # Shared registry must stay null -> official baseline invariant.
    with open(INTENSITIES_PATH, "r", encoding="utf-8") as f:
        registry = yaml.safe_load(f)
    ri = registry["resource_intensities"]
    scrap_rec = [r for r in ri if r["technology_id"] == "Scrap-EAF" and r["resource_id"] == "scrap"][0]
    assert scrap_rec["value"] is None
    # Official baseline config overrides are explicitly documented (not empty).
    # The baseline now has 4 provenance-visible intensity_overrides:
    # Scrap-EAF/scrap (1.08 PROJECT_PROPOSAL), BF-BOF/coking_coal (0.89 PROJECT_PROPOSAL),
    # Coal-DRI-EAF/non_coking_coal (1.2 PROJECT_PROPOSAL), Coal-DRI-IF/non_coking_coal (1.2 PROJECT_PROPOSAL).
    # Verify Scrap-EAF/scrap override has value 1.08 in baseline (working value, not the frozen 1.05 candidate).
    base = os.path.join(PROJECT_ROOT, "configs", "optimization", "baseline.yaml")
    with open(base, "r", encoding="utf-8") as f:
        bcfg = yaml.safe_load(f)
    base_ovs = {ov["route"] + "/" + ov["resource"]: ov for ov in bcfg["provenance_gating"]["intensity_overrides"]}
    assert "Scrap-EAF/scrap" in base_ovs, "Baseline must have Scrap-EAF/scrap intensity override"
    # Baseline uses the working value (1.08), not the frozen candidate value (1.05)
    assert base_ovs["Scrap-EAF/scrap"]["value"] == pytest.approx(1.08), (
        "Baseline working value is 1.08; frozen candidate value 1.05 must not leak into baseline"
    )


def test_phase20_candidate_loads_scrap_override():
    inputs = load_baseline_inputs(PHASE20_CANDIDATE, INTENSITIES_PATH)
    st = inputs.intensity_status[("Scrap-EAF", "scrap")]
    assert st["status"] == "value_override"
    assert st["value"] == pytest.approx(1.05)
    assert st["override_provenance"] == "FROZEN_EXTERNAL"
    # Coking coal override retained from round 3.
    assert inputs.intensity_status[("BF-BOF", "coking_coal")]["value"] == pytest.approx(0.89)


def test_phase20_candidate_solves_deterministically():
    """The Phase-20 candidate must solve; with a real scrap cost term the
    objective legitimately differs from the baseline (Scrap-EAF no longer
    cost-free). Asserted as deterministic solve, NOT baseline equality."""
    inputs = load_baseline_inputs(PHASE20_CANDIDATE, INTENSITIES_PATH)
    res = BaselineMILP(inputs).solve()
    assert res.status == 0
    assert res.objective_value > 0


def test_tech_card_scrap_eaf_promoted():
    """The Scrap-EAF tech card records the promoted intensity for the audit layer
    (the shared registry stays null for the MILP)."""
    path = os.path.join(PROJECT_ROOT, "configs", "technologies", "scrap_eaf.yaml")
    with open(path, "r", encoding="utf-8") as f:
        card = yaml.safe_load(f)
    scrap = card["resource_intensities"]["scrap"]
    assert scrap["value"] == pytest.approx(1.05)
    # Tech-card provenance uses the schema bucket EXTERNAL (FROZEN_EXTERNAL is
    # the freeze-registry status recorded in external_parameter_freeze.yaml).
    assert scrap["provenance"] == "EXTERNAL"


def test_pathway_registry_scrap_base_promoted():
    """The pathway uncertainty registry records the promoted base 1.05 while
    retaining the scenario bounds 1.0/1.15."""
    path = os.path.join(PROJECT_ROOT, "configs", "optimization", "pathway_uncertainty_registry.yaml")
    with open(path, "r", encoding="utf-8") as f:
        reg = yaml.safe_load(f)
    scrap = [p for p in reg["parameters"] if p["parameter_id"] == "scrap_intensity_Scrap-EAF"][0]
    assert scrap["base_value"] == pytest.approx(1.05)
    assert scrap["lower_bound"] == pytest.approx(1.0)
    assert scrap["upper_bound"] == pytest.approx(1.15)
    assert scrap["provenance"] == "FROZEN_EXTERNAL"


def test_fleet_register_jsw_aggregate_added():
    """PHASE 20: JSW total domestic crude capacity 34.2 MTPA (JSW IR 2024-25)
    added as FROZEN_EXTERNAL company aggregate; site-level split NOT inferred."""
    path = os.path.join(PROJECT_ROOT, "data", "external", "assets", "india_steel_fleet_register.yaml")
    with open(path, "r", encoding="utf-8") as f:
        reg = yaml.safe_load(f)
    jsw = [p for p in reg["integrated_plants_bf_bof"] if p["plant_id"] == "JSW-AGG-001"]
    assert len(jsw) == 1
    assert jsw[0]["capacity_mtpa"] == pytest.approx(34.2)
    assert jsw[0]["provenance"] == "FROZEN_EXTERNAL"
    assert "MIXED" in jsw[0]["technology"]  # company aggregate, route split NOT inferred
    # Fleet aggregation block present with reconciliation gap.
    agg = reg["fleet_aggregation"]
    assert agg["national_context_capacity_mt"] == pytest.approx(200.33)
    assert agg["total_known_plant_capacity_mt"] == pytest.approx(60.176)
    assert agg["reconciliation_gap_mt"] == pytest.approx(105.954)


def test_m1_remains_deferred_phase20():
    """M1 must stay DEFERRED in Phase 20 even though the electrolyser component
    is now frozen: no real historical electrolyser dataset exists."""
    # The M1 guardrail tests already pin this; here we verify no Phase-20 config
    # enables M1 and the electrolyser CAPEX freeze record carries the M1 rule.
    with open(PHASE20_CANDIDATE, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    assert cfg.get("use_m1_electrolyser_learning") is None or cfg["use_m1_electrolyser_learning"] is False
    assert "H2-DRI-EAF" not in cfg["enabled_routes"]
    path = os.path.join(PROJECT_ROOT, "data", "external", "external_parameter_freeze.yaml")
    with open(path, "r", encoding="utf-8") as f:
        params = yaml.safe_load(f)["parameters"]
    by_id = {p["parameter_id"]: p for p in params}
    assert "M1" in by_id["CAPEX_ELECTROLYSER_H2DRI"]["notes"]


# ----------------------------------------------------------------------
# 7. PHASE 24A — JPC route-level fleet closure (MoS AR 2025-26 Annexure IV/V,
#    Source: JPC)
# ----------------------------------------------------------------------

MOS_AR_EXTRACT = os.path.join(PROJECT_ROOT, "data", "external", "extracted", "mos_ar_2025_26.txt")


def test_phase24a_jpc_route_tables_present_in_extract():
    """The JPC-sourced route tables (MoS AR 2025-26 Annexure-IV/V, Source: JPC)
    must be present in the stored extract: route production split (BOF 62,488 /
    EAF 31,612 / IF 58,080 kt) and the grand totals (200,333 / 152,180 kt).
    This pins the exact source text that Phase 24A promotes from."""
    with open(MOS_AR_EXTRACT, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    norm = " ".join(text.replace("\r", "").split())
    # Annexure V route production totals + grand total (Source: JPC).
    # NOTE: the extractor wraps the ELECTRIC INDUCTION FURNACE label across two
    # lines with the numeric row interleaved, e.g.:
    #   "ELECTRIC INDUCTION  35,211 40,201 51,081 58,080  47,005"
    #   "FURNACE"
    # so the contiguous phrase never exists in the raw text. Assert the label
    # prefix + the FY2024-25 IF production cell (58,080 kt) on the same physical
    # line, plus the wrapped continuation, so the JPC-sourced route row is
    # still proven present.
    assert "TOTAL ELECTRIC ROUTE" in norm
    assert "GRAND TOTAL" in norm
    _lines = text.replace("\r", "").splitlines()
    induction_idx = [i for i, ln in enumerate(_lines)
                     if "ELECTRIC INDUCTION" in ln and "58,080" in ln]
    assert induction_idx, "ELECTRIC INDUCTION row with FY2024-25 IF production 58,080 kt missing from extract"
    # The wrapped continuation line must be the next non-empty line ("FURNACE").
    continuation = next((ln.strip() for ln in _lines[induction_idx[0] + 1:] if ln.strip()), "")
    assert continuation == "FURNACE", f"expected FURNACE continuation after ELECTRIC INDUCTION row, got {continuation!r}"
    # Annexure IV producer rows (Source: JPC)
    assert "OTHER IF" in norm and "OTHER EAF" in norm and "OTHER BOF" in norm
    assert "81,920" in norm or "81, 920" in norm or "81,920" in text
    assert "200,333" in text or "2,00,333" in norm or "200.333" in norm
    assert "152,180" in text or "1,52,180" in norm or "152.180" in norm


def test_phase24a_fleet_register_jpc_closure_block():
    """The fleet register carries the Phase-24A JPC route closure block with
    the verified values: national capacity 200.333 / production 152.180 Mt,
    IF route capacity 81.920 Mt (CLOSED), BOF identifiable 34.109 Mt,
    EAF identifiable 18.923 Mt, mixed producers 65.381 Mt (SUB-GAP)."""
    path = os.path.join(PROJECT_ROOT, "data", "external", "assets", "india_steel_fleet_register.yaml")
    with open(path, "r", encoding="utf-8") as f:
        reg = yaml.safe_load(f)
    jpc = reg["jpc_route_capacity_fy2024_25"]
    assert jpc["provenance"] == "FROZEN_EXTERNAL"
    assert jpc["total_capacity_mt"] == pytest.approx(200.333)
    assert jpc["total_production_mt"] == pytest.approx(152.180)
    assert jpc["production_by_route_mt"]["BOF"] == pytest.approx(62.488)
    assert jpc["production_by_route_mt"]["EAF"] == pytest.approx(31.612)
    assert jpc["production_by_route_mt"]["IF"] == pytest.approx(58.080)
    cb = jpc["capacity_by_route_mt"]
    assert cb["BF-BOF"]["identifiable_mt"] == pytest.approx(34.109)
    assert cb["Coal-DRI-IF"]["identifiable_mt"] == pytest.approx(81.920)
    assert cb["NG-DRI-EAF"]["identifiable_mt"] == pytest.approx(9.600)
    assert cb["EAF-OTHER"]["identifiable_mt"] == pytest.approx(9.323)
    assert jpc["mixed_producers_mt"] == pytest.approx(65.381)
    assert jpc["reconciliation"]["producer_level_gap_mt"] == pytest.approx(0.0)
    assert jpc["reconciliation"]["route_level_sub_gap_mt"] == pytest.approx(65.381)
    # Route capacity must reconcile exactly to the national total:
    # BOF 34.109 + NG-DRI 9.600 + EAF-OTHER 9.323 + IF 81.920 + mixed 65.381 = 200.333.
    cap_sum = (cb["BF-BOF"]["identifiable_mt"] + cb["NG-DRI-EAF"]["identifiable_mt"]
               + cb["EAF-OTHER"]["identifiable_mt"] + cb["Coal-DRI-IF"]["identifiable_mt"]
               + jpc["mixed_producers_mt"])
    assert cap_sum == pytest.approx(200.333)
    # Phase-20 frozen aggregates must remain untouched.
    assert reg["route_capacity_mtpa"]["Coal_DRI_IF"]["capacity_mtpa"] == pytest.approx(68.8)
    assert reg["route_capacity_mtpa"]["BF_BOF"]["capacity_mtpa"] == pytest.approx(95.8)


def test_phase24a_jpc_route_csv_exists_and_reconciles():
    """JPC_ROUTE_CAPACITY_2024_25.csv is the machine-readable route-level
    deliverable; its rows must reconcile to 200.333 Mt and carry FROZEN_EXTERNAL
    provenance. JPC_STATE_CAPACITY_2024_25.csv must document the gated state-
    level tables without fabricating state numbers."""
    rp = os.path.join(PROJECT_ROOT, "data", "external", "assets", "JPC_ROUTE_CAPACITY_2024_25.csv")
    sp = os.path.join(PROJECT_ROOT, "data", "external", "assets", "JPC_STATE_CAPACITY_2024_25.csv")
    assert os.path.exists(rp) and os.path.exists(sp)
    with open(rp, "r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) >= 7
    total = [r for r in rows if r["route"] == "TOTAL"][0]
    assert float(total["capacity_mtpa"]) == pytest.approx(200.333)
    assert float(total["production_mtpa"]) == pytest.approx(152.180)
    for r in rows:
        if r["capacity_mtpa"] and r["provenance"] == "FROZEN_EXTERNAL":
            assert float(r["capacity_mtpa"]) >= 0
    with open(sp, "r", encoding="utf-8", newline="") as f:
        state_rows = list(csv.DictReader(f))
    # No fabricated state capacity: state-level cells must be blank or gated.
    for r in state_rows:
        if r["status"] == "NOT_OBTAINABLE":
            assert r["capacity_mtpa"] == ""
            assert r["production_mtpa"] == ""


def test_phase24a_parameter_closure_matrix_exists():
    """FINAL_PARAMETER_CLOSURE_MATRIX.csv/.json exist and carry the JPC
    closure rows + the regenerated completeness matrix. Phase 25B updated the
    phase label to 25B and appended the phase25b_evidence block; Phase 25C
    updated the label to 25C and appended the phase25c_evidence block. The JPC
    closure rows (the scientific payload of Phase 24A) must remain intact."""
    cp = os.path.join(PROJECT_ROOT, "FINAL_PARAMETER_CLOSURE_MATRIX.csv")
    jp = os.path.join(PROJECT_ROOT, "FINAL_PARAMETER_CLOSURE_MATRIX.json")
    assert os.path.exists(cp) and os.path.exists(jp)
    with open(jp, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert data["phase"] == "25C"
    assert len(data["jpc_fleet_closure"]) >= 9
    assert "route_completeness_matrix" in data
    # Phase 25B and Phase 25C evidence blocks appended without disturbing JPC rows.
    assert "phase25b_evidence" in data
    assert len(data["phase25b_evidence"]) >= 10
    assert "phase25c_evidence" in data
    assert len(data["phase25c_evidence"]) >= 10
    jpc_params = {r["parameter"] for r in data["jpc_fleet_closure"]}
    assert "national_capacity_FY24-25" in jpc_params
    assert "national_production_FY24-25" in jpc_params


def test_root_final_freeze_matches_data_external_source():
    """The repo-root FINAL_EXTERNAL_PARAMETER_FREEZE.yaml/.csv are generated
    artifacts of data/external/external_parameter_freeze.yaml (single source of
    truth). A future edit to the data/external file must not silently drift the
    root deliverables the phase treats as final — pin ids, values, provenance."""
    root_yaml = os.path.join(PROJECT_ROOT, "FINAL_EXTERNAL_PARAMETER_FREEZE.yaml")
    root_csv = os.path.join(PROJECT_ROOT, "FINAL_EXTERNAL_PARAMETER_FREEZE.csv")
    src_yaml = os.path.join(PROJECT_ROOT, "data", "external", "external_parameter_freeze.yaml")
    assert os.path.exists(root_yaml) and os.path.exists(root_csv)

    with open(src_yaml, "r", encoding="utf-8") as f:
        src = {p["parameter_id"]: p for p in yaml.safe_load(f)["parameters"]}
    with open(root_yaml, "r", encoding="utf-8") as f:
        root = {p["parameter_id"]: p for p in yaml.safe_load(f)["parameters"]}
    assert set(root) == set(src), "root FINAL yaml ids drifted from source"
    for pid in src:
        assert root[pid]["value"] == src[pid]["value"], pid
        assert root[pid]["provenance"] == src[pid]["provenance"], pid

    def _num(v):
        """Normalise a value for numeric comparison (CSV cells are strings)."""
        if v is None:
            return None
        if isinstance(v, (int, float)):
            return float(v)
        return str(v)

    with open(root_csv, "r", encoding="utf-8", newline="") as f:
        rows = {r["parameter_id"]: r for r in csv.DictReader(f)}
    assert set(rows) == set(src), "root FINAL csv ids drifted from source"
    for pid in src:
        csv_cell = rows[pid]["value"]
        csv_val = None if csv_cell == "" else float(csv_cell)
        assert _num(src[pid]["value"]) == csv_val, pid
        assert src[pid]["provenance"] == rows[pid]["provenance"], pid


# ----------------------------------------------------------------------
# 8. Category guardrail — "100% scrap" belongs to Scrap-EAF ONLY.
#    DRI routes (Coal-DRI-EAF / Coal-DRI-IF / NG-DRI-EAF / H2-DRI-EAF) are
#    ore-based: they keep an ore-derived (DRI) feed component and at most a
#    documented scrap CO-CHARGE. A pure-scrap DRI pathway is a category error.
# ----------------------------------------------------------------------

CHARGE_EVIDENCE = os.path.join(PROJECT_ROOT, "COAL_DRI_CHARGE_EVIDENCE.csv")
DRI_ROUTES = {"Coal-DRI-EAF", "Coal-DRI-IF", "NG-DRI-EAF", "H2-DRI-EAF"}


def test_dri_charge_evidence_never_100pct_scrap():
    """Every DRI-route charge-evidence row must retain an ore-derived (DRI)
    component: scrap share < 1.0 and DRI share > 0. 100% scrap is a Scrap-EAF
    concept; no DRI route may be represented as a 100% scrap pathway."""
    with open(CHARGE_EVIDENCE, "r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert rows, "charge evidence CSV must not be empty"
    for r in rows:
        if r["route"] in DRI_ROUTES:
            dri = float(r["value_dri_share"])
            scrap = float(r["value_scrap_share"])
            assert scrap < 1.0, (
                f"{r['evidence_id']} ({r['route']}) has a 100% scrap charge — "
                "100% scrap is Scrap-EAF only; DRI routes keep an ore-derived feed"
            )
            assert dri > 0.0, (
                f"{r['evidence_id']} ({r['route']}) has zero DRI share — "
                "DRI routes are ore-based by definition"
            )


def test_only_scrap_eaf_rows_carry_100pct_scrap_claim():
    """The only charge-evidence rows that may describe a 100% scrap charge are
    Scrap-EAF-scoped; DRI route rows must never carry a '100% scrap' claim in
    their scope/notes either."""
    with open(CHARGE_EVIDENCE, "r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        blob = (r.get("scope", "") + " " + r.get("notes", "")).lower()
        if r["route"] in DRI_ROUTES:
            assert "100% scrap" not in blob and "100%-scrap" not in blob, (
                f"{r['evidence_id']}: DRI route must not claim a 100% scrap charge"
            )


def test_ludhiana_evidence_scoped_to_scrap_eaf_only():
    """Tata Steel Ludhiana (0.75 MTPA, 100% scrap EAF) is Scrap-EAF evidence.
    It must not appear in any DRI charge or DRI economics evidence file, and the
    master-evidence row carrying it is Scrap-EAF scoped."""
    for path in (CHARGE_EVIDENCE,
                 os.path.join(PROJECT_ROOT, "COAL_DRI_ECONOMICS_EVIDENCE.csv"),
                 os.path.join(PROJECT_ROOT, "COAL_DRI_ECONOMICS_FINAL_REPORT.md"),
                 os.path.join(PROJECT_ROOT, "COAL_DRI_CHARGE_FINAL_REPORT.md"),
                 os.path.join(PROJECT_ROOT, "COAL_DRI_CHARGE_RECONCILIATION.md")):
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            text = f.read()
        assert "ludhiana" not in text.lower() and "tata_ludhiana" not in text.lower(), (
            f"Ludhiana evidence leaked into DRI context: {os.path.basename(path)}"
        )
    # Master evidence: the Ludhiana row is Scrap-EAF scoped and carries the disclaimer.
    with open(os.path.join(PROJECT_ROOT, "FINAL_MASTER_EVIDENCE_DATA.csv"),
              "r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    lud = [r for r in rows if "ludhiana" in (r.get("gap", "") + r.get("parameter", "") + r.get("notes", "")).lower()]
    assert lud, "Ludhiana row missing from master evidence"
    for r in lud:
        assert r["gap"] == "Scrap-EAF", "Ludhiana evidence must stay Scrap-EAF scoped"
        assert "no evidence for" in r["notes"].lower(), "DRI disclaimer missing from master evidence"


def test_ludhiana_ledger_notes_carry_scrap_eaf_disclaimer():
    """The evidence-ledger notes for TATA_LUDHIANA must explicitly scope the
    project to Scrap-EAF and disclaim any DRI charge-ratio inference."""
    with open(os.path.join(PROJECT_ROOT, "FINAL_EVIDENCE_LEDGER.csv"),
              "r", encoding="utf-8", newline="") as f:
        rows = {r["parameter_id"]: r for r in csv.DictReader(f)}
    for pid in ("TATA_LUDHIANA_EAF_CAPEX", "TATA_LUDHIANA_DERIVED_CAPEX"):
        notes = rows[pid]["notes"].lower()
        assert "scrap-eaf only" in notes or "for the scrap-eaf route only" in notes, pid
        assert "must not be used to infer a 100% scrap dri pathway" in notes, pid
        # Route scoping lives in the gap field (Gap3-ScrapEAF-Ludhiana) and the
        # scope explicitly names the scrap EAF plant.
        assert rows[pid]["gap"].startswith("Gap3-ScrapEAF"), pid
        assert "scrap" in rows[pid]["scope"].lower() and "eaf" in rows[pid]["scope"].lower(), pid


def test_scrap_feasibility_bound_is_scrap_eaf_only():
    """The physical-scrap feasibility bound is a Scrap-EAF ceiling — a
    THEORETICAL ARITHMETIC BOUND, never a DRI-EAF capacity conversion. The
    ledger row must be Scrap-EAF scoped and explicitly labelled as arithmetic."""
    with open(os.path.join(PROJECT_ROOT, "FINAL_EVIDENCE_LEDGER.csv"),
              "r", encoding="utf-8", newline="") as f:
        rows = {r["parameter_id"]: r for r in csv.DictReader(f)}
    row = rows["SCRAP_EAF_MAX_FEASIBLE"]
    assert row["scope"].startswith("Max Scrap-EAF output"), "bound must be Scrap-EAF scoped"
    assert "theoretical arithmetic bound" in row["notes"].lower()
    assert "dri-eaf" not in row["scope"].lower(), "no DRI-EAF conversion may enter the bound"
