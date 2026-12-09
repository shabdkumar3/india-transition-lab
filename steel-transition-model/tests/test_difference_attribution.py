"""
Step 14 — Difference attribution: evidence-backed drivers for every
MATERIAL_DIFFERENCE, and the no-causality rule (no attribution without
evidence).
"""

import os

import pytest

from steel_model.benchmark.attribution import (
    CONFIDENCE_LEVELS,
    DRIVER_VOCABULARY,
    MATERIAL_DIFFERENCE_ATTRIBUTIONS,
    Attribution,
    attribution_table,
)
from steel_model.benchmark.engine import BenchmarkEngine
from steel_model.benchmark.vol4_register import Vol4Register
from steel_model.optimization.model import BaselineMILP, load_baseline_inputs

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_DIR = os.path.join(PROJECT_ROOT, "configs", "optimization")
INTENSITIES_PATH = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml")


@pytest.fixture(scope="module")
def material_rows():
    engine = BenchmarkEngine(Vol4Register())
    inputs = load_baseline_inputs(os.path.join(CONFIG_DIR, "baseline.yaml"), INTENSITIES_PATH)
    result = BaselineMILP(inputs).solve()
    rows = engine.build_table(inputs, result, run_label="control")
    return [r for r in rows if r["comparison_status"] == "MATERIAL_DIFFERENCE"]


@pytest.fixture(scope="module")
def attributions(material_rows):
    return attribution_table(material_rows)


def test_driver_vocabulary_is_flat_and_non_empty():
    assert len(DRIVER_VOCABULARY) >= 5
    assert len(set(DRIVER_VOCABULARY)) == len(DRIVER_VOCABULARY)


def test_confidence_levels():
    assert set(CONFIDENCE_LEVELS) == {"HIGH", "MEDIUM", "LOW"}


def test_attribution_validates_driver():
    with pytest.raises(ValueError):
        Attribution("m", 2050, "NZS", "d", "not-a-driver", "evidence", "HIGH")


def test_attribution_validates_confidence():
    with pytest.raises(ValueError):
        Attribution("m", 2050, "NZS", "d", "scrap_accounting", "evidence", "MAYBE")


def test_no_attribution_without_evidence():
    with pytest.raises(ValueError):
        Attribution("m", 2050, "NZS", "d", "scrap_accounting", "   ", "HIGH")


def test_every_material_difference_gets_an_attribution_row(material_rows, attributions):
    assert len(material_rows) > 0
    keys = {(r["metric"], r["year"], r["scenario"]) for r in material_rows}
    att_keys = {(a["metric"], a["year"], a["scenario"]) for a in attributions}
    assert keys <= att_keys


def test_attribution_drivers_stay_in_vocabulary(attributions):
    for a in attributions:
        if a["driver"] != "unattributed":
            assert a["driver"] in DRIVER_VOCABULARY
            assert a["confidence"] in CONFIDENCE_LEVELS


def test_every_attribution_carries_evidence(attributions):
    for a in attributions:
        assert a["evidence"] and a["evidence"].strip()


def test_high_confidence_scrap_driver_points_at_counterfactual(attributions):
    """The primary driver of the cornered technology mix is the missing scrap
    cost term, and its evidence is a reproducible counterfactual config, not
    simultaneity."""
    hits = [a for a in attributions
            if a["driver"] == "scrap_accounting" and a["confidence"] == "HIGH"
            and a["metric"] == "technology_share"]
    assert len(hits) > 0
    for h in hits:
        assert "diagnostic_scrap_intensity.yaml" in h["evidence"]


def test_no_causality_from_movement_alone(attributions):
    """Simultaneous movement is never accepted as evidence."""
    for a in attributions:
        assert "correlat" not in a["evidence"].lower()
        assert "simultaneous" not in a["evidence"].lower()
        assert a["driver"] != "unattributed" or a["confidence"] is None


def test_unattributed_placeholder_declares_deferral(attributions):
    for a in attributions:
        if a["driver"] == "unattributed":
            assert a["confidence"] is None
            assert "deferred" in a["evidence"].lower()


def test_prebuilt_attributions_are_consistent():
    for a in MATERIAL_DIFFERENCE_ATTRIBUTIONS:
        assert a.driver in DRIVER_VOCABULARY
        assert a.confidence in CONFIDENCE_LEVELS
        assert a.evidence.strip()