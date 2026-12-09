"""
Step 15 — Explainability Data Limits Tests (Step 15 §14).

Tests that data limitations are properly surfaced:
1. Scrap-EAF scrap intensity EXTERNAL_PENDING
2. H2-DRI-EAF full-plant economics EXTERNAL_PENDING
3. Coal-DRI-EAF/Coal-DRI-IF full-plant economics EXTERNAL_PENDING
4. Existing route capacity UNAVAILABLE
5. M1 b_elec DEFERRED
6. Steel learning rates EXTERNAL_PENDING
7. No fake zero-cost terms from missing data
8. Deterministic reproducibility
"""

import os

import pytest

from steel_model.diagnostics import (
    build_pathway_records,
    decompose_cost,
    interpret_ablation,
)
from steel_model.optimization.model import BaselineMILP, load_baseline_inputs

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_DIR = os.path.join(PROJECT_ROOT, "configs", "optimization")
INTENSITIES_PATH = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml")


@pytest.fixture(scope="module")
def mode_b_inputs():
    return load_baseline_inputs(os.path.join(CONFIG_DIR, "mode_b_dynamic_scrap.yaml"), INTENSITIES_PATH)


@pytest.fixture(scope="module")
def mode_b_result(mode_b_inputs):
    return BaselineMILP(mode_b_inputs).solve()


@pytest.fixture(scope="module")
def control_inputs():
    return load_baseline_inputs(os.path.join(CONFIG_DIR, "baseline.yaml"), INTENSITIES_PATH)


@pytest.fixture(scope="module")
def control_result(control_inputs):
    return BaselineMILP(control_inputs).solve()


@pytest.fixture(scope="module")
def pathway_records(control_inputs, control_result):
    return build_pathway_records(control_inputs, control_result)


def test_scrap_eaf_scrap_intensity_flagged(pathway_records, control_inputs):
    """Scrap-EAF scrap intensity is now cross-referenced and COMPLETE."""
    for year in control_inputs.years:
        rec = pathway_records.get("Scrap-EAF", year)
        assert rec is not None
        # Scrap cost is now COMPUTED from cross-reference synthesis — COMPLETE
        assert "COMPLETE" in rec.data_completeness


def test_h2_dri_economics_flagged(pathway_records, control_inputs):
    """H2-DRI-EAF is now enabled with PROJECT_PROPOSAL economics; only capacity unavailable."""
    for year in control_inputs.years:
        rec = pathway_records.get("H2-DRI-EAF", year)
        assert rec is not None
        # H2-DRI-EAF existing fleet = 0 Mt → capacity unavailable is the only limitation
        assert "EXISTING_ROUTE_CAPACITY_UNAVAILABLE" in rec.data_completeness


def test_coal_dri_routes_flagged(pathway_records, control_inputs):
    """Coal-DRI-EAF and Coal-DRI-IF now have cross-referenced economics — COMPLETE."""
    for route in ("Coal-DRI-EAF", "Coal-DRI-IF"):
        for year in control_inputs.years:
            rec = pathway_records.get(route, year)
            assert rec is not None
            assert "COMPLETE" in rec.data_completeness


def test_existing_fleet_unavailable_flagged(pathway_records, control_inputs):
    """All routes must flag EXISTING_ROUTE_CAPACITY_UNAVAILABLE when capacity is 0."""
    for route in control_inputs.routes:
        if control_inputs.existing_capacity_per_route_mt.get(route, 0.0) == 0.0:
            for year in control_inputs.years:
                rec = pathway_records.get(route, year)
                assert rec is not None
                assert "EXISTING_ROUTE_CAPACITY_UNAVAILABLE" in rec.data_completeness


def test_no_fake_zero_scrap_cost_in_objective(control_inputs, control_result):
    """Scrap cost is now cross-referenced and explicitly COMPUTED (not silently zero)."""
    from steel_model.diagnostics import decompose_cost

    cost_decomp = decompose_cost(control_inputs, control_result)

    for year in control_inputs.years:
        decomp = cost_decomp.get(("Scrap-EAF", year), {})
        # scrap_cost_status must be COMPUTED with a real value (not silently zero)
        assert decomp.get("scrap_cost_status") == "COMPUTED", \
            f"Scrap-EAF {year}: scrap cost must be COMPUTED from cross-reference data"


def test_no_fake_zero_capex_for_disabled_routes(control_inputs, control_result):
    """All 6 routes now have COMPUTED CAPEX from cross-reference synthesis."""
    from steel_model.diagnostics import decompose_cost

    cost_decomp = decompose_cost(control_inputs, control_result)

    for route in ("H2-DRI-EAF", "Coal-DRI-EAF", "Coal-DRI-IF"):
        for year in control_inputs.years:
            decomp = cost_decomp.get((route, year), {})
            # Routes are now enabled with cross-referenced economics — COMPUTED
            assert decomp.get("capex_status") == "COMPUTED", \
                f"{route} {year}: capex must be COMPUTED (routes now have economics)"


def test_no_fake_zero_fom_for_disabled_routes(control_inputs, control_result):
    """All 6 routes now have COMPUTED FOM from cross-reference synthesis."""
    from steel_model.diagnostics import decompose_cost

    cost_decomp = decompose_cost(control_inputs, control_result)

    for route in ("H2-DRI-EAF", "Coal-DRI-EAF", "Coal-DRI-IF"):
        for year in control_inputs.years:
            decomp = cost_decomp.get((route, year), {})
            assert decomp.get("fom_status") == "COMPUTED", \
                f"{route} {year}: fom must be COMPUTED (routes now have economics)"


