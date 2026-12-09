"""
Unit tests for existing asset registry, vintage engine, validator, and loader.
"""

import os
import pytest
from steel_model.assets.asset_loader import AssetLoader
from steel_model.assets.asset_types import CapacityRecord, ProductionRecord, AssetFleet
from steel_model.assets.asset_validator import AssetValidator
from steel_model.assets.registry import AssetRegistry
from steel_model.assets.vintage_engine import VintageEngine
from steel_model.schema.provenance import ProvenanceClass
from steel_model.technology_ids import LEGACY_TECHNOLOGY_ID_ALIASES


@pytest.fixture
def yaml_path():
    """Return path to configs/assets/existing_assets.yaml."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    target_path = os.path.join(base_dir, "configs", "assets", "existing_assets.yaml")
    if not os.path.exists(target_path):
        target_path = r"D:\niti\steel-transition-model\configs\assets\existing_assets.yaml"
    return target_path


@pytest.fixture
def csv_path():
    """Return path to data/processed/existing_assets.csv."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    target_path = os.path.join(base_dir, "data", "processed", "existing_assets.csv")
    if not os.path.exists(target_path):
        target_path = r"D:\niti\steel-transition-model\data\processed\existing_assets.csv"
    return target_path


def test_asset_yaml_exists(yaml_path):
    """Verify existing_assets.yaml exists."""
    assert os.path.exists(yaml_path), f"YAML file missing at '{yaml_path}'"


def test_asset_csv_exists(csv_path):
    """Verify existing_assets.csv exists."""
    assert os.path.exists(csv_path), f"CSV file missing at '{csv_path}'"


def test_load_assets_from_yaml(yaml_path):
    """Verify loading fleet from YAML works and parses both capacity and production records."""
    fleet = AssetLoader.load_from_yaml(yaml_path)
    assert len(fleet.capacity_records) >= 16
    assert len(fleet.production_records) == 4


def test_production_and_capacity_records_are_distinct(yaml_path):
    """Verify production records do NOT populate capacity records."""
    fleet = AssetLoader.load_from_yaml(yaml_path)
    prod_techs = {p.technology for p in fleet.production_records}
    cap_techs = {c.technology for c in fleet.capacity_records}

    assert "BF-BOF" in prod_techs
    assert "BF-BOF" in cap_techs
    assert len(fleet.production_records) != len(fleet.capacity_records)


def test_plf_capacity_derivation_rejected():
    """Verify that deriving capacity from production via 0.80 PLF raises a validation error."""
    with pytest.raises(ValueError, match="unsupported derivation"):
        record = CapacityRecord(
            asset_id="INVALID_DERIVATION_ASSET",
            asset_name="Test Invalid PLF Derivation",
            technology="BF-BOF",
            capacity_mt_per_year=77.0,
            commissioning_year=2020,
            lifetime_years=30.0,
            source="Derived from production",
            provenance=ProvenanceClass.PROJECT_PROPOSAL,
            notes="0.80 PLF derivation from production",
        )
        AssetValidator.validate_capacity_record(record)


def test_production_record_cannot_be_added_as_capacity():
    """Verify production records cannot be passed directly into capacity list."""
    fleet = AssetFleet()
    prod_record = ProductionRecord(
        technology="BF-BOF",
        year=2024,
        production_mt=61.61,
        source="NITI Vol. 4",
        provenance=ProvenanceClass.V4,
    )
    fleet.add_production_record(prod_record)
    assert len(fleet.capacity_records) == 0
    assert len(fleet.production_records) == 1


def test_unique_asset_ids(yaml_path):
    """Verify unique asset IDs in fleet."""
    fleet = AssetLoader.load_from_yaml(yaml_path)
    ids = [r.asset_id for r in fleet.capacity_records]
    assert len(ids) == len(set(ids))


def test_valid_technology_ids(yaml_path):
    """Verify all records map to approved technology IDs."""
    fleet = AssetLoader.load_from_yaml(yaml_path)
    valid_ids = {"BF-BOF", "Coal-DRI-EAF", "Coal-DRI-IF", "NG-DRI-EAF", "H2-DRI-EAF", "Scrap-EAF", "UNKNOWN"}
    for r in fleet.capacity_records:
        assert r.technology in valid_ids


def test_non_negative_capacity(yaml_path):
    """Verify capacity is non-negative."""
    fleet = AssetLoader.load_from_yaml(yaml_path)
    for r in fleet.capacity_records:
        assert r.capacity_mt_per_year >= 0.0


