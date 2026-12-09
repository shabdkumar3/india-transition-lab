"""
Unit tests for data provenance, technology card, and model configuration schemas.
"""

import pytest
from pydantic import ValidationError

from steel_model.schema.provenance import ProvenanceClass, ProvenanceRecord
from steel_model.schema.technology import TechnologyCard
from steel_model.schema.config import ModelConfig, ModelMode, ScenarioConfig


def test_provenance_record_valid_v4():
    """Verify that a valid V4 provenance record passes validation."""
    record = ProvenanceRecord(
        parameter_name="electrolysis_intensity",
        value=55.0,
        unit="MWh/t H2",
        provenance=ProvenanceClass.V4,
        source="NITI Aayog Sectoral Insights: Industry Vol. 4",
        page_or_section="Page 104"
    )
    assert record.provenance == ProvenanceClass.V4
    assert record.value == 55.0


def test_provenance_record_invalid_v4_source():
    """Verify that V4 provenance record without Vol. 4 in source fails validation."""
    with pytest.raises(ValidationError):
        ProvenanceRecord(
            parameter_name="electrolysis_intensity",
            value=55.0,
            unit="MWh/t H2",
            provenance=ProvenanceClass.V4,
            source="Random Blog Post",
        )


def test_provenance_record_derived_requires_formula():
    """Verify that DERIVED provenance record requires a derivation formula."""
    with pytest.raises(ValidationError):
        ProvenanceRecord(
            parameter_name="derived_sec",
            value=26.2,
            unit="GJ/t",
            provenance=ProvenanceClass.DERIVED,
            source="Derived from Figure 2.8",
        )


def test_technology_card_valid():
    """Verify creation of a valid technology card."""
    card = TechnologyCard(
        route_id="H2-DRI-EAF",
        route_name="Hydrogen Direct Reduced Iron - Electric Arc Furnace",
        energy_sec_gj_per_t=12.8,
        resource_intensities={
            "iron_ore": 1.4,
            "scrap": 0.15,
            "hydrogen": 0.05,
            "electricity": 0.6,
        },
        process_emission_factor_tco2_per_t=0.0,
        combustion_emission_factor_tco2_per_t=0.05,
        lifetime_years=30,
        availability_factor=0.90,
        plf_cost_scaling=0.80,
    )
    assert card.route_id == "H2-DRI-EAF"
    assert card.resource_intensities["hydrogen"] == 0.05


def test_technology_card_missing_resource_key():
    """Verify that missing required resource intensity keys trigger a ValidationError."""
    with pytest.raises(ValidationError):
        TechnologyCard(
            route_id="Incomplete-Route",
            route_name="Incomplete Route",
            energy_sec_gj_per_t=10.0,
            resource_intensities={
                "iron_ore": 1.4,
                # missing scrap, hydrogen, electricity
            },
            process_emission_factor_tco2_per_t=0.0,
            combustion_emission_factor_tco2_per_t=0.1,
            lifetime_years=25,
        )


def test_model_config_defaults():
    """Verify default values in scenario and model config."""
    scenario = ScenarioConfig(scenario_name="CPS")
    config = ModelConfig(mode=ModelMode.MODE_A, scenario=scenario)

    assert config.mode == ModelMode.MODE_A
    assert config.scenario.discount_rate == 0.08
    assert len(config.technology_routes) == 6


def test_mode_a_blocks_mode_b_features():
    """Mode A must not enable dynamic scrap or endogenous learning."""
    with pytest.raises(ValidationError):
        ModelConfig(
            mode=ModelMode.MODE_A,
            scenario=ScenarioConfig(
                scenario_name="CPS",
                use_dynamic_scrap=True,
            ),
        )
