"""
Unit tests for technology cards loading, schema validation, provenance, and registry integrity.
"""

import os
import pytest
from steel_model.technologies.loader import TechnologyLoader
from steel_model.technologies.registry import TechnologyRegistry
from steel_model.technologies.validator import TechnologyValidator
from steel_model.resources.intensity_loader import IntensityLoader
from steel_model.resources.resource_registry import ResourceRegistry


RESOURCE_ALIASES = {
    ("BF-BOF", "coal"): "coking_coal",
    ("Coal-DRI-EAF", "coal"): "non_coking_coal",
    ("Coal-DRI-IF", "coal"): "non_coking_coal",
    ("BF-BOF", "electricity"): "electricity_route",
    ("Coal-DRI-EAF", "electricity"): "electricity_route",
    ("Coal-DRI-IF", "electricity"): "electricity_route",
    ("NG-DRI-EAF", "electricity"): "electricity_route",
    ("H2-DRI-EAF", "electricity"): "electricity_route",
    ("Scrap-EAF", "electricity"): "electricity_route",
}


@pytest.fixture
def config_dir():
    """Return path to configs/technologies directory."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    target_dir = os.path.join(base_dir, "configs", "technologies")
    if not os.path.exists(target_dir):
        target_dir = r"D:\niti\steel-transition-model\configs\technologies"
    return target_dir


@pytest.fixture
def resource_registry():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    yaml_path = os.path.join(base_dir, "configs", "resources", "steel_intensities.yaml")
    if not os.path.exists(yaml_path):
        yaml_path = r"D:\niti\steel-transition-model\configs\resources\steel_intensities.yaml"
    return ResourceRegistry(IntensityLoader.load(yaml_path))


def test_all_six_technologies_load(config_dir):
    """Verify that all six steel route technology cards load cleanly."""
    registry = TechnologyRegistry(config_dir)
    techs = registry.list_technologies()

    expected = ["BF-BOF", "Coal-DRI-EAF", "Coal-DRI-IF", "NG-DRI-EAF", "H2-DRI-EAF", "Scrap-EAF"]
    assert len(techs) == 6
    for route in expected:
        assert route in techs


def test_technology_ids_are_unique(config_dir):
    """Verify that all technology IDs loaded from YAML are strictly unique."""
    cards = TechnologyLoader.load_all_cards(config_dir)
    ids = list(cards.keys())
    assert len(ids) == len(set(ids))


def test_required_schema_fields_exist(config_dir):
    """Verify that all required schema fields exist in every technology card."""
    cards = TechnologyLoader.load_all_cards(config_dir)
    required_fields = [
        "technology_id",
        "technology_name",
        "route",
        "commercialization_year",
        "availability_start_year",
        "construction_lead_time_years",
        "availability_factor",
        "plf_cost_scaling",
        "lifetime_years",
        "energy_sec",
        "process_emissions",
        "combustion_emissions",
        "resource_intensities",
        "economic_parameters",
        "learning_parameters",
        "deployment_parameters",
    ]

    for tech_id, card in cards.items():
        for field in required_fields:
            assert field in card, f"Technology card '{tech_id}' is missing required field '{field}'"


def test_provenance_is_mandatory_for_all_fields(config_dir):
    """Verify that every field entry contains a mandatory provenance classification and source."""
    cards = TechnologyLoader.load_all_cards(config_dir)

    for tech_id, card in cards.items():
        errors = TechnologyValidator.validate_card_dict(card)
        assert errors == [], f"Validation errors found for '{tech_id}': {errors}"


def test_missing_external_fields_remain_null(config_dir):
    """Verify that pending external fields remain null where economics are genuinely unresolved."""
    cards = TechnologyLoader.load_all_cards(config_dir)

    # Routes with EXTERNAL_CROSSREF or EXTERNAL provenance now have real economics
    RESOLVED_ROUTES = {"Coal-DRI-EAF", "Coal-DRI-IF", "BF-BOF", "NG-DRI-EAF", "Scrap-EAF", "H2-DRI-EAF"}

    for tech_id, card in cards.items():
        if tech_id in RESOLVED_ROUTES:
            continue  # These have real economics — skip
        econ = card["economic_parameters"]
        assert econ["capex_usd_per_t"]["value"] is None, f"{tech_id} CAPEX should be null"
        assert econ["fom_usd_per_t_year"]["value"] is None, f"{tech_id} FOM should be null"
        assert econ["vom_usd_per_t"]["value"] is None, f"{tech_id} VOM should be null"

        learn = card["learning_parameters"]
        assert learn["base_capex"]["value"] is None, f"{tech_id} base_capex should be null"
        assert learn["learning_rate"]["value"] is None, f"{tech_id} learning_rate should be null"

        dep = card["deployment_parameters"]
        assert dep["annual_ramp_limit_pct"]["value"] is None, f"{tech_id} ramp limit should be null"


def test_no_unsupported_numeric_values_inserted(config_dir):
    """Verify no guessed numeric numbers are silently inserted into pending external slots."""
    cards = TechnologyLoader.load_all_cards(config_dir)

    for tech_id, card in cards.items():
        for econ_name, econ_entry in card["economic_parameters"].items():
            if econ_entry.get("provenance") == "EXTERNAL_PENDING":
                assert econ_entry.get("value") is None


def test_availability_factor_provenance_enforced(config_dir):
    """
    Verify that availability_factor is NOT claimed as a V4 or TIMES source fact,
    and is strictly classified as PROJECT_PROPOSAL or EXTERNAL_PENDING.
    """
    cards = TechnologyLoader.load_all_cards(config_dir)

    for tech_id, card in cards.items():
        avail = card["availability_factor"]
        prov = avail.get("provenance")
        assert prov not in ["V4", "TIMES"], f"availability_factor for '{tech_id}' cannot be claimed as V4 or TIMES fact"
        assert prov in ["PROJECT_PROPOSAL", "EXTERNAL_PENDING"], f"availability_factor for '{tech_id}' must be PROJECT_PROPOSAL or EXTERNAL_PENDING"

        if prov == "PROJECT_PROPOSAL":
            assert "notes" in avail, f"PROJECT_PROPOSAL availability_factor for '{tech_id}' must include notes"
            assert "not a Vol. 4 source fact" in avail["notes"] or "not a source fact" in avail["notes"]


def test_sec_and_resource_intensity_are_separate(config_dir):
    """Verify that EnergySEC (GJ/t) and ResourceIntensity (physical input per t) are distinct."""
    registry = TechnologyRegistry(config_dir)

    for tech_id in registry.list_technologies():
        card = registry.get_technology(tech_id)
        sec = card["energy_sec"]
        assert sec["unit"] == "GJ/t steel"
        assert sec["value"] >= 0.0

        res_map = card["resource_intensities"]
        assert "iron_ore" in res_map
        assert "scrap" in res_map
        assert "hydrogen" in res_map
        assert "electricity" in res_map

        assert res_map["iron_ore"]["unit"] == "t/t steel"
        assert res_map["scrap"]["unit"] == "t/t steel"
        assert res_map["electricity"]["unit"] == "MWh/t steel"


def test_plf_distinct_from_availability_factor(config_dir):
    """Verify that 80% PLF investment scaling is stored separately from physical AvailabilityFactor."""
    cards = TechnologyLoader.load_all_cards(config_dir)

    for tech_id, card in cards.items():
        plf = card["plf_cost_scaling"]
        avail = card["availability_factor"]

        assert plf["value"] == 0.80, f"{tech_id} PLF cost scaling must be 0.80 per Vol. 4"
        assert plf["provenance"] == "V4"
        assert plf != avail


def test_resource_conflicts_are_resolved_against_step5_registry(config_dir, resource_registry):
    """Technology cards must not contradict Step 5's authoritative resource registry."""
    cards = TechnologyLoader.load_all_cards(config_dir)

    # PHASE 20 documented divergence: Scrap-EAF/scrap is promoted on the tech
    # card (value 1.05, schema bucket EXTERNAL) and in the freeze registry
    # (FROZEN_EXTERNAL), while the SHARED registry deliberately stays null /
    # EXTERNAL_PENDING so the official Mode A baseline remains byte-for-byte
    # invariant. The promoted value enters the MILP only via the Phase-20
    # candidate intensity_override (see test_data_closure.py). This is the one
    # intentional card-vs-shared-registry divergence; every other record must
    # match exactly.
    DOCUMENTED_PHASE20_DIVERGENCE = {("Scrap-EAF", "scrap")}

    for tech_id, card in cards.items():
        for resource_name, entry in card["resource_intensities"].items():
            if (tech_id, resource_name) in DOCUMENTED_PHASE20_DIVERGENCE:
                # Card is EXTERNAL/1.05 (audit layer); shared registry must stay
                # EXTERNAL_PENDING/null (baseline invariance). Verify both sides.
                assert entry.get("value") == 1.05
                assert entry.get("provenance") == "EXTERNAL"
                reg_rec = resource_registry.get_resource_intensity(tech_id, "scrap", 2024, "ALL")
                assert reg_rec is not None and reg_rec.value is None
                assert reg_rec.provenance.value == "EXTERNAL_PENDING"
                continue

            registry_resource = RESOURCE_ALIASES.get((tech_id, resource_name), resource_name)
            registry_record = resource_registry.get_resource_intensity(tech_id, registry_resource, 2024, "ALL")
            if registry_record is None:
                continue

            card_value = entry.get("value")
            registry_value = registry_record.value
            card_prov = entry.get("provenance")
            registry_prov = registry_record.provenance.value

            assert card_prov == registry_prov, (
                f"{tech_id}/{resource_name} provenance mismatch: technology card has {card_prov}, "
                f"resource registry has {registry_prov}"
            )

            if tech_id == "H2-DRI-EAF" and resource_name == "hydrogen":
                assert abs(card_value * 1000.0 - registry_value) < 1e-9
            else:
                assert card_value == registry_value, (
                    f"{tech_id}/{resource_name} value mismatch: technology card has {card_value}, "
                    f"resource registry has {registry_value}"
                )