def test_lifetime_consistency():
    """Verify lifetime consistency validation."""
    with pytest.raises(ValueError, match="greater than 0"):
        record = CapacityRecord(
            asset_id="INVALID_LIFETIME",
            asset_name="Test Invalid Lifetime",
            technology="BF-BOF",
            capacity_mt_per_year=10.0,
            commissioning_year=2010,
            lifetime_years=0.0,
            source="Test Source",
            provenance=ProvenanceClass.PROJECT_PROPOSAL,
        )
        AssetValidator.validate_capacity_record(record)


def test_retirement_cannot_precede_commissioning():
    """Verify retirement year cannot be prior to commissioning year."""
    with pytest.raises(ValueError, match="cannot be prior to commissioning_year"):
        record = CapacityRecord(
            asset_id="INVALID_RETIREMENT",
            asset_name="Test Invalid Retirement",
            technology="BF-BOF",
            capacity_mt_per_year=10.0,
            commissioning_year=2020,
            retirement_year=2015,
            lifetime_years=30.0,
            source="Test Source",
            provenance=ProvenanceClass.PROJECT_PROPOSAL,
        )
        AssetValidator.validate_capacity_record(record)


def test_unknown_mapping_requires_explicit_notes():
    """Verify that UNKNOWN technology mapping requires explicit reason in notes."""
    with pytest.raises(ValueError, match="Explicit reason in 'notes' is mandatory"):
        record = CapacityRecord(
            asset_id="UNKNOWN_NO_NOTES",
            asset_name="Test Unknown Asset",
            technology="UNKNOWN",
            capacity_mt_per_year=5.0,
            commissioning_year=2010,
            lifetime_years=20.0,
            source="Test Source",
            provenance=ProvenanceClass.PROJECT_PROPOSAL,
            notes="",
        )
        AssetValidator.validate_capacity_record(record)


def test_surviving_capacity_declines_over_time(yaml_path):
    """Verify surviving capacity monotonically declines over time as assets retire."""
    fleet = AssetLoader.load_from_yaml(yaml_path)
    registry = AssetRegistry(fleet)

    cap_2024 = registry.get_surviving_capacity(2024)
    cap_2030 = registry.get_surviving_capacity(2030)
    cap_2040 = registry.get_surviving_capacity(2040)
    cap_2055 = registry.get_surviving_capacity(2055)

    assert cap_2024 >= cap_2030 >= cap_2040 >= cap_2055


def test_vintage_engine_cumulative_retired(yaml_path):
    """Verify cumulative retired capacity increases over time."""
    fleet = AssetLoader.load_from_yaml(yaml_path)
    ret_2024 = VintageEngine.calculate_retired_capacity_cumulative(fleet, 2024)
    ret_2035 = VintageEngine.calculate_retired_capacity_cumulative(fleet, 2035)
    ret_2055 = VintageEngine.calculate_retired_capacity_cumulative(fleet, 2055)

    assert ret_2024 <= ret_2035 <= ret_2055


def test_installed_capacity_calculation(yaml_path):
    """Verify InstalledCapacity(i,t) equation = ExistingSurviving(i,t) + CumNew(i,t) - RetNew(i,t)."""
    fleet = AssetLoader.load_from_yaml(yaml_path)
    registry = AssetRegistry(fleet)

    tech = "BF-BOF"
    surviving_2030 = registry.get_surviving_capacity(2030, technology=tech)

    inst_cap = registry.calculate_installed_capacity(
        technology=tech,
        year=2030,
        cumulative_new_capacity=10.0,
        retirement_of_new_capacity=0.0,
    )
    assert inst_cap == surviving_2030 + 10.0


def test_negative_new_capacity_raises_error(yaml_path):
    """Verify negative new capacity raises ValueError."""
    fleet = AssetLoader.load_from_yaml(yaml_path)
    registry = AssetRegistry(fleet)

    with pytest.raises(ValueError, match="cumulative_new_capacity cannot be negative"):
        registry.calculate_installed_capacity(
            technology="BF-BOF",
            year=2030,
            cumulative_new_capacity=-5.0,
        )


def test_legacy_asset_aliases_are_mapped_explicitly(yaml_path):
    """Legacy underscore asset IDs must normalize through the explicit alias map."""
    fleet = AssetLoader.load_from_yaml(yaml_path)
    canonical_ids = {record.technology for record in fleet.capacity_records + fleet.production_records}
    assert set(LEGACY_TECHNOLOGY_ID_ALIASES.values()).intersection(canonical_ids)
    assert not canonical_ids.intersection(set(LEGACY_TECHNOLOGY_ID_ALIASES))