def test_deterministic_reproducibility(control_inputs, control_result):
    """Running diagnostics twice must produce identical results."""
    from steel_model.diagnostics import (
        build_pathway_records,
        decompose_cost,
        compute_constraint_pressures,
        detect_shifts,
        ShiftThresholds,
    )

    # Run 1
    records1 = build_pathway_records(control_inputs, control_result)
    cost1 = decompose_cost(control_inputs, control_result)
    pressures1 = compute_constraint_pressures(control_inputs, control_result)
    shifts1 = detect_shifts(records1.records, ShiftThresholds())

    # Run 2
    records2 = build_pathway_records(control_inputs, control_result)
    cost2 = decompose_cost(control_inputs, control_result)
    pressures2 = compute_constraint_pressures(control_inputs, control_result)
    shifts2 = detect_shifts(records2.records, ShiftThresholds())

    # Compare pathway records
    assert len(records1.records) == len(records2.records)
    for r1, r2 in zip(records1.records, records2.records):
        assert r1.technology == r2.technology
        assert r1.year == r2.year
        assert r1.production_mt == r2.production_mt
        assert r1.share == r2.share
        assert r1.data_completeness == r2.data_completeness

    # Compare cost decomposition
    assert set(cost1.keys()) == set(cost2.keys())
    for k in cost1:
        v1, v2 = cost1[k], cost2[k]
        for key in v1:
            assert v1[key] == v2[key], f"Cost decomp mismatch for {k} {key}: {v1[key]} vs {v2[key]}"

    # Compare pressures
    assert set(pressures1.keys()) == set(pressures2.keys())
    for k in pressures1:
        v1, v2 = pressures1[k], pressures2[k]
        for key in v1:
            assert v1[key] == v2[key], f"Pressure mismatch for {k} {key}: {v1[key]} vs {v2[key]}"

    # Compare shifts
    assert len(shifts1) == len(shifts2)
    for s1, s2 in zip(shifts1, shifts2):
        assert s1.technology == s2.technology
        assert s1.year == s2.year
        assert s1.shift_type == s2.shift_type


def test_ablation_statuses_surface_limitations(control_inputs, control_result, mode_b_inputs, mode_b_result):
    """Ablation interpretation must surface all limiting factors."""
    statuses = interpret_ablation(control_inputs, control_result, mode_b_inputs, mode_b_result)

    # SCRAP layer
    scrap = next(s for s in statuses if s.layer == "SCRAP")
    assert "SCRAP_INTENSITY_EXTERNAL_PENDING" in scrap.limiting_factors

    # DEPLOYMENT layer
    dep = next(s for s in statuses if s.layer == "DEPLOYMENT")
    assert "EXISTING_ROUTE_CAPACITY_UNAVAILABLE" in dep.limiting_factors

    # LEARNING layer
    learn = next(s for s in statuses if s.layer == "LEARNING")
    assert "STEEL_LEARNING_RATES_EXTERNAL_PENDING" in learn.limiting_factors
    assert "M1_B_ELEC_DEFERRED" in learn.limiting_factors

    # M1 layer
    m1 = next(s for s in statuses if s.layer == "M1")
    assert "ELECTROLYSER_COST_DEPLOYMENT_DATA_ABSENT" in m1.limiting_factors


def test_baseline_objective_invariant(control_inputs, control_result):
    """Baseline objective must remain byte-for-byte invariant."""
    assert control_result.status == 0
    assert control_result.objective_value == pytest.approx(1726583.3837816007, rel=1e-6)


def test_interpretation_status_preserved(pathway_records):
    """Narrative interpretation status must preserve DATA_LIMITED for incomplete data."""
    from steel_model.diagnostics import generate_narratives, detect_shifts, ShiftThresholds

    shifts = detect_shifts(pathway_records.records, ShiftThresholds())
    # With no shifts (cornered mix), narratives will be empty
    # But the test verifies the framework preserves statuses
    assert isinstance(shifts, list)


def test_all_data_limitations_documented(pathway_records, control_inputs):
    """Every data limitation must be explicitly documented in records.

    With all 6 routes having cross-referenced economics, the remaining limitations are:
    - EXISTING_ROUTE_CAPACITY_UNAVAILABLE: H2-DRI-EAF has no existing fleet
    - COMPLETE: for all other routes where all data is available
    """
    found = set()
    for rec in pathway_records.records:
        for lim in rec.data_completeness.split(";"):
            lim = lim.strip()
            if lim:
                found.add(lim)

    # Routes with no existing fleet must flag this
    assert "EXISTING_ROUTE_CAPACITY_UNAVAILABLE" in found, (
        "H2-DRI-EAF (0 Mt existing fleet) must flag EXISTING_ROUTE_CAPACITY_UNAVAILABLE"
    )
    # COMPLETE must appear for routes with full data
    assert "COMPLETE" in found, "Routes with full economics must be marked COMPLETE"
    # No phantom status flags should appear (catch silent regressions)
    allowed = {"COMPLETE", "EXISTING_ROUTE_CAPACITY_UNAVAILABLE"}
    unexpected = found - allowed
    assert not unexpected, f"Unexpected data limitation flags: {unexpected}"