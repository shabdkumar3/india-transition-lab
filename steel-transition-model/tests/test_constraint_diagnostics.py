"""
Step 15 — Constraint Diagnostics Tests (Step 15 §14).

Tests:
1. Constraint slack computation
2. Binding status detection
3. Pressure calculation (used/available)
4. No division by zero
5. Scrap constraint binding detection
6. Deployment constraint binding detection
"""

import os

import pytest

from steel_model.diagnostics import compute_constraint_pressures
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
def pressures(control_inputs, control_result):
    return compute_constraint_pressures(control_inputs, control_result)


def test_all_routes_years_present(pressures, control_inputs):
    """Pressures computed for all routes × years."""
    for route in control_inputs.all_routes:
        for year in control_inputs.years:
            assert (route, year) in pressures


def test_capacity_pressure_valid(pressures, control_inputs):
    """Capacity pressure = used / available, no division by zero."""
    for route in control_inputs.routes:
        for year in control_inputs.years:
            pres = pressures[(route, year)]
            cap_avail = pres.get("capacity_available")
            cap_used = pres.get("capacity_used")

            if cap_avail is not None and cap_used is not None:
                # Slack = available - used
                assert pres.get("capacity_slack") == cap_avail - cap_used

                if cap_avail > 0:
                    pressure = pres.get("capacity_pressure")
                    assert pressure is not None
                    assert abs(pressure - (cap_used / cap_avail)) < 1e-6
                    assert pressure >= 0
                else:
                    # When available = 0, pressure should be None
                    assert pres.get("capacity_pressure") is None


def test_capacity_binding_status(pressures, control_inputs):
    """Binding status correctly detected when slack <= 1e-6."""
    for route in control_inputs.routes:
        for year in control_inputs.years:
            pres = pressures[(route, year)]
            slack = pres.get("capacity_slack")
            binding = pres.get("capacity_binding")

            if slack is not None:
                expected_binding = slack <= 1e-6 and pres.get("capacity_available", 0) > 0
                assert binding == expected_binding


def test_deployment_pressure_no_division_by_zero(pressures, control_inputs):
    """Deployment pressure handles None and zero limits."""
    for route in control_inputs.routes:
        for year in control_inputs.years:
            pres = pressures[(route, year)]
            dep_avail = pres.get("deployment_available")
            dep_used = pres.get("deployment_used")

            if dep_avail is not None:
                if dep_avail > 0:
                    pressure = pres.get("deployment_pressure")
                    assert pressure is not None
                    assert abs(pressure - (dep_used / dep_avail)) < 1e-6
                else:
                    # Zero limit -> pressure should be None
                    assert pres.get("deployment_pressure") is None
            else:
                # No limit set -> pressure should be None
                assert pres.get("deployment_pressure") is None


def test_deployment_binding(pressures, control_inputs):
    """Deployment binding correctly detected."""
    for route in control_inputs.routes:
        for year in control_inputs.years:
            pres = pressures[(route, year)]
            dep_avail = pres.get("deployment_available")
            dep_slack = pres.get("deployment_slack")
            dep_binding = pres.get("deployment_binding")

            if dep_avail is not None:
                expected = dep_slack is not None and dep_slack <= 1e-6
                assert dep_binding == expected


def test_scrap_pressure_when_scrap_engine_active(pressures, control_inputs):
    """Scrap pressure computed when scrap engine is active (Mode B)."""
    # In control run (MODE A), scrap_engine is None
    # Scrap pressure should be None
    for route in control_inputs.routes:
        for year in control_inputs.years:
            pres = pressures[(route, year)]
            # In MODE A, scrap constraint not active
            assert pres.get("scrap_available") is None
            assert pres.get("scrap_pressure") is None
            assert pres.get("scrap_binding") is False


def test_resource_pressure_bounded(pressures, control_inputs):
    """Resource pressure should be bounded [0, 1]."""
    for route in control_inputs.routes:
        for year in control_inputs.years:
            pres = pressures[(route, year)]
            rp = pres.get("resource_pressure")
            if rp is not None:
                assert 0 <= rp <= 1.0


def test_emission_pressure_bounded(pressures, control_inputs):
    """Emission pressure should be bounded."""
    for route in control_inputs.routes:
        for year in control_inputs.years:
            pres = pressures[(route, year)]
            ep = pres.get("emission_pressure")
            if ep is not None:
                assert ep >= 0


def test_disabled_routes_have_none_pressures(pressures, control_inputs):
    """Disabled routes should have None for all pressure fields."""
    disabled = set(control_inputs.all_routes) - set(control_inputs.routes)
    for route in disabled:
        for year in control_inputs.years:
            pres = pressures[(route, year)]
            for key in ("capacity_available", "capacity_used", "capacity_slack", "capacity_pressure",
                        "deployment_available", "deployment_used", "deployment_slack", "deployment_pressure",
                        "scrap_available", "scrap_used", "scrap_slack", "scrap_pressure",
                        "resource_pressure", "emission_pressure", "learning_effect"):
                assert pres.get(key) is None, f"{route} {year} {key} should be None"


def test_constraint_slack_non_negative(pressures, control_inputs):
    """Slack should be non-negative when available > 0."""
    for route in control_inputs.routes:
        for year in control_inputs.years:
            pres = pressures[(route, year)]
            for key in ("capacity_slack", "deployment_slack", "scrap_slack"):
                val = pres.get(key)
                if val is not None:
                    assert val >= -1e-6, f"Negative slack: {route} {year} {key}={val}"