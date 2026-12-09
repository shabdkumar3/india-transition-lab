"""
Unit tests for Step 5: Resource / Intensity Engine.

Validates:
  - All six technologies represented in SEC records
  - All resources have explicit units
  - No duplicate coefficient records
  - Provenance mandatory
  - SEC separated from resource intensity
  - H2 intensity cannot be confused with electrolysis electricity
  - No negative physical intensities
  - No unsupported V4 claims without source reference
  - No unsupported time trajectories
  - Unit consistency per resource
  - Technology/resource compatibility
  - H2 system-level combination produces correct value
  - electricity_h2 must not appear as route-level record
  - Null values are acceptable for EXTERNAL_PENDING/UNKNOWN
"""

import os
import pytest
from steel_model.resources.intensity_loader import IntensityLoader
from steel_model.resources.resource_types import (
    ResourceIntensityRecord,
    EnergySECRecord,
    H2ElectrolysisRecord,
    EmissionsRecord,
    APPROVED_TECHNOLOGY_IDS,
)
from steel_model.resources.intensity_validator import IntensityValidator
from steel_model.resources.resource_registry import ResourceRegistry
from steel_model.schema.provenance import ProvenanceClass


YAML_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "configs", "resources", "steel_intensities.yaml"
)
if not os.path.exists(YAML_PATH):
    YAML_PATH = r"D:\niti\steel-transition-model\configs\resources\steel_intensities.yaml"


@pytest.fixture(scope="module")
def dataset():
    return IntensityLoader.load(YAML_PATH)


@pytest.fixture(scope="module")
def registry(dataset):
    return ResourceRegistry(dataset)


# ──────────────────────────────────────────────────────────────────────────────
# 1. YAML loading
# ──────────────────────────────────────────────────────────────────────────────

def test_yaml_exists():
    assert os.path.exists(YAML_PATH), f"steel_intensities.yaml missing at {YAML_PATH}"


def test_dataset_loads_successfully(dataset):
    assert dataset is not None
    assert len(dataset.energy_sec) > 0
    assert len(dataset.resource_intensities) > 0
    assert dataset.h2_electrolysis is not None
    assert len(dataset.emissions) > 0


# ──────────────────────────────────────────────────────────────────────────────
# 2. All six technologies represented in SEC
# ──────────────────────────────────────────────────────────────────────────────

def test_all_six_technologies_have_sec(dataset):
    """All six approved technologies must have an EnergySEC record."""
    present = {r.technology_id for r in dataset.energy_sec}
    missing = APPROVED_TECHNOLOGY_IDS - present
    assert not missing, f"Missing EnergySEC for: {sorted(missing)}"


def test_all_six_technologies_have_emissions(dataset):
    """All six approved technologies must have emissions records."""
    present = {r.technology_id for r in dataset.emissions}
    missing = APPROVED_TECHNOLOGY_IDS - present
    assert not missing, f"Missing emissions records for: {sorted(missing)}"


# ──────────────────────────────────────────────────────────────────────────────
# 3. SEC separated from resource intensity
# ──────────────────────────────────────────────────────────────────────────────

def test_sec_not_mixed_into_intensities(dataset):
    """SEC records and ResourceIntensity records must be in separate lists."""
    sec_tech_ids = {r.technology_id for r in dataset.energy_sec}
    intensity_tech_ids = {r.technology_id for r in dataset.resource_intensities}
    # Both may share technology IDs, but records must not be the same type
    for r in dataset.resource_intensities:
        assert isinstance(r, ResourceIntensityRecord)
    for s in dataset.energy_sec:
        assert isinstance(s, EnergySECRecord)


def test_sec_unit_is_gj_per_t(dataset):
    """All SEC records must use GJ/t steel."""
    for r in dataset.energy_sec:
        assert r.unit == "GJ/t steel", (
            f"{r.technology_id} SEC unit is '{r.unit}', must be 'GJ/t steel'"
        )


# ──────────────────────────────────────────────────────────────────────────────
# 4. H2 electrolysis separation
# ──────────────────────────────────────────────────────────────────────────────

