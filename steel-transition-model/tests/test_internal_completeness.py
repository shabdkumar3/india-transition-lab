"""
STEP 19 — INTERNAL SCIENTIFIC COMPLETENESS / DATA CLOSURE tests.

Covers the Phase-19 audit module (src/steel_model/audit/completeness.py) and
the Phase J stale-config / Phase I missing->zero guardrails:

- completeness matrix construction (6 routes x 20 categories = 120 rows)
- classifications restricted to the Phase-19 taxonomy
- no missing -> zero leakage in the audit outputs
- route eligibility states (Phase K): NOT_REPRESENTED vs PARTIALLY_COMPLETE
- economic completeness `complete` flag consistent with route_eligibility
- H2-DRI-EAF full-plant CAPEX stays EXTERNAL_PENDING (never promoted)
- stale `*_data_closed.yaml` configs are NOT loaded by the engine
- export writes both CSV and JSON deliverables
"""

from __future__ import annotations

import json
import os
import tempfile

import pytest

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

from steel_model.audit.completeness import (
    CATEGORIES,
    CLASSES,
    ROUTES,
    CompletenessAudit,
)

ENABLED_EXPECTED = {"BF-BOF", "Coal-DRI-EAF", "Coal-DRI-IF", "NG-DRI-EAF", "H2-DRI-EAF", "Scrap-EAF"}
NOT_REPRESENTED_EXPECTED: set[str] = set()  # All 6 routes are now enabled in the 6-route model


def _audit() -> CompletenessAudit:
    return CompletenessAudit()


# ---------------------------------------------------------------------------
# Matrix construction
# ---------------------------------------------------------------------------

def test_matrix_dimensions_route_x_category() -> None:
    rows = _audit().parameter_matrix()
    assert len(rows) == len(ROUTES) * len(CATEGORIES) == 120
    assert {r["route"] for r in rows} == set(ROUTES)
    assert {r["category"] for r in rows} == set(CATEGORIES)
    # exactly one row per (route, category) pair
    assert len({(r["route"], r["category"]) for r in rows}) == 120


def test_matrix_classifications_in_taxonomy() -> None:
    rows = _audit().parameter_matrix()
    for row in rows:
        assert row["classification"] in CLASSES, row
        assert row["classification"] == row["provenance"]


# ---------------------------------------------------------------------------
# Phase I — no missing -> zero leakage
# ---------------------------------------------------------------------------

def test_scrap_eaf_scrap_intensity_frozen_phase20() -> None:
    """PHASE 20 PROMOTION (deliberate update): the pure-Scrap-EAF scrap intensity
    is now FROZEN at 1.05 t/t (Xylia et al. 2018, Energy Efficiency 11(5),
    Table 2 p.1063; corroborated by IEA Roadmap 2020 metallic input 1.05-1.2
    t/t). The matrix must reflect the frozen value, never a silent zero."""
    rows = _audit().parameter_matrix()
    scrap = [r for r in rows if r["route"] == "Scrap-EAF" and r["category"] == "scrap"]
    assert len(scrap) == 1
    assert scrap[0]["value"] == 1.05
    assert scrap[0]["classification"] == "FROZEN_EXTERNAL"


def test_bf_bof_coking_coal_stays_pending_in_shared_registry() -> None:
    """BF-BOF coking coal is EXTERNAL_PENDING in the shared registry; the
    candidate 0.89 t/t exists only as an opt-in override, never a frozen value."""
    rows = _audit().parameter_matrix()
    coal = [r for r in rows if r["route"] == "BF-BOF" and r["category"] == "coal"]
    assert len(coal) == 1
    assert coal[0]["value"] is None
    assert coal[0]["classification"] == "EXTERNAL_PENDING"


def test_vom_zero_is_documented_absence() -> None:
    """VOM 0.0 must carry EXTERNAL_PENDING and an explicit absence note."""
    rows = _audit().parameter_matrix()
    for r in ROUTES:
        vom = [x for x in rows if x["route"] == r and x["category"] == "VOM"]
        assert len(vom) == 1
        assert vom[0]["value"] == 0.0
        assert vom[0]["classification"] == "EXTERNAL_PENDING"
        assert "absence" in vom[0]["note"].lower() or "pending" in vom[0]["note"].lower()


def test_h2_dri_full_plant_capex_is_project_proposal() -> None:
    """H2-DRI-EAF CAPEX is now PROJECT_PROPOSAL in the 6-route model.

    The economics come from IEA/IRENA 2023 cross-reference synthesis (64.2 USD/t).
    This is explicitly classified as PROJECT_PROPOSAL (not FROZEN_EXTERNAL) since
    no authoritative frozen plant-level Indian source has been verified.
    """
    rows = _audit().parameter_matrix()
    capex = [r for r in rows if r["route"] == "H2-DRI-EAF" and r["category"] == "CAPEX"]
    assert len(capex) == 1
    assert capex[0]["classification"] == "PROJECT_PROPOSAL", (
        "H2-DRI-EAF CAPEX is PROJECT_PROPOSAL (cross-reference synthesis from IEA/IRENA 2023), "
        "not FROZEN_EXTERNAL — no authoritative frozen plant-level Indian source verified"
    )
    assert capex[0]["value"] == pytest.approx(64.2)


