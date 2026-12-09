"""Guardrails for the read-only frozen-registry API (Phase 25 productization).

These endpoints serve the frozen Phase 25 registries (route completeness,
scrap availability, hydrogen evidence, model health) to the frontend. The
tests verify the no-fabrication contract: missing values are passed through
as None/literal status strings, never coerced to zero, and the endpoints are
strictly read-only (GET only).
"""

from __future__ import annotations

from fastapi.testclient import TestClient

from webapp.app.main import app

client = TestClient(app)


def test_frozen_registry_endpoints_exist_and_are_get_only():
    for path in ["/api/routes", "/api/route-economics", "/api/scrap", "/api/hydrogen"]:
        r = client.get(path)
        assert r.status_code == 200, f"{path} -> {r.status_code}"
        # must be strictly read-only
        assert client.post(path).status_code == 405, f"{path} accepts POST"


def test_route_completeness_reports_six_routes():
    r = client.get("/api/routes")
    data = r.json()
    routes = {row["route"] for row in data}
    assert {"BF-BOF", "Coal-DRI-EAF", "Coal-DRI-IF", "NG-DRI-EAF", "H2-DRI-EAF", "Scrap-EAF"} <= routes
    for row in data:
        assert isinstance(row["economically_complete"], bool)
        assert "missing_components" in row


def test_health_detail_reports_frozen_baseline():
    r = client.get("/api/health/detail")
    data = r.json()
    assert data["baseline_objective"] == 1726583.3837816007
    assert data["solver_status"] == "OPTIMAL"
    assert data["test_count"] > 0
    assert len(data["route_completeness"]) == 6
    assert isinstance(data["parameter_counts"], dict)


def test_scrap_no_silent_zero_coercion():
    """Missing scrap values must pass through as empty/None, never '0'."""
    r = client.get("/api/scrap")
    data = r.json()
    for row in data["series"]:
        # a blank cell stays blank; nothing fabricated into 0
        for key in ("scrap_consumption_mt", "domestic_generation_mt", "imports_mt"):
            v = row.get(key)
            assert v != "0", f"silent zero in scrap series {row['year']} {key}"
    assert len(data["series"]) > 0
    assert len(data["evidence"]) > 0


def test_hydrogen_evidence_boundary_labels():
    """H2 evidence rows must carry a source and scope (boundary label)."""
    r = client.get("/api/hydrogen")
    data = r.json()
    for row in data["evidence"]:
        assert row["source"], "H2 evidence row without source"
        assert row["scope"], "H2 evidence row without scope/boundary"
        assert row["provenance"], "H2 evidence row without provenance"


def test_frozen_registry_bundle_consistent():
    r = client.get("/api/frozen-registry")
    data = r.json()
    assert len(data["routes"]) == 6
    assert data["scrap"]["series"]
    assert data["hydrogen"]["evidence"]
    assert data["health"]["baseline_objective"] == 1726583.3837816007
