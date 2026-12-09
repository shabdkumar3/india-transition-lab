"""
Step 13 remediation — Task 1: provenance gating policy.

The gate (steel_model.schema.provenance_policy) must:
  - let V4/TIMES/DERIVED/EXTERNAL values through untouched;
  - allow PROJECT_PROPOSAL only when explicitly enabled;
  - REFUSE EXTERNAL_PENDING/UNKNOWN unless an explicit allowance / override
    is present — NEVER a silent conversion to zero;
  - keep the baseline config loadable AND invariant (objective unchanged).
"""

import os
import yaml
import pytest

from steel_model.optimization.model import load_baseline_inputs, BaselineMILP
from steel_model.schema.provenance_policy import (
    IntensityGateDecision,
    ProvenanceGateError,
    classify_provenance,
    resolve_intensity,
)

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASELINE_CONFIG = os.path.join(PROJECT_ROOT, "configs", "optimization", "baseline.yaml")
INTENSITIES_PATH = os.path.join(
    PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml"
)
FROZEN_BASELINE_OBJECTIVE = 1726583.3837816007


# ----------------------------------------------------------------------
# Policy unit behaviour
# ----------------------------------------------------------------------

def test_classify_provenance_buckets():
    assert classify_provenance("V4") == "optimization-eligible"
    assert classify_provenance("DERIVED") == "optimization-eligible"
    assert classify_provenance("EXTERNAL") == "optimization-eligible"
    assert classify_provenance("PROJECT_PROPOSAL") == "conditional"
    assert classify_provenance("EXTERNAL_PENDING") == "not-optimization-eligible"
    assert classify_provenance("UNKNOWN") == "not-optimization-eligible"
    with pytest.raises(ValueError):
        classify_provenance("BOGUS")


def test_eligible_provenance_passes_untouched():
    dec = resolve_intensity(
        route="BF-BOF",
        resource="scrap",
        value=0.15,
        provenance="V4",
        allowances=set(),
        overrides={},
        allow_proposal=False,
    )
    assert dec.status == "eligible"
    assert dec.coefficient_value == 0.15
    assert dec.provenance == "V4"


def test_proposal_requires_explicit_enablement():
    with pytest.raises(ProvenanceGateError):
        resolve_intensity(
            route="R", resource="res", value=1.0, provenance="PROJECT_PROPOSAL",
            allowances=set(), overrides={}, allow_proposal=False,
        )
    dec = resolve_intensity(
        route="R", resource="res", value=1.0, provenance="PROJECT_PROPOSAL",
        allowances=set(), overrides={}, allow_proposal=True,
    )
    assert dec.status == "proposal_allowed"
    assert dec.coefficient_value == 1.0


def test_pending_refused_without_allowance():
    with pytest.raises(ProvenanceGateError):
        resolve_intensity(
            route="Scrap-EAF", resource="scrap", value=None,
            provenance="EXTERNAL_PENDING",
            allowances=set(), overrides={}, allow_proposal=False,
        )


def test_pending_allowed_with_explicit_allowance():
    dec = resolve_intensity(
        route="Scrap-EAF", resource="scrap", value=None,
        provenance="EXTERNAL_PENDING",
        allowances={"Scrap-EAF/scrap"}, overrides={}, allow_proposal=False,
    )
    assert dec.status == "pending_allowance"
    assert dec.coefficient_value is None  # retained as-is (-> 0), never a fabricated number


def test_value_override_bypasses_gate():
    dec = resolve_intensity(
        route="Scrap-EAF", resource="scrap", value=None,
        provenance="EXTERNAL_PENDING",
        allowances=set(),
        overrides={"Scrap-EAF/scrap": {"value": 1.08, "provenance": "EXPLICIT_DIAGNOSTIC_OVERRIDE"}},
        allow_proposal=False,
    )
    assert dec.status == "value_override"
    assert dec.coefficient_value == 1.08
    assert dec.override_provenance == "EXPLICIT_DIAGNOSTIC_OVERRIDE"


# ----------------------------------------------------------------------
# Loader enforcement
# ----------------------------------------------------------------------

def _load_modified(config_path, mutate):
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    mutate(cfg)
    return cfg


def test_baseline_loads_through_gate_and_is_invariant(tmp_path):
    inputs = load_baseline_inputs(BASELINE_CONFIG, INTENSITIES_PATH)
    assert inputs.provenance_gating["policy"] == "strict"
    # Iron ore allowances: all 5 routes that need iron ore as input
    assert set(inputs.provenance_gating["pending_intensity_allowances"]) == {
        "BF-BOF/iron_ore",
        "Coal-DRI-EAF/iron_ore",
        "Coal-DRI-IF/iron_ore",
        "NG-DRI-EAF/iron_ore",
        "H2-DRI-EAF/iron_ore",
    }
    # Iron ore pending allowances resolve as pending_allowance (not silent zero)
    assert inputs.intensity_status[("BF-BOF", "iron_ore")]["status"] == "pending_allowance"
    assert inputs.intensity_status[("NG-DRI-EAF", "iron_ore")]["status"] == "pending_allowance"
    # Scrap-EAF/scrap and BF-BOF/coking_coal are now resolved via intensity_overrides
    assert inputs.intensity_status[("Scrap-EAF", "scrap")]["status"] == "value_override"
    assert inputs.intensity_status[("BF-BOF", "coking_coal")]["status"] == "value_override"
    # Gate must not change coefficients: objective invariance preserved.
    res = BaselineMILP(inputs).solve()
    assert res.status == 0
    assert res.objective_value == pytest.approx(FROZEN_BASELINE_OBJECTIVE, rel=1e-9)


def test_removing_allowance_fails_loudly(tmp_path):
    # Remove an iron-ore allowance that IS in the list — loader must fail loudly
    cfg = _load_modified(
        BASELINE_CONFIG,
        lambda c: c["provenance_gating"]["pending_intensity_allowances"].remove(
            "BF-BOF/iron_ore"
        ),
    )
    test_cfg = tmp_path / "no_ironore_allowance.yaml"
    with open(test_cfg, "w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f)
    with pytest.raises(ValueError, match="BF-BOF/iron_ore"):
        load_baseline_inputs(str(test_cfg), INTENSITIES_PATH)


def test_no_silent_zero_for_pending():
    """Pending iron-ore values are retained as working values (not None).
    Overridden values (Scrap-EAF/scrap, BF-BOF/coking_coal) now carry
    explicitly declared non-null coefficients via intensity_overrides.
    Neither is a silent zero — all are provenance-visible decisions.
    """
    inputs = load_baseline_inputs(BASELINE_CONFIG, INTENSITIES_PATH)
    # Iron-ore intensities are EXTERNAL_PENDING but retained as working values via allowance
    assert inputs.resource_intensity[("BF-BOF", "iron_ore")] is not None
    # Scrap intensity is now explicitly overridden to 1.08 (not None, not a fabricated zero)
    assert inputs.resource_intensity[("Scrap-EAF", "scrap")] == pytest.approx(1.08)
    # BF-BOF coking coal is now explicitly overridden to 0.89 (not None, not fabricated zero)
    assert inputs.resource_intensity[("BF-BOF", "coking_coal")] == pytest.approx(0.89)
    # All status entries are explicit — no entry is "unknown" or unrecorded
    assert inputs.intensity_status[("Scrap-EAF", "scrap")]["status"] == "value_override"
    assert inputs.intensity_status[("BF-BOF", "coking_coal")]["status"] == "value_override"