def test_no_missing_value_reported_as_zero() -> None:
    """Missing (None) values must survive the export as JSON null, never
    coerced to 0. EXTERNAL_PENDING rows may legitimately carry recorded
    scenario values (e.g. H2-DRI-EAF CAPEX null after PHASE 20 correction,
    iron_ore under allowance) — the guardrail is serialization fidelity of
    MISSING values, not valueless EXTERNAL_PENDING rows."""
    a = _audit()
    rows = a.parameter_matrix()
    missing_in_memory = {(r["route"], r["category"]) for r in rows if r["value"] is None}
    assert missing_in_memory, "matrix must contain missing values for the guardrail to be meaningful"
    with tempfile.TemporaryDirectory() as d:
        _csv_p, json_p = a.export_matrix(d)
        with open(json_p, "r", encoding="utf-8") as f:
            payload = json.load(f)
    missing_in_json = {(r["route"], r["category"]) for r in payload["matrix"] if r["value"] is None}
    # no None -> 0 coercion between the in-memory matrix and the deliverable
    assert missing_in_memory == missing_in_json
    # spot-check headline still-missing values (coal-DRI routes stay pending;
    # Scrap-EAF scrap is now FROZEN after the PHASE 20 promotion)
    coal = [r for r in payload["matrix"]
            if r["route"] == "BF-BOF" and r["category"] == "coal"]
    nc = [r for r in payload["matrix"]
          if r["route"] == "Coal-DRI-IF" and r["category"] == "coal"]
    assert coal[0]["value"] is None
    assert nc[0]["value"] is None


# ---------------------------------------------------------------------------
# Phase K — route eligibility
# ---------------------------------------------------------------------------

def test_route_eligibility_states() -> None:
    """Guardrail against silent promotion in the 6-route model.

    PHASE 20 DELIBERATE UPDATE: Scrap-EAF scrap intensity FROZEN at 1.05 t/t
    (Xylia 2018 Table 2) → ECONOMICALLY_COMPLETE.

    6-ROUTE MODEL UPDATE: All routes are now enabled. Coal-DRI and H2-DRI routes
    have PROJECT_PROPOSAL economics (cross-reference synthesis) → PARTIALLY_COMPLETE.
    No route is NOT_REPRESENTED any more.
    """
    elig = _audit().route_eligibility()
    assert set(elig) == set(ROUTES)
    # No NOT_REPRESENTED routes in the 6-route model
    assert not any(v == "NOT_REPRESENTED" for v in elig.values()), (
        "All 6 routes are enabled; none should be NOT_REPRESENTED"
    )
    # Scrap-EAF remains ECONOMICALLY_COMPLETE (PHASE 20 frozen intensity)
    assert elig["Scrap-EAF"] == "ECONOMICALLY_COMPLETE", "PHASE 20: scrap intensity frozen at 1.05"
    # All other routes are PARTIALLY_COMPLETE (pending iron ore, project-proposal economics)
    for r in ("BF-BOF", "NG-DRI-EAF", "Coal-DRI-EAF", "Coal-DRI-IF", "H2-DRI-EAF"):
        assert elig[r] == "PARTIALLY_COMPLETE", (
            f"{r} has pending intensities or PROJECT_PROPOSAL economics → PARTIALLY_COMPLETE"
        )
    # Only Scrap-EAF may claim ECONOMICALLY_COMPLETE
    assert [r for r, v in elig.items() if v == "ECONOMICALLY_COMPLETE"] == ["Scrap-EAF"]


def test_no_route_disappears_from_eligibility() -> None:
    """Every route must carry an explicit eligibility state (Phase K)."""
    elig = _audit().route_eligibility()
    for r in ROUTES:
        assert elig[r] in {
            "ECONOMICALLY_COMPLETE",
            "PARTIALLY_COMPLETE",
            "NOT_REPRESENTED",
            "DEFERRED",
        }, r


# ---------------------------------------------------------------------------
# Phase A — economic completeness consistency
# ---------------------------------------------------------------------------

def test_economic_completeness_flag_matches_route_eligibility() -> None:
    """A route is economically complete only when it is optimisation-eligible
    AND every cost-driving coefficient is present AND no entered intensity
    carries EXTERNAL_PENDING-under-allowance provenance."""
    a = _audit()
    elig = a.route_eligibility()
    econ = a.economic_completeness()
    for r in ROUTES:
        assert r in econ
        complete = econ[r]["complete"]
        # NOT_REPRESENTED routes can never be complete
        if elig[r] == "NOT_REPRESENTED":
            assert complete is False, r
        # PARTIALLY_COMPLETE enabled routes are incomplete
        if elig[r] == "PARTIALLY_COMPLETE":
            assert complete is False, r
            assert econ[r]["total_comparable"] is None, r