def test_h2_electrolysis_record_exists(dataset):
    """H2 electrolysis system-level record must exist."""
    assert dataset.h2_electrolysis is not None
    assert dataset.h2_electrolysis.value == 55.0
    assert dataset.h2_electrolysis.unit == "MWh/t H2"
    assert dataset.h2_electrolysis.provenance == ProvenanceClass.V4


def test_electricity_h2_not_in_route_records(dataset):
    """electricity_h2 must not appear as a route-level ResourceIntensityRecord."""
    for r in dataset.resource_intensities:
        assert r.resource_id != "electricity_h2", (
            f"Found electricity_h2 as route-level record in {r.technology_id}. "
            "Electrolysis electricity is system-level only."
        )


def test_h2_intensity_separate_from_electrolysis(dataset):
    """H2 route intensity (kg/t steel) and electrolysis electricity (MWh/t H2) must be distinct types."""
    h2_route = [r for r in dataset.resource_intensities if r.resource_id == "hydrogen"]
    for r in h2_route:
        assert "MWh" not in r.unit, (
            f"H2 route intensity for {r.technology_id} uses MWh unit — "
            "this looks like electrolysis electricity is embedded in the route record."
        )
        assert "kg" in r.unit or "t/" in r.unit, (
            f"H2 route intensity for {r.technology_id} should be in kg or t per t steel, got '{r.unit}'"
        )


def test_h2_system_level_calculation(registry):
    """ElecForH2Steel(t) = H2Intensity × 55 MWh/t H2 must compute correctly."""
    elec_for_h2 = registry.calculate_elec_for_h2_steel("H2-DRI-EAF", 2024, "ALL")
    # 55 kg H2/t steel × 55 MWh/t H2 / 1000 = 3.025 MWh/t steel
    assert elec_for_h2 is not None
    assert abs(elec_for_h2 - 3.025) < 0.01, f"Expected ~3.025 MWh/t, got {elec_for_h2}"


def test_h2_elec_not_added_to_route_electricity(registry):
    """electricity_route for H2-DRI-EAF must NOT include electrolysis electricity."""
    route_elec = registry.get_intensity_value("H2-DRI-EAF", "electricity_route", 2024, "ALL")
    system_elec = registry.calculate_elec_for_h2_steel("H2-DRI-EAF", 2024, "ALL")

    assert route_elec is not None
    assert system_elec is not None
    # Route electricity should be much smaller than system level (0.6 vs 3.025)
    assert route_elec < system_elec, (
        f"route electricity ({route_elec}) should be less than system H2 electricity ({system_elec}). "
        "If route_elec >= system_elec, electrolysis electricity may be double-counted."
    )


# ──────────────────────────────────────────────────────────────────────────────
# 5. No negative physical intensities
# ──────────────────────────────────────────────────────────────────────────────

def test_no_negative_resource_intensities(dataset):
    """Physical resource intensities must be >= 0 (None is acceptable for pending values)."""
    for r in dataset.resource_intensities:
        if r.value is not None:
            assert r.value >= 0.0, (
                f"Negative intensity: {r.technology_id}/{r.resource_id} = {r.value}"
            )


def test_no_negative_sec(dataset):
    """SEC values must be >= 0."""
    for r in dataset.energy_sec:
        if r.value is not None:
            assert r.value >= 0.0, f"Negative SEC: {r.technology_id} = {r.value}"


def test_no_negative_emissions(dataset):
    """Emission intensities must be >= 0."""
    for r in dataset.emissions:
        if r.value is not None:
            assert r.value >= 0.0, (
                f"Negative emission: {r.technology_id}/{r.emission_type} = {r.value}"
            )


# ──────────────────────────────────────────────────────────────────────────────
# 6. Provenance mandatory
# ──────────────────────────────────────────────────────────────────────────────

def test_provenance_mandatory_on_all_records(dataset):
    """Every record must have a provenance classification."""
    for r in dataset.resource_intensities:
        assert r.provenance is not None, f"Missing provenance: {r.technology_id}/{r.resource_id}"
    for s in dataset.energy_sec:
        assert s.provenance is not None, f"Missing provenance: {s.technology_id} SEC"
    for e in dataset.emissions:
        assert e.provenance is not None, f"Missing provenance: {e.technology_id}/{e.emission_type}"


