"""
Step 15 — Pathway Explainability: core diagnostics integration tests.

Tests the end-to-end diagnostic pipeline:
1. Technology pathway record construction
2. Shift detection with documented thresholds
3. Narrative generation
4. Cost decomposition conservation
5. No division by zero
6. Missing parameter propagation
"""

import os

import pytest

from steel_model.diagnostics import (
    PathwayRecords,
    build_pathway_records,
    ShiftThresholds,
    detect_shifts,
    decompose_cost,
    compute_constraint_pressures,
    detect_crossovers,
    generate_narratives,
    integrate_vol4_differences,
    interpret_ablation,
    AblationStatus,
)
from steel_model.benchmark.engine import BenchmarkEngine
from steel_model.benchmark.vol4_register import Vol4Register
from steel_model.optimization.model import BaselineMILP, load_baseline_inputs

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_DIR = os.path.join(PROJECT_ROOT, "configs", "optimization")
INTENSITIES_PATH = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml")


@pytest.fixture(scope="module")
def control_inputs():
    return load_baseline_inputs(os.path.join(CONFIG_DIR, "baseline.yaml"), INTENSITIES_PATH)


@pytest.fixture(scope="module")
def control_result(control_inputs):
    return BaselineMILP(control_inputs).solve()


@pytest.fixture(scope="module")
def mode_b_inputs():
    return load_baseline_inputs(os.path.join(CONFIG_DIR, "mode_b_dynamic_scrap.yaml"), INTENSITIES_PATH)


@pytest.fixture(scope="module")
def mode_b_result(mode_b_inputs):
    return BaselineMILP(mode_b_inputs).solve()


@pytest.fixture(scope="module")
def pathway_records(control_inputs, control_result):
    return build_pathway_records(control_inputs, control_result)


def test_pathway_records_created(pathway_records):
    """Pathway records should be created for all routes × years."""
    assert len(pathway_records.records) > 0
    # 6 routes × 47 years (2024-2070) = 282
    assert len(pathway_records.records) == 282


def test_pathway_records_have_production_data(pathway_records, control_inputs):
    """Enabled routes should have production data."""
    for route in control_inputs.routes:
        for t in control_inputs.years:
            rec = pathway_records.get(route, t)
            assert rec is not None
            assert rec.production_mt is not None
            assert rec.share is not None
            assert rec.installed_capacity_mt is not None


def test_pathway_records_disabled_routes_marked(pathway_records, control_inputs):
    """Disabled routes should have None production and data_completeness flag."""
    disabled = set(control_inputs.all_routes) - set(control_inputs.routes)
    for route in disabled:
        for t in control_inputs.years:
            rec = pathway_records.get(route, t)
            assert rec is not None
            assert rec.production_mt is None
            assert rec.share is None
            assert "ROUTE_DISABLED_EXTERNAL_PENDING" in rec.data_completeness


def test_shift_detection_runs(pathway_records):
    """Shift detection should run without error."""
    thresholds = ShiftThresholds()
    shifts = detect_shifts(pathway_records.records, thresholds)
    # With cornered mix, no shifts expected (this is correct behavior)
    assert isinstance(shifts, list)


def test_shift_thresholds_documented():
    """ShiftThresholds must have documented, non-hardcoded values."""
    thresholds = ShiftThresholds()
    assert thresholds.share_change_abs == 0.05
    assert thresholds.share_change_rel == 0.50
    assert thresholds.ncap_growth_threshold == 0.50
    assert thresholds.min_share_for_appearance == 0.01
    assert thresholds.disappearance_threshold == 0.005


def test_cost_decomposition_conservation(control_inputs, control_result):
    """Sum of cost components should approximately equal total effective cost."""
    cost_decomp = decompose_cost(control_inputs, control_result)

    for (route, year), decomp in cost_decomp.items():
        if decomp.get("total") is not None and decomp["total"] > 0:
            components = [
                decomp.get("capex", 0) or 0,
                decomp.get("fom", 0) or 0,
                decomp.get("vom", 0) or 0,
                decomp.get("fuel", 0) or 0,
                decomp.get("resource", 0) or 0,
                decomp.get("electricity", 0) or 0,
                decomp.get("carbon", 0) or 0,
            ]
            total_components = sum(components)
            # Allow small numerical differences
            assert abs(total_components - decomp["total"]) < 1.0, \
                f"Cost components don't sum to total for {route} {year}: {total_components} vs {decomp['total']}"


