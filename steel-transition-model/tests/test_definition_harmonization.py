"""
Step 14 — Definition harmonization helpers and comparison classes.
"""

import pytest

from steel_model.benchmark.definitions import (
    CLOSE_TOLERANCE,
    MATCH_TOLERANCE,
    classify_difference,
    check_annualised_vs_overnight,
    check_ccs_representation,
    check_crude_vs_finished,
    check_production_vs_capacity,
    check_route_represented,
    check_scenario,
    mtoe_from_mwh,
    pj_from_gj_per_t,
    relative_difference,
)


# ---- steel measure / kind ----------------------------------------------

def test_crude_vs_finished_detected():
    ok, reason = check_crude_vs_finished("crude steel production", "finished steel production")
    assert ok is False
    assert "crude" in reason and "finished" in reason


def test_crude_vs_crude_ok():
    ok, _ = check_crude_vs_finished("crude steel production", "crude steel production")
    assert ok is True


def test_production_vs_capacity_detected():
    ok, reason = check_production_vs_capacity("production", "capacity")
    assert ok is False
    assert "kind mismatch" in reason


def test_production_vs_production_ok():
    ok, _ = check_production_vs_capacity("production", "production")
    assert ok is True


# ---- CAPEX basis -------------------------------------------------------

def test_annualised_vs_overnight_detected():
    ok, reason = check_annualised_vs_overnight("annualised", "overnight")
    assert ok is False
    assert "CAPEX basis mismatch" in reason


def test_annualised_vs_annualised_ok():
    ok, _ = check_annualised_vs_overnight("annualised", "annualised")
    assert ok is True


# ---- scenario ----------------------------------------------------------

def test_scenario_mismatch_detected():
    ok, reason = check_scenario("CPS", "NZS")
    assert ok is False
    assert "scenario mismatch" in reason


def test_scenario_ok():
    ok, _ = check_scenario("NZS", "NZS")
    assert ok is True


# ---- route / CCUS representation --------------------------------------

def test_route_not_represented_detected():
    ok, reason = check_route_represented("H2-DRI-EAF", ["BF-BOF", "Scrap-EAF"])
    assert ok is False
    assert "not represented" in reason


def test_route_represented_ok():
    ok, _ = check_route_represented("BF-BOF", ["BF-BOF", "Scrap-EAF"])
    assert ok is True


def test_ccs_required_but_missing_detected():
    ok, reason = check_ccs_representation(True, False)
    assert ok is False
    assert "CCUS" in reason


def test_ccs_consistent_ok():
    ok, _ = check_ccs_representation(True, True)
    assert ok is True
    ok2, _ = check_ccs_representation(False, False)
    assert ok2 is True


# ---- conversions -------------------------------------------------------

def test_mtoe_from_mwh():
    # 1 Mtoe = 11.63 TWh.
    assert mtoe_from_mwh(11.63) == pytest.approx(1.0, rel=1e-6)
    assert mtoe_from_mwh(0.0) == pytest.approx(0.0)


def test_pj_from_gj_per_t():
    # 27.3 GJ/t x 100 Mt = 2730 PJ.
    assert pj_from_gj_per_t(27.3, 100.0) == pytest.approx(2730.0)


# ---- relative difference / classification ------------------------------

def test_relative_difference_basic():
    assert relative_difference(110.0, 100.0) == pytest.approx(0.10)
    assert relative_difference(90.0, 100.0) == pytest.approx(-0.10)


def test_relative_difference_none_cases():
    assert relative_difference(None, 100.0) is None
    assert relative_difference(100.0, None) is None
    assert relative_difference(0.0, 0.0) is None
    assert relative_difference(10.0, 0.0) is None


def test_classify_match():
    assert classify_difference(100.0, 101.0) == classify_difference(100.0, 101.0)
    assert classify_difference(100.0, 100.0).value == "MATCH"


def test_classify_boundary_at_match_tolerance():
    assert classify_difference(100.0, 100.0).value == "MATCH"
    # exactly at MATCH_TOLERANCE -> MATCH
    assert classify_difference(100.0 * (1 + MATCH_TOLERANCE), 100.0).value == "MATCH"


def test_classify_close():
    # just above MATCH_TOLERANCE -> CLOSE
    assert classify_difference(100.0 * (1 + MATCH_TOLERANCE + 0.001), 100.0).value == "CLOSE"


def test_classify_material():
    # just above CLOSE_TOLERANCE -> MATERIAL_DIFFERENCE
    assert classify_difference(100.0 * (1 + CLOSE_TOLERANCE + 0.001), 100.0).value == "MATERIAL_DIFFERENCE"


def test_classify_zero_vol4():
    assert classify_difference(0.0, 0.0).value == "MATCH"
    assert classify_difference(1.0, 0.0).value == "MATERIAL_DIFFERENCE"


def test_classify_unresolved_when_side_missing():
    assert classify_difference(None, 100.0).value == "UNRESOLVED"
    assert classify_difference(100.0, None).value == "UNRESOLVED"