# ──────────────────────────────────────────────────────────────────────────────
# 7. No duplicate records
# ──────────────────────────────────────────────────────────────────────────────

def test_no_duplicate_intensity_records(dataset):
    """(technology_id, resource_id, year_start, scenario) must be unique."""
    keys = [
        (r.technology_id, r.resource_id, r.year_start, r.scenario)
        for r in dataset.resource_intensities
    ]
    assert len(keys) == len(set(keys)), "Duplicate ResourceIntensityRecord found."


def test_no_duplicate_sec_records(dataset):
    """(technology_id, year_start, scenario) must be unique for SEC."""
    keys = [(r.technology_id, r.year_start, r.scenario) for r in dataset.energy_sec]
    assert len(keys) == len(set(keys)), "Duplicate EnergySECRecord found."


def test_no_duplicate_emissions_records(dataset):
    """(technology_id, emission_type, year_start, scenario) must be unique."""
    keys = [
        (r.technology_id, r.emission_type, r.year_start, r.scenario)
        for r in dataset.emissions
    ]
    assert len(keys) == len(set(keys)), "Duplicate EmissionsRecord found."


# ──────────────────────────────────────────────────────────────────────────────
# 8. No unsupported V4 claims
# ──────────────────────────────────────────────────────────────────────────────

def test_v4_records_reference_vol4(dataset):
    """All [V4] resource intensity records must reference Vol. 4 in source."""
    for r in dataset.resource_intensities:
        if r.provenance == ProvenanceClass.V4:
            assert "Vol. 4" in r.source or "Sectoral Insights: Industry" in r.source, (
                f"[V4] record {r.technology_id}/{r.resource_id} does not reference Vol. 4: '{r.source}'"
            )


def test_derived_records_have_formula(dataset):
    """All [DERIVED] records must have a derivation_formula."""
    for r in dataset.resource_intensities:
        if r.provenance == ProvenanceClass.DERIVED:
            assert r.derivation_formula, (
                f"[DERIVED] record {r.technology_id}/{r.resource_id} is missing derivation_formula."
            )
    for s in dataset.energy_sec:
        if s.provenance == ProvenanceClass.DERIVED:
            assert s.derivation_formula, (
                f"[DERIVED] SEC {s.technology_id} is missing derivation_formula."
            )


# ──────────────────────────────────────────────────────────────────────────────
# 9. Unit consistency per resource
# ──────────────────────────────────────────────────────────────────────────────

def test_unit_consistency_per_resource(dataset):
    """The same resource_id must use the same unit across all technologies."""
    resource_units: dict = {}
    for r in dataset.resource_intensities:
        if r.resource_id not in resource_units:
            resource_units[r.resource_id] = r.unit
        else:
            assert resource_units[r.resource_id] == r.unit, (
                f"Unit mismatch for resource '{r.resource_id}': "
                f"'{resource_units[r.resource_id]}' vs '{r.unit}' in {r.technology_id}"
            )


# ──────────────────────────────────────────────────────────────────────────────
# 10. Technology/resource compatibility
# ──────────────────────────────────────────────────────────────────────────────

def test_bfbof_has_no_hydrogen_input(dataset):
    """BF-BOF must not have a hydrogen resource intensity record (it uses coal/coke)."""
    for r in dataset.resource_intensities:
        if r.technology_id == "BF-BOF" and r.resource_id == "hydrogen":
            assert r.value == 0.0 or r.value is None, (
                "BF-BOF should have zero or null hydrogen intensity."
            )


def test_h2_dri_eaf_has_no_coal(dataset):
    """H2-DRI-EAF must not have coking_coal or non_coking_coal resource intensity."""
    for r in dataset.resource_intensities:
        if r.technology_id == "H2-DRI-EAF":
            assert r.resource_id not in {"coking_coal", "non_coking_coal"}, (
                f"H2-DRI-EAF should not have coal intensity record: {r.resource_id}"
            )