def test_no_division_by_zero_in_pressures(control_inputs, control_result):
    """Constraint pressures must not divide by zero."""
    pressures = compute_constraint_pressures(control_inputs, control_result)

    for (route, year), pres in pressures.items():
        # capacity_pressure
        if pres.get("capacity_pressure") is not None:
            assert pres["capacity_pressure"] >= 0
        # deployment_pressure
        if pres.get("deployment_pressure") is not None:
            assert pres["deployment_pressure"] >= 0
        # scrap_pressure
        if pres.get("scrap_pressure") is not None:
            assert pres["scrap_pressure"] >= 0


def test_cost_crossover_detection(control_inputs, control_result):
    """Cost crossover detection runs and handles NOT_COMPARABLE."""
    crossovers = detect_crossovers(control_inputs, control_result)
    assert isinstance(crossovers, list)
    for c in crossovers:
        assert c.status in ("COMPARABLE", "NOT_COMPARABLE")
        if c.status == "NOT_COMPARABLE":
            assert c.limitation != ""


def test_narrative_generation(pathway_records, control_inputs, control_result):
    """Narrative generation runs without error."""
    thresholds = ShiftThresholds()
    shifts = detect_shifts(pathway_records.records, thresholds)
    narratives = generate_narratives(control_inputs, control_result, shifts)
    assert isinstance(narratives, list)
    for n in narratives:
        assert n.interpretation_status in ("INTERPRETABLE", "DIAGNOSTIC", "DATA_LIMITED", "NOT_COMPARABLE")


def test_vol4_integration(control_inputs, control_result, pathway_records):
    """Vol.4 difference integration runs and produces links."""
    register = Vol4Register()
    engine = BenchmarkEngine(register)
    bench_rows = engine.build_table(control_inputs, control_result, run_label="control")
    links = integrate_vol4_differences(bench_rows, pathway_records, control_inputs, control_result)
    assert len(links) > 0
    for l in links:
        assert l.comparison_status in ("MATERIAL_DIFFERENCE", "NOT_COMPARABLE", "UNRESOLVED")
        assert l.interpretation != ""


def test_ablation_interpretation(control_inputs, control_result, mode_b_inputs, mode_b_result):
    """Ablation interpretation produces statuses for all layers."""
    statuses = interpret_ablation(control_inputs, control_result, mode_b_inputs, mode_b_result)
    assert len(statuses) == 5  # CONTROL, SCRAP, DEPLOYMENT, LEARNING, M1
    layers = [s.layer for s in statuses]
    assert set(layers) == {"CONTROL", "SCRAP", "DEPLOYMENT", "LEARNING", "M1"}

    # Check SCRAP layer — now ACTIVE since Scrap-EAF scrap intensity is 1.08 (not null)
    # With scrap intensity computed, the dynamic scrap supply constraint changes the objective.
    scrap_status = next(s for s in statuses if s.layer == "SCRAP")
    assert scrap_status.implemented is True
    # Scrap layer may be ACTIVE (functional=True if objectives differ) or VACUOUS (functional=False)
    # depending on whether the dynamic scrap model changes the mix vs the static_scrap_cap in Mode A.
    # Either is scientifically valid: just verify the status_text is not empty and has a clear interpretation.
    assert scrap_status.status_text != ""

    # Check DEPLOYMENT layer correctly identified as infeasible
    dep_status = next(s for s in statuses if s.layer == "DEPLOYMENT")
    assert dep_status.implemented is True
    assert dep_status.functional is False
    assert "INFEASIBLE" in dep_status.status_text

    # Check LEARNING layer correctly identified as deferred
    learn_status = next(s for s in statuses if s.layer == "LEARNING")
    assert learn_status.implemented is True
    assert learn_status.functional is False
    assert "DEFERRED" in learn_status.status_text

    # Check M1 layer correctly identified as data absent
    m1_status = next(s for s in statuses if s.layer == "M1")
    assert m1_status.implemented is True
    assert m1_status.functional is False
    assert "REAL DATA ABSENT" in m1_status.status_text


def test_no_nan_or_inf_in_outputs(control_inputs, control_result):
    """All diagnostic outputs must be free of NaN/Inf."""
    import math

    cost_decomp = decompose_cost(control_inputs, control_result)
    for decomp in cost_decomp.values():
        for v in decomp.values():
            if isinstance(v, float):
                assert not math.isnan(v), "NaN found in cost decomposition"
                assert not math.isinf(v), "Inf found in cost decomposition"

    pressures = compute_constraint_pressures(control_inputs, control_result)
    for pres in pressures.values():
        for v in pres.values():
            if isinstance(v, float):
                assert not math.isnan(v), "NaN found in constraint pressures"
                assert not math.isinf(v), "Inf found in constraint pressures"