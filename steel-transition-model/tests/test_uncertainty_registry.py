"""
Tests for the uncertainty registry.
"""

from __future__ import annotations

import os
from pydantic import ValidationError
import pytest

from steel_model.uncertainty import UncertaintyRegistry, UncertaintyParameter

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY_PATH = os.path.join(
    PROJECT_ROOT, "configs", "optimization", "uncertainty_registry.yaml"
)


def test_registry_loads_parameters():
    """Verify that registry successfully parses uncertainty_registry.yaml."""
    registry = UncertaintyRegistry(REGISTRY_PATH)
    params = registry.list_parameters()
    assert len(params) > 0

    # Verify specific parameter exists and has correct metadata
    dr = registry.get_parameter("discount_rate")
    assert dr is not None
    assert dr.base_value == 0.08
    assert dr.lower_bound == 0.05
    assert dr.upper_bound == 0.12
    assert dr.unit == "fraction"
    assert dr.provenance == "PROJECT_PROPOSAL"
    assert dr.source == "IEA-ISTR-2020"


def test_invalid_bounds_rejected():
    """Verify that lower_bound > upper_bound raises ValidationError."""
    with pytest.raises(ValidationError):
        UncertaintyParameter(
            parameter_id="test_param",
            base_value=1.0,
            lower_bound=2.0,
            upper_bound=1.0,
            unit="fraction",
            provenance="PROPOSAL",
            uncertainty_basis="testing",
            source="test",
        )


def test_b_elec_retains_deferred_provenance():
    """Verify that b_elec learning exponent has deferred provenance."""
    registry = UncertaintyRegistry(REGISTRY_PATH)
    b_elec = registry.get_parameter("b_elec")
    assert b_elec is not None
    assert b_elec.provenance == "DEFERRED"
    assert b_elec.base_value is None
    assert b_elec.lower_bound is None
    assert b_elec.upper_bound is None
