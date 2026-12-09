"""
Step 15 — Driver Decomposition Tests (Step 15 §14).

Tests:
1. Driver vocabulary enforcement
2. Confidence level validation
3. No causality claims without evidence
4. Scrap-EAF incomplete-cost handling
5. H2-DRI incomplete-cost handling
6. Data availability limitation surfacing
"""

import os

import pytest

from steel_model.diagnostics import (
    DRIVER_VOCABULARY,
    CONFIDENCE_LEVELS,
    DriverAttribution,
    classify_drivers,
    TechnologyShift,
)
from steel_model.diagnostics.cost_diagnostics import decompose_cost
from steel_model.diagnostics.constraint_diagnostics import compute_constraint_pressures
from steel_model.diagnostics.pathway_record import build_pathway_records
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
def pathway_records(control_inputs, control_result):
    return build_pathway_records(control_inputs, control_result)


@pytest.fixture(scope="module")
def cost_decomp(control_inputs, control_result):
    return decompose_cost(control_inputs, control_result)


@pytest.fixture(scope="module")
def pressures(control_inputs, control_result):
    return compute_constraint_pressures(control_inputs, control_result)


def test_driver_vocabulary_enforced():
    """DriverAttribution must reject unknown drivers."""
    shift = TechnologyShift(
        technology="BF-BOF", year=2050, shift_type="SHARE_INCREASE",
        magnitude=0.1, previous_value=0.0, current_value=0.1,
        threshold_used=0.05, confidence="HIGH"
    )
    with pytest.raises(ValueError):
        DriverAttribution(
            shift=shift,
            driver="INVALID_DRIVER",
            evidence="some evidence",
            confidence="HIGH",
            supporting_data={},
        )


def test_confidence_levels_enforced():
    """DriverAttribution must reject invalid confidence levels."""
    shift = TechnologyShift(
        technology="BF-BOF", year=2050, shift_type="SHARE_INCREASE",
        magnitude=0.1, previous_value=0.0, current_value=0.1,
        threshold_used=0.05, confidence="HIGH"
    )
    with pytest.raises(ValueError):
        DriverAttribution(
            shift=shift,
            driver="COST_COMPETITIVENESS",
            evidence="some evidence",
            confidence="VERY_HIGH",  # invalid
            supporting_data={},
        )


def test_no_attribution_without_evidence():
    """DriverAttribution must reject empty evidence."""
    shift = TechnologyShift(
        technology="BF-BOF", year=2050, shift_type="SHARE_INCREASE",
        magnitude=0.1, previous_value=0.0, current_value=0.1,
        threshold_used=0.05, confidence="HIGH"
    )
    with pytest.raises(ValueError):
        DriverAttribution(
            shift=shift,
            driver="COST_COMPETITIVENESS",
            evidence="   ",  # whitespace only
            confidence="HIGH",
            supporting_data={},
        )


def test_driver_vocabulary_complete():
    """Driver vocabulary covers all required categories."""
    required = {
        "COST_COMPETITIVENESS",
        "EXISTING_ASSET_RETIREMENT",
        "RESOURCE_AVAILABILITY",
        "SCRAP_AVAILABILITY",
        "DEPLOYMENT_CONSTRAINT",
        "EMISSIONS_CONSTRAINT",
        "LEARNING_EFFECT",
        "DEMAND_GROWTH",
        "DATA_AVAILABILITY_LIMITATION",
    }
    assert set(DRIVER_VOCABULARY) == required


def test_confidence_levels():
    assert set(CONFIDENCE_LEVELS) == {"HIGH", "MEDIUM", "LOW"}


def test_scrap_eaf_missing_cost_handling(control_inputs, control_result, cost_decomp):
    """Scrap-EAF scrap cost is now COMPUTED from cross-reference synthesis."""
    for year in control_inputs.years:
        decomp = cost_decomp.get(("Scrap-EAF", year), {})
        assert decomp.get("scrap_cost_status") == "COMPUTED", \
            f"Scrap-EAF {year}: scrap_cost_status should be COMPUTED (cross-referenced)"


def test_h2_dri_not_represented(control_inputs, control_result, cost_decomp):
    """H2-DRI-EAF is now enabled with PROJECT_PROPOSAL economics."""
    assert "H2-DRI-EAF" in control_inputs.routes, "H2-DRI-EAF is now enabled (6-route model)"
    for year in control_inputs.years:
        decomp = cost_decomp.get(("H2-DRI-EAF", year), {})
        assert decomp.get("capex_status") == "COMPUTED", \
            f"H2-DRI-EAF {year}: capex must be COMPUTED (cross-referenced)"
        assert decomp.get("fom_status") == "COMPUTED", \
            f"H2-DRI-EAF {year}: fom must be COMPUTED (cross-referenced)"