def test_incomplete_route_suppresses_total_comparable() -> None:
    """No incomplete route may report a total comparable cost."""
    for r, comp in _audit().economic_completeness().items():
        if not comp["complete"]:
            assert comp["total_comparable"] is None
            assert "not reported" in comp["total_note"].lower() or "NOT reported" in comp["total_note"]


def test_hydrogen_component_computed_but_total_suppressed() -> None:
    """H2-DRI-EAF hydrogen term (0.055 t/t x 1900 USD/t ~ 104.5 USD/t) must be
    reported as a component even though the total is suppressed."""
    comp = _audit().economic_completeness()["H2-DRI-EAF"]
    assert comp["complete"] is False
    assert comp["hydrogen"] is not None and comp["hydrogen"] > 100.0
    assert comp["total_comparable"] is None


def test_prices_read_from_config_not_hardcoded() -> None:
    prices = _audit()._read_prices()
    # gas 6.0 USD/MMBtu / 1.055 -> USD/GJ; hydrogen USD/kg -> USD/t
    assert abs(prices["natural_gas"] - 6.0 / 1.055) < 1e-9
    assert prices["hydrogen"] == 1900.0
    assert prices["iron_ore"] > 0.0 and prices["scrap"] > 0.0


# ---------------------------------------------------------------------------
# Phase J — no stale config override
# ---------------------------------------------------------------------------

def test_stale_data_closed_config_not_loaded_by_engine() -> None:
    """The engine must load the LIVE registry (steel_intensities.yaml), never
    the stale round-1 `steel_intensities_data_closed.yaml` or any other
    `*_data_closed.yaml` candidate, unless an explicit opt-in run config is
    chosen by the user."""
    stale_names = [
        "steel_intensities_data_closed.yaml",
        "baseline_data_closed.yaml",
    ]
    src_dir = os.path.join(PROJECT_ROOT, "src")
    for root, _dirs, files in os.walk(src_dir):
        for fn in files:
            if not fn.endswith(".py"):
                continue
            with open(os.path.join(root, fn), "r", encoding="utf-8") as f:
                text = f.read()
            for stale in stale_names:
                # src/ provably contains zero data_closed references; the stale
                # round-1 config is an opt-in candidate only (chosen by the
                # caller via a run config in configs/runs/), never a default load
                assert stale not in text, f"{fn} silently references stale config {stale}"


def test_shared_intensities_registry_is_source_of_truth() -> None:
    """configs/resources/steel_intensities.yaml is the LIVE registry the audit
    module and engine read. The stale round-1 steel_intensities_data_closed.yaml
    still exists on disk as a documented artifact (EXTERNAL_DATA_REGISTER
    round-1) but must never be read by the engine or audit module."""
    a = _audit()
    rows = a.parameter_matrix()
    live = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml")
    stale = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities_data_closed.yaml")
    assert os.path.exists(live)
    assert os.path.exists(stale)  # stale artifact present but unused
    # the audit module's source contains no reference to the stale registry
    # (it reads configs/technologies/*.yaml tech cards + freeze + fleet register;
    # the live steel_intensities.yaml is consumed by the engine's intensity_loader)
    import inspect
    from steel_model.audit import completeness as completeness_mod
    src = inspect.getsource(completeness_mod)
    assert "steel_intensities_data_closed" not in src
    assert len(rows) == 120


# ---------------------------------------------------------------------------
# Export deliverables
# ---------------------------------------------------------------------------

def test_export_writes_csv_and_json() -> None:
    with tempfile.TemporaryDirectory() as d:
        csv_p, json_p = _audit().export_matrix(d)
        assert os.path.exists(csv_p)
        assert os.path.exists(json_p)
        with open(csv_p, "r", encoding="utf-8") as f:
            header = f.readline().strip().split(",")
        assert "route" in header and "category" in header and "classification" in header
        with open(json_p, "r", encoding="utf-8") as f:
            payload = json.load(f)
        assert len(payload["matrix"]) == 120
        # 6-route model: H2-DRI-EAF is now PARTIALLY_COMPLETE (enabled with PROJECT_PROPOSAL economics)
        assert payload["route_eligibility"]["H2-DRI-EAF"] == "PARTIALLY_COMPLETE"
        # PHASE 20: Scrap-EAF economically complete (scrap intensity frozen).
        assert payload["economic_completeness"]["Scrap-EAF"]["complete"] is True
        # Phase-20 interpretability layer present with allowed labels.
        interp = payload["interpretability"]
        assert set(interp) == set(ROUTES)
        allowed = {"SCIENTIFICALLY_INTERPRETABLE", "CONDITIONALLY_INTERPRETABLE",
                   "DATA_LIMITED", "NOT_REPRESENTED", "NOT_COMPARABLE", "DEFERRED"}
        for r in ROUTES:
            assert interp[r]["overall_interpretability"] in allowed, r
        assert interp["Scrap-EAF"]["overall_interpretability"] == "CONDITIONALLY_INTERPRETABLE"
