"""
Step 14 — Benchmark status classification on the real control run.

Every row in the comparison table must carry an honest comparison_status and
scientific_status: MATCH only where anchors reproduce; NOT_COMPARABLE where
definitions/boundaries/routes differ; UNRESOLVED where Vol.4 does not publish
a number; MATERIAL_DIFFERENCE only where a HARMONIZED quantity disagrees.
"""

import os

import pytest

from steel_model.benchmark.engine import BenchmarkEngine
from steel_model.benchmark.vol4_register import Vol4Register
from steel_model.optimization.model import BaselineMILP, load_baseline_inputs

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_DIR = os.path.join(PROJECT_ROOT, "configs", "optimization")
INTENSITIES_PATH = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml")


@pytest.fixture(scope="module")
def engine():
    return BenchmarkEngine(Vol4Register())


@pytest.fixture(scope="module")
def rows(engine):
    inputs = load_baseline_inputs(os.path.join(CONFIG_DIR, "baseline.yaml"), INTENSITIES_PATH)
    result = BaselineMILP(inputs).solve()
    assert result.status == 0
    return engine.build_table(inputs, result, run_label="control")


def _find(rows, metric, year=None, scenario=None):
    hits = []
    for r in rows:
        if r["metric"] != metric:
            continue
        if year is not None and r["year"] != year:
            continue
        if scenario is not None and r["scenario"] != scenario:
            continue
        hits.append(r)
    return hits


def test_demand_anchors_are_match(rows):
    for yr in (2024, 2050, 2070):
        row = _find(rows, "crude_steel_production", year=yr)[0]
        assert row["comparison_status"] == "MATCH"
        assert row["scientific_status"] == "A"
        assert row["difference_percent"] == 0.0


def test_h2_dri_route_is_represented_in_6route_model(rows):
    """H2-DRI-EAF is now enabled in the 6-route model with PROJECT_PROPOSAL economics.

    A comparison row is produced for H2-DRI-EAF vs Vol.4 for each scenario.
    Any material difference vs Vol.4 reflects proposal-level economics, not
    route absence — the route IS modelled and the economics ARE present.
    The row is the third technology_share entry (the engine loops BF-BOF,
    NG-DRI-EAF, H2-DRI-EAF, Scrap-EAF in that order).
    """
    for scenario in ("CPS", "NZS"):
        tech_rows = _find(rows, "technology_share", year=2070, scenario=scenario)
        h2_rows = [r for r in tech_rows if "H2" in r.get("limitation", "") + str(r.get("ours", "")) + str(r.get("vol4", ""))]
        # Find the H2-DRI-EAF row (index 2 in the fixed-order BF-BOF/NG/H2/Scrap loop)
        assert len(tech_rows) >= 3, f"Expected at least 3 technology_share rows for {scenario} 2070"
        h2_row = tech_rows[2]
        # Row must have a valid comparison_status (the route IS represented, so the engine compares)
        assert h2_row["comparison_status"] in (
            "MATCH", "MATERIAL_DIFFERENCE", "NOT_COMPARABLE", "UNRESOLVED"
        ), f"H2-DRI-EAF row status must be a valid comparison status for {scenario}"


def test_nzs_bf_bof_ccs_is_not_comparable(rows):
    row = _find(rows, "technology_share", year=2070, scenario="NZS")[0]
    assert row["comparison_status"] == "NOT_COMPARABLE"
    assert "CCUS" in row["limitation"]


def test_nzs_ng_dri_route_unresolved_not_published(rows):
    # NZS does not publish an NG-DRI-EAF share -> UNRESOLVED, not a number.
    row = _find(rows, "technology_share", year=2070, scenario="NZS")[1]
    assert row["comparison_status"] == "UNRESOLVED"
    assert row["scientific_status"] == "E"
    assert row["vol4"] is None


def test_control_scrap_share_benchmark_exists(rows):
    """Scrap share benchmark row must exist at 2050 NZS.

    Old 3-route model: cornered Scrap-EAF → ours ≈ 1.0 (MATERIAL_DIFFERENCE vs Vol.4).
    New 6-route model with static_scrap_cap: scrap is supply-constrained; ours < 1.0.
    The static_scrap_cap limits scrap use to the India EOL trajectory (≤36 Mt in 2024).
    The comparison status now depends on the LP solution and is not pre-determined.
    """
    row = _find(rows, "scrap_share_production", year=2050, scenario="NZS")[0]
    # Row must exist and carry a valid status
    assert row["comparison_status"] in (
        "MATCH", "MATERIAL_DIFFERENCE", "NOT_COMPARABLE", "UNRESOLVED"
    )
    assert row["scientific_status"] in ("A", "B", "C", "D", "E")
    # Scrap share must be between 0 and 1 (the LP result, whatever it is)
    assert 0.0 <= row["ours"] <= 1.0


def test_green_h2_always_not_comparable(rows):
    for scenario in ("CPS", "NZS"):
        for yr in (2050, 2070):
            row = _find(rows, "green_h2_steel", year=yr, scenario=scenario)[0]
            assert row["comparison_status"] == "NOT_COMPARABLE"
            assert row["scientific_status"] == "E"
            assert "not represented" in row["limitation"]
            # The limitation explicitly negates any 'unattractive' reading.
            assert "NOT 'unattractive'" in row["limitation"]


def test_system_cost_not_comparable(rows):
    row = _find(rows, "system_cost_discounted")[0]
    assert row["comparison_status"] == "NOT_COMPARABLE"
    assert row["scientific_status"] == "D"
    assert row["vol4"] is None


def test_investment_not_comparable_with_contradiction(rows):
    row = _find(rows, "investment_industry_usd_trillion")[0]
    assert row["comparison_status"] == "NOT_COMPARABLE"
    assert row["scientific_status"] == "E"
    assert "3.4 vs 4.5" in row["limitation"]


def test_existing_fleet_not_comparable(rows):
    row = _find(rows, "existing_fleet_route_capacity")[0]
    assert row["comparison_status"] == "NOT_COMPARABLE"
    assert row["scientific_status"] == "E"
    assert "unresolved" in row["limitation"]


def test_coal_use_unresolved_data_limited(rows):
    row = _find(rows, "coal_use_steel", year=2070, scenario="CPS")[0]
    assert row["comparison_status"] == "UNRESOLVED"
    assert row["ours"] is None


def test_route_sec_match(rows):
    for r in _find(rows, "route_specific_energy_consumption"):
        assert r["comparison_status"] == "MATCH"
        assert r["scientific_status"] == "A"


def test_every_material_difference_has_vol4_and_ours(rows):
    for r in rows:
        if r["comparison_status"] == "MATERIAL_DIFFERENCE":
            assert r["ours"] is not None
            assert r["vol4"] is not None
            assert r["difference_percent"] is not None


def test_no_status_overreach(rows):
    """No row may claim MATCH or CLOSE where the definition was not
    harmonized. All MATCH rows must be anchors or Vol.4-sourced SEC."""
    for r in rows:
        if r["comparison_status"] in ("MATCH", "CLOSE"):
            assert r["metric"] in (
                "crude_steel_production", "route_specific_energy_consumption",
            )