def test_scrap_eaf_has_no_iron_ore(dataset):
    """Scrap-EAF must not have an iron_ore intensity (it's a scrap-only route)."""
    for r in dataset.resource_intensities:
        if r.technology_id == "Scrap-EAF" and r.resource_id == "iron_ore":
            pytest.fail(f"Scrap-EAF should not have iron_ore intensity record.")


def test_null_values_acceptable_for_pending(dataset):
    """Null values are acceptable when provenance is EXTERNAL_PENDING or UNKNOWN."""
    for r in dataset.resource_intensities:
        if r.value is None:
            assert r.provenance in {
                ProvenanceClass.EXTERNAL_PENDING,
                ProvenanceClass.UNKNOWN,
            }, (
                f"Null value for {r.technology_id}/{r.resource_id} "
                f"but provenance is '{r.provenance}' — must be EXTERNAL_PENDING or UNKNOWN."
            )


# ──────────────────────────────────────────────────────────────────────────────
# 11. No unsupported time trajectories
# ──────────────────────────────────────────────────────────────────────────────

def test_no_artificial_time_trajectories(dataset):
    """No record should have multiple year entries that create an unsupported trajectory."""
    for tech in APPROVED_TECHNOLOGY_IDS:
        tech_sec = [r for r in dataset.energy_sec if r.technology_id == tech]
        # Only one time-invariant record is allowed per (tech, scenario) unless explicitly justified
        if len(tech_sec) > 1:
            for r in tech_sec:
                assert r.year_end is not None, (
                    f"Multiple EnergySEC records for {tech} without defined year_end "
                    "creates an ambiguous time trajectory."
                )


# ──────────────────────────────────────────────────────────────────────────────
# 12. Registry query tests
# ──────────────────────────────────────────────────────────────────────────────

def test_registry_returns_sec_for_all_routes(registry):
    """Registry must return SEC for all six technologies."""
    for tech in APPROVED_TECHNOLOGY_IDS:
        sec = registry.get_energy_sec(tech, 2024, "ALL")
        assert sec is not None, f"Registry returned None for SEC of {tech}"


def test_registry_bfbof_sec_value(registry):
    """BF-BOF SEC must be 27.3 GJ/t steel [V4]."""
    sec = registry.get_energy_sec("BF-BOF", 2024, "ALL")
    assert sec is not None
    assert sec.value == 27.30
    assert sec.provenance == ProvenanceClass.V4


def test_registry_scrap_eaf_sec_value(registry):
    """Scrap-EAF SEC must be 1.4 GJ/t steel [V4]."""
    sec = registry.get_energy_sec("Scrap-EAF", 2024, "ALL")
    assert sec is not None
    assert sec.value == 1.40
    assert sec.provenance == ProvenanceClass.V4


def test_registry_h2_intensity_on_h2_route(registry):
    """H2-DRI-EAF must have hydrogen route intensity of 55 kg H2/t steel [V4]."""
    rec = registry.get_resource_intensity("H2-DRI-EAF", "hydrogen", 2024, "ALL")
    assert rec is not None
    assert rec.value == 55.0
    assert rec.unit == "kg H2/t steel"
    assert rec.provenance == ProvenanceClass.V4


def test_registry_coal_intensity_null_for_bfbof(registry):
    """BF-BOF coking coal intensity must be null (EXTERNAL_PENDING — reclassified in Step 5 audit)."""
    rec = registry.get_resource_intensity("BF-BOF", "coking_coal", 2024, "ALL")
    assert rec is not None
    assert rec.value is None
    assert rec.provenance == ProvenanceClass.EXTERNAL_PENDING


def test_registry_null_intensity_acceptable(registry):
    """Registry must return None value for EXTERNAL_PENDING records without error."""
    val = registry.get_intensity_value("Scrap-EAF", "scrap", 2024, "ALL")
    # Scrap-EAF scrap intensity is reclassified to EXTERNAL_PENDING (null value)
    assert val is None  # Acceptable — pending authoritative source


def test_coverage_summary_complete(registry):
    """Coverage summary must include all six technologies."""
    summary = registry.get_coverage_summary()
    assert len(summary) == 6
    for tech in APPROVED_TECHNOLOGY_IDS:
        assert tech in summary
