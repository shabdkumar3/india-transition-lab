"""
Step 13 remediation — Task 7: the five Step 13 documentation artifacts
claimed by CHANGELOG.md must exist in the repository (they were missing).
"""

import os

import pytest

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

EXPECTED_DOCS = [
    "UNCERTAINTY_MODEL_SPEC.md",
    "UNCERTAINTY_DATA_REGISTER.md",
    "UNCERTAINTY_VALIDATION.md",
    "ROBUSTNESS_ANALYSIS.md",
    "STEP13_COMPLETION_REPORT.md",
]


def test_step13_docs_exist():
    missing = [
        name for name in EXPECTED_DOCS
        if not os.path.isfile(os.path.join(PROJECT_ROOT, name))
    ]
    assert not missing, f"Step 13 docs missing: {missing}"


def test_step13_docs_non_empty():
    for name in EXPECTED_DOCS:
        path = os.path.join(PROJECT_ROOT, name)
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert len(content.strip()) > 200, f"{name} is empty or trivial"


def test_step13_docs_consistent_with_remediation():
    """The completion report must reference the remediation deliverable."""
    with open(os.path.join(PROJECT_ROOT, "STEP13_COMPLETION_REPORT.md"), "r", encoding="utf-8") as f:
        report = f.read()
    assert "STEP13_REMEDIATION_REPORT.md" in report