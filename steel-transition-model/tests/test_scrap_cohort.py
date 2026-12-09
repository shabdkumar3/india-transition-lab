"""
Step 9 — Historical cohort input validation.

Verifies the HistoricalCohortSet data layer: frozen window handling,
explicit missing-year marking (never fabricated), provenance fail-loudly
(Step 9 §16), the no-overlap / double-counting guard (Step 9 §18), and
unit consistency (Step 9 §15).
"""

import pytest

from steel_model.scrap.cohort import HistoricalCohortSet


def _window_config(production_mt=None, **extra):
    cfg = {
        "start_year": 1990,
        "end_year": 2023,
        "unit": "Mt",
        "provenance": "EXTERNAL",
        "source": "MoS AR 2025-26",
    }
    if production_mt is not None:
        cfg["production_mt"] = production_mt
    cfg.update(extra)
    return cfg


# ----------------------------------------------------------------------
# Loading & missing-year marking
# ----------------------------------------------------------------------

def test_cohort_set_loads_available_years():
    cfg = _window_config(
        production_mt={
            2021: {"value": 103.545, "provenance": "EXTERNAL"},
            2022: {"value": 120.293, "provenance": "EXTERNAL"},
        }
    )
    cohorts = HistoricalCohortSet.from_config(cfg, model_start_year=2024)
    assert cohorts.start_year == 1990
    assert cohorts.end_year == 2023
    assert cohorts.available_years() == [2021, 2022]
    assert cohorts.production_mt(2021) == pytest.approx(103.545)
    assert cohorts.production_mt(2022) == pytest.approx(120.293)
    assert cohorts.unit == "Mt"


def test_missing_years_explicitly_marked():
    cfg = _window_config(
        production_mt={
            2021: {"value": 103.545, "provenance": "EXTERNAL"},
        }
    )
    cohorts = HistoricalCohortSet.from_config(cfg, model_start_year=2024)
    # 1990..2023 is 34 years; only 2021 is available -> 33 missing.
    missing = cohorts.missing_years()
    assert len(missing) == 33
    assert 1990 in missing and 2023 in missing and 2021 not in missing
    # Missing years must be marked EXTERNAL_PENDING, production None.
    assert cohorts.cohorts[1990].provenance == "EXTERNAL_PENDING"
    assert cohorts.cohorts[1990].production_mt is None
    assert cohorts.production_series() == {2021: 103.545}


def test_no_fabrication_of_missing_years():
    # A missing year contributes zero, never a projected/backfilled value.
    cfg = _window_config(production_mt={2021: {"value": 103.545, "provenance": "EXTERNAL"}})
    cohorts = HistoricalCohortSet.from_config(cfg, model_start_year=2024)
    assert cohorts.total_available_production_mt == pytest.approx(103.545)
    for y in cohorts.missing_years():
        assert cohorts.production_mt(y) is None


def test_bare_numeric_entry_uses_block_provenance():
    cfg = _window_config(production_mt={2021: 103.545})
    cohorts = HistoricalCohortSet.from_config(cfg, model_start_year=2024)
    assert cohorts.production_mt(2021) == pytest.approx(103.545)
    assert cohorts.cohorts[2021].provenance == "EXTERNAL"


# ----------------------------------------------------------------------
# Provenance fail-loudly (Step 9 §16)
# ----------------------------------------------------------------------

def test_missing_year_provenance_fails_loudly():
    cfg = _window_config(
        production_mt={2021: {"value": 103.545}}  # no provenance record
    )
    with pytest.raises(ValueError, match="provenance"):
        HistoricalCohortSet.from_config(cfg, model_start_year=2024)


def test_empty_production_mapping_means_all_missing():
    # An empty mapping is VALID: no historical production is available,
    # so every year in the frozen window is explicitly marked missing
    # (Step 9 §14 Test 4 regime). Nothing is fabricated.
    cfg = _window_config(production_mt={})
    cohorts = HistoricalCohortSet.from_config(cfg, model_start_year=2024)
    assert cohorts.available_years() == []
    assert len(cohorts.missing_years()) == 34  # 1990..2023
    assert cohorts.total_available_production_mt == 0.0


def test_production_year_outside_frozen_window_fails():
    # A cohort outside 1990-2023 violates the frozen specification.
    cfg = _window_config(
        production_mt={1989: {"value": 5.0, "provenance": "EXTERNAL"}}
    )
    with pytest.raises(ValueError, match="outside the frozen window"):
        HistoricalCohortSet.from_config(cfg, model_start_year=2024)


def test_inverted_window_fails():
    cfg = _window_config(production_mt={2021: {"value": 1.0, "provenance": "EXTERNAL"}})
    cfg["start_year"] = 2030
    cfg["end_year"] = 1990
    with pytest.raises(ValueError):
        HistoricalCohortSet.from_config(cfg, model_start_year=2024)


def test_negative_production_fails():
    cfg = _window_config(
        production_mt={2021: {"value": -5.0, "provenance": "EXTERNAL"}}
    )
    with pytest.raises(ValueError, match="negative"):
        HistoricalCohortSet.from_config(cfg, model_start_year=2024)


# ----------------------------------------------------------------------
# Double-counting guard (Step 9 §18)
# ----------------------------------------------------------------------

def test_historical_model_overlap_rejected():
    # A cohort in a MODEL year would represent the same steel twice; it
    # also lies outside the frozen historical window entirely.
    cfg = _window_config(
        production_mt={2024: {"value": 152.180, "provenance": "EXTERNAL"}}
    )
    with pytest.raises(ValueError, match="outside the frozen window"):
        HistoricalCohortSet.from_config(cfg, model_start_year=2024)


def test_model_years_disjoint_from_historical():
    cfg = _window_config(
        production_mt={
            2021: {"value": 103.545, "provenance": "EXTERNAL"},
            2022: {"value": 120.293, "provenance": "EXTERNAL"},
        }
    )
    cohorts = HistoricalCohortSet.from_config(cfg, model_start_year=2024)
    model_years = set(range(2024, 2071))
    assert set(cohorts.cohorts.keys()).isdisjoint(model_years)
    assert max(cohorts.cohorts.keys()) < 2024


# ----------------------------------------------------------------------
# Provenance retention
# ----------------------------------------------------------------------

def test_provenance_summary_retained():
    cfg = _window_config(
        production_mt={2021: {"value": 103.545, "provenance": "EXTERNAL"}}
    )
    cohorts = HistoricalCohortSet.from_config(cfg, model_start_year=2024)
    summary = cohorts.provenance_summary()
    assert summary[2021] == "EXTERNAL"
    assert 1990 not in summary  # missing years carry no false claim
