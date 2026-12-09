"""
Conftest for steel-model test suite.
Ensures src/ is on sys.path so tests can find `steel_model` package
regardless of whether the package is installed via pip.

Also records the collected test count into webapp/app/validation_state.json
so the Model Health API never serves a stale test count. This is test-infra
metadata only; it touches no scientific input or output.
"""
import sys
import os
import json
from pathlib import Path

# Add src/ directory to path so tests work without pip install
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

_ROOT = Path(__file__).resolve().parent


def pytest_sessionfinish(session, exitstatus):
    """Record how many tests were collected for the Model Health API."""
    try:
        count = getattr(session, "testscollected", None)
        if count is None:
            return
        out = _ROOT / "webapp" / "app" / "validation_state.json"
        out.write_text(json.dumps({"test_count": int(count)}), encoding="utf-8")
    except Exception:
        # Never let metadata recording break a test run.
        pass