def test_coal_dri_routes_not_represented(control_inputs, control_result, cost_decomp):
    """Coal-DRI-EAF and Coal-DRI-IF are now enabled with cross-referenced economics."""
    for route in ("Coal-DRI-EAF", "Coal-DRI-IF"):
        assert route in control_inputs.routes, f"{route} is now enabled (6-route model)"
        for year in control_inputs.years:
            decomp = cost_decomp.get((route, year), {})
            assert decomp.get("capex_status") == "COMPUTED", \
                f"{route} {year}: capex must be COMPUTED"
            assert decomp.get("fom_status") == "COMPUTED", \
                f"{route} {year}: fom must be COMPUTED"


def test_existing_fleet_unavailable_surfaced(control_inputs, control_result, pathway_records):
    """Existing route capacity unavailable must appear in data_completeness."""
    for route in control_inputs.all_routes:
        if control_inputs.existing_capacity_per_route_mt.get(route, 0.0) == 0.0:
            for year in control_inputs.years:
                rec = pathway_records.get(route, year)
                if rec and "EXISTING_ROUTE_CAPACITY_UNAVAILABLE" not in rec.data_completeness:
                    # Only check for routes that are enabled (disabled routes have different flag)
                    if route in control_inputs.routes:
                        assert "EXISTING_ROUTE_CAPACITY_UNAVAILABLE" in rec.data_completeness


def test_driver_classification_returns_attributions(
    control_inputs, control_result, pathway_records, cost_decomp, pressures
):
    """classify_drivers should return attributions with proper structure."""
    # Create a synthetic shift for testing
    shift = TechnologyShift(
        technology="Scrap-EAF",
        year=2050,
        shift_type="SHARE_INCREASE",
        magnitude=0.1,
        previous_value=0.8,
        current_value=0.9,
        threshold_used=0.05,
        confidence="HIGH",
    )

    drivers = classify_drivers(
        shift, control_inputs, control_result, cost_decomp, pressures, pathway_records.records
    )

    assert isinstance(drivers, list)
    for d in drivers:
        assert d.driver in DRIVER_VOCABULARY
        assert d.confidence in CONFIDENCE_LEVELS
        assert d.evidence.strip() != ""
        assert isinstance(d.supporting_data, dict)


def test_data_availability_limitation_driver_always_present(
    control_inputs, control_result, pathway_records, cost_decomp, pressures
):
    """With all costs COMPUTED, drivers reflect economics and constraints (not data absence).

    Scrap-EAF share changes are now explained by COST_COMPETITIVENESS or
    RESOURCE_AVAILABILITY drivers, not DATA_AVAILABILITY_LIMITATION.
    """
    shift = TechnologyShift(
        technology="Scrap-EAF",
        year=2050,
        shift_type="SHARE_INCREASE",
        magnitude=0.1,
        previous_value=0.8,
        current_value=0.9,
        threshold_used=0.05,
        confidence="HIGH",
    )

    drivers = classify_drivers(
        shift, control_inputs, control_result, cost_decomp, pressures, pathway_records.records
    )

    # All costs are now computed — classify_drivers emits economic/constraint drivers
    assert len(drivers) > 0, "classify_drivers must emit at least one attribution"
    driver_names = {d.driver for d in drivers}
    economic_drivers = {"COST_COMPETITIVENESS", "RESOURCE_AVAILABILITY", "EMISSIONS_CONSTRAINT"}
    assert driver_names & economic_drivers, (
        f"At least one economic driver expected; got {driver_names}"
    )
    # All emitted drivers must be in the vocabulary
    for d in drivers:
        assert d.driver in DRIVER_VOCABULARY


def test_no_causal_language_in_evidence(
    control_inputs, control_result, pathway_records, cost_decomp, pressures
):
    """Evidence must not claim causality (no 'because', 'caused by', etc.)."""
    shift = TechnologyShift(
        technology="BF-BOF",
        year=2050,
        shift_type="SHARE_DECREASE",
        magnitude=0.1,
        previous_value=0.3,
        current_value=0.2,
        threshold_used=0.05,
        confidence="HIGH",
    )

    drivers = classify_drivers(
        shift, control_inputs, control_result, cost_decomp, pressures, pathway_records.records
    )

    for d in drivers:
        evidence_lower = d.evidence.lower()
        # Must not contain causal claims
        assert "because" not in evidence_lower
        assert "caused by" not in evidence_lower
        assert "due to" not in evidence_lower
        assert "proves" not in evidence_lower
        # Should use careful language
        assert any(phrase in evidence_lower for phrase in
                   ["consistent with", "associated with", "supported by", "may", "could", "suggests"])