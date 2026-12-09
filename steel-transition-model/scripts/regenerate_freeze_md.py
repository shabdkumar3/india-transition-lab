"""Regenerate FINAL_EXTERNAL_PARAMETER_FREEZE.md from the data/external source of truth.

Phase 23: human-readable mirror of data/external/external_parameter_freeze.yaml.
"""
from collections import OrderedDict
import os
import yaml

SRC = os.path.join("data", "external", "external_parameter_freeze.yaml")
OUT = "FINAL_EXTERNAL_PARAMETER_FREEZE.md"

with open(SRC, "r", encoding="utf-8") as f:
    params = yaml.safe_load(f)["parameters"]

L = []
L.append("# FINAL EXTERNAL PARAMETER FREEZE")
L.append("## India Steel Transition Model \u2014 Phase 23 Final Parameter Freeze")
L.append("**Date:** 2026-08-15")
L.append("")
L.append("Human-readable summary of the final external parameter freeze, synchronized "
         "with the machine-readable sources of truth:")
L.append("* `data/external/external_parameter_freeze.yaml` (%d records)" % len(params))
L.append("* `data/external/external_parameter_freeze.csv`")
L.append("* `FINAL_EXTERNAL_PARAMETER_FREEZE.yaml` (repo root copy)")
L.append("* `FINAL_EXTERNAL_PARAMETER_FREEZE.csv` (repo root copy)")
L.append("")
L.append("---")
L.append("")

groups = OrderedDict()
for p in params:
    groups.setdefault(p.get("provenance", "EXTERNAL_PENDING"), []).append(p)

for g, ps in groups.items():
    L.append("## %s (%d records)" % (g, len(ps)))
    L.append("")
    for p in ps:
        L.append("### %s (`%s`)" % (p.get("parameter", ""), p.get("parameter_id", "")))
        val = p.get("value")
        L.append("* **Value:** %s" % (val if val is not None else "null (bounds documented in notes)"))
        L.append("* **Unit:** %s | **Year:** %s | **Currency:** %s | **Base year:** %s"
                 % (p.get("unit"), p.get("year"), p.get("currency"), p.get("base_year")))
        L.append("* **Scope:** %s" % str(p.get("scope") or "").replace("\n", " "))
        L.append("* **Source:** %s (%s)" % (p.get("source_title"), p.get("source_organization")))
        L.append("* **Page/Table:** %s / %s" % (p.get("page"), p.get("table_or_figure")))
        L.append("* **Normalization:** %s" % str(p.get("normalization_formula") or "").replace("\n", " "))
        L.append("* **Confidence:** %s | **Provenance:** %s" % (p.get("confidence"), g))
        L.append("* **Notes:** %s" % str(p.get("notes") or "").replace("\n", " "))
        L.append("")

L.append("---")
L.append("**Phase 23 additions:** CAPEX_ELECTROLYSER_H2DRI_BOUNDS (285/1067 USD/kWe, "
         "IEA Fig 2.12 p.108), LEVELISED_COST_H2_DRI_INDIA (500-860 USD/t, IEA Box 3.2 "
         "p.135), ELECTRICITY_H2_DRI_VOGL (3.48 MWh/t), PRODUCTION_COST_H2_DRI_VOGL "
         "(361-640 EUR/t), CAPEX_COMPONENTS_H2_DRI_VOGL (EXTERNAL, page-not-verified). "
         "M1 remains DEFERRED (data/external/m1/ verified anchors only).")

with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(L))
print("wrote %s with %d records" % (OUT, len(params)))
