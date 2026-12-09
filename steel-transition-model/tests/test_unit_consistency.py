"""
Targeted unit consistency checks for cross-module coefficient usage.
"""

from steel_model.resources.intensity_loader import IntensityLoader
from steel_model.resources.resource_registry import ResourceRegistry


def _build_registry() -> ResourceRegistry:
    return ResourceRegistry(
        IntensityLoader.load(r"D:\niti\steel-transition-model\configs\resources\steel_intensities.yaml")
    )


def test_h2_route_unit_matches_system_level_combination():
    """55 kg H2/t steel combined with 55 MWh/t H2 must equal 3.025 MWh/t steel."""
    registry = _build_registry()
    hydrogen = registry.get_resource_intensity("H2-DRI-EAF", "hydrogen", 2024, "ALL")
    assert hydrogen is not None
    assert hydrogen.unit == "kg H2/t steel"
    assert hydrogen.value == 55.0
    assert abs(registry.calculate_elec_for_h2_steel("H2-DRI-EAF", 2024, "ALL") - 3.025) < 1e-9


def test_scrap_eaf_route_electricity_derivation_is_dimensionally_consistent():
    """1.4 GJ/t divided by 3.6 GJ/MWh should remain approximately 0.39 MWh/t steel."""
    registry = _build_registry()
    sec = registry.get_energy_sec("Scrap-EAF", 2024, "ALL")
    route_electricity = registry.get_resource_intensity("Scrap-EAF", "electricity_route", 2024, "ALL")
    assert sec is not None and route_electricity is not None
    assert abs((sec.value / 3.6) - route_electricity.value) < 0.02
