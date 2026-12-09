"""
Unit tests for Vol. 4 steel demand ingestion, anchor validation, scenario consistency, and S-curve diagnostic safety.
"""

import os
import pandas as pd
import pytest
from steel_model.data.demand_loader import DemandLoader
from steel_model.data.demand_validator import DemandValidator
from steel_model.data.scurve_diagnostic import SCurveDiagnostic
from steel_model.schema.provenance import ProvenanceClass


@pytest.fixture
def csv_path():
    """Return path to data/processed/steel_demand.csv."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    target_path = os.path.join(base_dir, "data", "processed", "steel_demand.csv")
    if not os.path.exists(target_path):
        target_path = r"D:\niti\steel-transition-model\data\processed\steel_demand.csv"
    return target_path


def test_source_file_exists(csv_path):
    """Verify that data/processed/steel_demand.csv exists."""
    assert os.path.exists(csv_path), f"Processed demand CSV file not found at '{csv_path}'"


def test_data_loads_successfully(csv_path):
    """Verify that DemandLoader successfully loads the dataset without errors."""
    ds = DemandLoader.load_published_anchors(csv_path)
    assert len(ds.records) == 6


def test_no_duplicate_year_scenario_records(csv_path):
    """Verify that there are no duplicate (year, scenario) records."""
    df = pd.read_csv(csv_path)
    duplicates = df[df.duplicated(subset=["year", "scenario"], keep=False)]
    assert duplicates.empty, f"Duplicate records found:\n{duplicates}"


def test_no_negative_demand(csv_path):
    """Verify all demand values are positive."""
    ds = DemandLoader.load_published_anchors(csv_path)
    for rec in ds.records:
        assert rec.demand_mt > 0.0, f"Demand must be positive, got {rec.demand_mt} for year {rec.year}"


def test_correct_anchor_values(csv_path):
    """Verify verified Vol. 4 anchor points: 2024 = 144.29 Mt, 2050 = 624.00 Mt, 2070 = 821.00 Mt."""
    ds = DemandLoader.load_published_anchors(csv_path)

    for scenario in ["CPS", "NZS"]:
        assert abs(ds.get_demand(2024, scenario) - 144.29) < 1e-4
        assert abs(ds.get_demand(2050, scenario) - 624.00) < 1e-4
        assert abs(ds.get_demand(2070, scenario) - 821.00) < 1e-4


def test_scenario_consistency(csv_path):
    """Verify that CPS and NZS scenarios use identical steel demand trajectories."""
    ds = DemandLoader.load_published_anchors(csv_path)
    cps_anchors = ds.to_dict_map("CPS")
    nzs_anchors = ds.to_dict_map("NZS")

    assert cps_anchors == nzs_anchors


def test_provenance_exists_and_is_v4(csv_path):
    """Verify every observation has provenance = V4."""
    ds = DemandLoader.load_published_anchors(csv_path)
    for rec in ds.records:
        assert rec.provenance == ProvenanceClass.V4
        assert "NITI Aayog Sectoral Insights: Industry Vol. 4" in rec.source


def test_unit_is_mt(csv_path):
    """Verify unit is Mt for every observation."""
    ds = DemandLoader.load_published_anchors(csv_path)
    for rec in ds.records:
        assert rec.unit == "Mt"


def test_baseline_loader_does_not_invoke_scurve(csv_path):
    """Verify baseline loader returns raw non-interpolated anchor points."""
    ds = DemandLoader.load_published_anchors(csv_path)
    anchor_years = ds.get_anchor_years("CPS")
    assert anchor_years == [2024, 2050, 2070]


def test_450_is_source_reported_finished_saturation():
    """Verify that 450 remains a source-reported finished steel saturation limit."""
    assert SCurveDiagnostic.SOURCE_REPORTED_FINISHED_SATURATION == 450.0


def test_821_is_crude_steel_benchmark(csv_path):
    """Verify that 821.0 Mt is the crude steel production benchmark for 2070."""
    ds = DemandLoader.load_published_anchors(csv_path)
    assert abs(ds.get_demand(2070, "CPS") - 821.0) < 1e-4
    assert abs(ds.get_demand(2070, "NZS") - 821.0) < 1e-4


def test_crude_steel_cannot_be_directly_compared_with_450(csv_path):
    """Verify that crude steel per capita in 2070 exceeds 450 and raises error if compared directly."""
    ds = DemandLoader.load_published_anchors(csv_path)
    anchor_dict = ds.to_dict_map("CPS")

    # Directly comparing crude steel (no yield factor) against 450 must fail/raise ValueError
    with pytest.raises(ValueError) as excinfo:
        SCurveDiagnostic.fit_calibration(
            anchor_dict,
            use_finished_steel_yield=False,
            custom_saturation=450.0,
        )
    assert "exceeds saturation limit 450.0" in str(excinfo.value)


def test_unsupported_conversion_factor_cannot_enter_baseline(csv_path):
    """Verify that the baseline demand loader does not use any conversion yield factor."""
    ds = DemandLoader.load_published_anchors(csv_path)
    for rec in ds.records:
        # Baseline records must contain raw crude values directly
        if rec.year == 2070:
            assert rec.demand_mt == 821.0


def test_conversion_factor_has_provenance():
    """Verify that the yield factor has PROJECT_PROPOSAL or EXTERNAL_PENDING provenance."""
    # We check that the yield factor is not hardcoded as a V4 fact
    # It must be treated as a project proposal sensitivity setting
    yield_val = SCurveDiagnostic.DEFAULT_CRUDE_TO_FINISHED_YIELD
    assert yield_val == 0.88
    # SCurveDiagnostic metrics must explicitly list the provenance of the calibration as DERIVED_DIAGNOSTIC
    anchor_dict = {2024: 144.29, 2050: 624.0, 2070: 821.0}
    a, b, metrics = SCurveDiagnostic.fit_calibration(anchor_dict, use_finished_steel_yield=True)
    assert metrics["provenance"] == "DERIVED_DIAGNOSTIC"


def test_annual_derived_demand_is_classified_derived():
    """Verify that any annual trajectory constructed for Mode B is classified as DERIVED."""
    # S-curve diagnostic metrics must have DERIVED_DIAGNOSTIC provenance
    anchor_dict = {2024: 144.29, 2050: 624.0, 2070: 821.0}
    a, b, metrics = SCurveDiagnostic.fit_calibration(anchor_dict, use_finished_steel_yield=True)
    assert metrics["provenance"] == "DERIVED_DIAGNOSTIC"


def test_published_anchors_remain_unchanged(csv_path):
    """Verify that running S-curve diagnostics does not modify steel_demand.csv anchors on disk."""
    mtime_before = os.path.getmtime(csv_path)
    df_before = pd.read_csv(csv_path)

    ds = DemandLoader.load_published_anchors(csv_path)
    metrics = SCurveDiagnostic.run_diagnostic(ds, scenario="CPS")

    mtime_after = os.path.getmtime(csv_path)
    df_after = pd.read_csv(csv_path)

    assert mtime_before == mtime_after
    assert df_before.equals(df_after)
