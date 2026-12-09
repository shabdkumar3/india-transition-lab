"""
Step 14 — Vol.4 benchmark: register integrity and comparison table structure.
"""

import csv
import os

import pytest

from steel_model.benchmark.engine import BenchmarkEngine, TABLE_COLUMNS
from steel_model.benchmark.vol4_register import Vol4Register
from steel_model.optimization.model import BaselineMILP, load_baseline_inputs

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_DIR = os.path.join(PROJECT_ROOT, "configs", "optimization")
INTENSITIES_PATH = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml")

DEMAND_ANCHORS = {2024: 144.29, 2050: 624.00, 2070: 821.00}


@pytest.fixture(scope="module")
def register():
    return Vol4Register()


@pytest.fixture(scope="module")
def control_inputs():
    return load_baseline_inputs(os.path.join(CONFIG_DIR, "baseline.yaml"), INTENSITIES_PATH)


@pytest.fixture(scope="module")
def control_result(control_inputs):
    return BaselineMILP(control_inputs).solve()


def test_register_requires_sections(register):
    for sec in ("demand", "technology_mix_2070", "scrap_share",
                "emission_intensity", "final_energy_mtoe",
                "green_h2_steel_mt", "route_sec_gj_t"):
        assert hasattr(register, "_data")
        assert sec in register._data


def test_register_demand_anchors(register):
    for yr, expected in DEMAND_ANCHORS.items():
        assert register.demand_anchor(yr) == pytest.approx(expected, rel=1e-6)


def test_register_mix_shares(register):
    assert register.mix_share_2070("CPS", "BF-BOF") == pytest.approx(0.50)
    assert register.mix_share_2070("NZS", "H2-DRI-EAF") == pytest.approx(0.50)
    assert register.mix_share_2070("CPS", "NG-DRI-EAF") == pytest.approx(0.07)
    # NZS does not publish a numeric NG-DRI-EAF share.
    assert register.mix_share_2070("NZS", "NG-DRI-EAF") is None


def test_register_scrap_share(register):
    assert register.scrap_share(2050, "CPS") == pytest.approx(0.20)
    assert register.scrap_share(2050, "NZS") == pytest.approx(0.30)
    assert register.scrap_share(2070, "NZS") == pytest.approx(0.40)


def test_register_emission_intensity(register):
    # Derived: 2.54 x (1 - reduction). NZS 2070 = 2.54 x 0.05.
    assert register.emission_intensity(2070, "NZS") == pytest.approx(2.54 * 0.05)
    assert register.emission_intensity(2050, "CPS") == pytest.approx(2.54 * 0.56)


def test_register_green_h2(register):
    assert register.green_h2_steel_mt(2050, "NZS") == pytest.approx(13.0)
    assert register.green_h2_steel_mt(2070, "CPS") == pytest.approx(13.3)


def test_demand_anchors_reproduced_by_loader(register, control_inputs):
    for yr, expected in DEMAND_ANCHORS.items():
        assert float(control_inputs.demand_mt[yr]) == pytest.approx(expected, rel=1e-6)


def test_control_run_solves(control_result):
    assert control_result.status == 0
    assert control_result.objective_value is not None


def test_build_table_row_count_and_columns(register, control_inputs, control_result):
    engine = BenchmarkEngine(register)
    rows = engine.build_table(control_inputs, control_result, run_label="control")
    assert len(rows) == 44
    for row in rows:
        for col in TABLE_COLUMNS:
            assert col in row


def test_table_has_expected_metrics(register, control_inputs, control_result):
    engine = BenchmarkEngine(register)
    rows = engine.build_table(control_inputs, control_result, run_label="control")
    metrics = {r["metric"] for r in rows}
    expected = {
        "crude_steel_production", "technology_share", "scrap_share_production",
        "co2_intensity", "co2_total", "green_h2_steel", "final_energy_steel",
        "route_specific_energy_consumption", "electricity_steel",
        "coal_use_steel", "system_cost_discounted",
        "investment_industry_usd_trillion", "existing_fleet_route_capacity",
    }
    assert expected <= metrics


def test_three_run_labels_produce_132_rows(register, control_inputs, control_result):
    engine = BenchmarkEngine(register)
    total = 0
    for label in ("control", "mode_b", "diagnostic"):
        total += len(engine.build_table(control_inputs, control_result, run_label=label))
    assert total == 132


def test_to_csv_roundtrip(tmp_path, register, control_inputs, control_result):
    engine = BenchmarkEngine(register)
    rows = engine.build_table(control_inputs, control_result, run_label="control")
    path = tmp_path / "table.csv"
    engine.to_csv(rows, str(path))
    assert path.exists()
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        assert set(reader.fieldnames) == set(TABLE_COLUMNS)
        assert sum(1 for _ in reader) == len(rows)