"""
Step 15 — Cost Crossover Tests (Step 15 §14).

Tests:
1. Crossover detection between enabled routes
2. NOT_COMPARABLE for incomplete economics
3. Same cost basis enforcement
4. No false crossover from missing data
"""

import os

import pytest

from steel_model.diagnostics import detect_crossovers, CostCrossover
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


def test_crossover_detection_runs(control_inputs, control_result):
    """detect_crossovers runs without error."""
    crossovers = detect_crossovers(control_inputs, control_result)
    assert isinstance(crossovers, list)


def test_crossover_structure(control_inputs, control_result):
    """Each crossover has required fields."""
    crossovers = detect_crossovers(control_inputs, control_result)
    for c in crossovers:
        assert isinstance(c, CostCrossover)
        assert c.route_a in control_inputs.routes
        assert c.route_b in control_inputs.routes
        assert c.route_a != c.route_b
        assert c.status in ("COMPARABLE", "NOT_COMPARABLE")
        assert c.direction in ("A_overtook_B", "B_overtook_A", "ORDER_CHANGED", "NOT_COMPARABLE")


def test_not_comparable_for_scrap_eaf(control_inputs, control_result):
    """Crossovers involving Scrap-EAF must be NOT_COMPARABLE (scrap intensity EXTERNAL_PENDING)."""
    crossovers = detect_crossovers(control_inputs, control_result)
    scrap_crossovers = [c for c in crossovers
                        if c.route_a == "Scrap-EAF" or c.route_b == "Scrap-EAF"]
    for c in scrap_crossovers:
        assert c.status == "NOT_COMPARABLE"
        assert "SCRAP_INTENSITY" in c.limitation or "scrap" in c.limitation.lower()


def test_not_comparable_for_disabled_routes(control_inputs, control_result):
    """Crossovers with disabled routes not generated (only enabled routes compared)."""
    crossovers = detect_crossovers(control_inputs, control_result)
    for c in crossovers:
        assert c.route_a in control_inputs.routes
        assert c.route_b in control_inputs.routes


def test_crossover_year_in_range(control_inputs, control_result):
    """Crossover year must be within model horizon."""
    crossovers = detect_crossovers(control_inputs, control_result)
    for c in crossovers:
        if c.status == "COMPARABLE":
            assert c.crossover_year >= min(control_inputs.years)
            assert c.crossover_year <= max(control_inputs.years)


def test_cost_ordering_consistency(control_inputs, control_result):
    """If crossover detected, cost ordering must actually change."""
    crossovers = detect_crossovers(control_inputs, control_result)
    from steel_model.diagnostics.cost_diagnostics import decompose_cost

    cost_decomp = decompose_cost(control_inputs, control_result)

    for c in crossovers:
        if c.status == "COMPARABLE":
            # Get costs just before and at crossover year
            before_year = c.crossover_year - 1
            if before_year < min(control_inputs.years):
                before_year = min(control_inputs.years)

            cost_a_before = cost_decomp.get((c.route_a, before_year), {}).get("total")
            cost_b_before = cost_decomp.get((c.route_b, before_year), {}).get("total")
            cost_a_after = cost_decomp.get((c.route_a, c.crossover_year), {}).get("total")
            cost_b_after = cost_decomp.get((c.route_b, c.crossover_year), {}).get("total")

            if all(v is not None for v in [cost_a_before, cost_b_before, cost_a_after, cost_b_after]):
                # Ordering must have flipped
                before_order = "A" if cost_a_before < cost_b_before else "B"
                after_order = "A" if cost_a_after < cost_b_after else "B"
                assert before_order != after_order, \
                    f"Cost ordering did not flip at crossover for {c.route_a}/{c.route_b}"


def test_no_crossover_when_costs_equal(control_inputs, control_result):
    """If costs are always equal, no crossover should be reported."""
    crossovers = detect_crossovers(control_inputs, control_result)
    from steel_model.diagnostics.cost_diagnostics import decompose_cost

    cost_decomp = decompose_cost(control_inputs, control_result)

    # Check pairs that never cross
    for c in crossovers:
        if c.status == "COMPARABLE":
            # Verify there's an actual cost difference at crossover
            cost_a = cost_decomp.get((c.route_a, c.crossover_year), {}).get("total")
            cost_b = cost_decomp.get((c.route_b, c.crossover_year), {}).get("total")
            if cost_a is not None and cost_b is not None:
                assert abs(cost_a - cost_b) > 1.0, "Crossover reported but costs nearly equal"


def test_crossover_with_same_cost_basis(control_inputs, control_result):
    """Only routes with same cost basis (annualised CAPEX + FOM+VOM + resource) are compared."""
    crossovers = detect_crossovers(control_inputs, control_result)
    for c in crossovers:
        if c.status == "NOT_COMPARABLE":
            # Should have a documented limitation
            assert c.limitation != ""
            assert len(c.limitation) > 10