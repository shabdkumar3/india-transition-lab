"""Regenerate FINAL_PARAMETER_CLOSURE_MATRIX.csv/.json (Phase 24A).

Combines the per-route completeness matrix from the completeness audit with
the Phase-24A JPC fleet closure state (route-level capacity/production) into a
single scientific parameter-closure matrix deliverable.

The audit matrix is the source of truth for parameter completeness; the JPC
block adds the FY2024-25 route-level fleet closure (capacity/production with
provenance) that Phase 24A established from MoS AR 2025-26 Annexure IV/V
(Source: JPC).
"""
from __future__ import annotations

import csv
import json
import os
import sys

from steel_model.audit.completeness import CompletenessAudit

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main() -> None:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else PROJECT_ROOT
    audit = CompletenessAudit(project_root=PROJECT_ROOT)
    audit.export_matrix(PROJECT_ROOT)  # refresh PARAMETER_COMPLETENESS_MATRIX

    rows = audit.parameter_matrix()

    # --- Phase 24A JPC fleet closure overlay --------------------------------
    jpc_rows = [
        {"parameter": "route_production_FY24-25_BF-BOF", "value": 62.488, "unit": "Mt",
         "status": "FROZEN_EXTERNAL", "source": "MoS AR 2025-26 Annexure-V (Source: JPC)",
         "page_table": "Annexure-V p.183 / Ch.3 §3.2.3", "note": "41.1% share"},
        {"parameter": "route_production_FY24-25_EAF", "value": 31.612, "unit": "Mt",
         "status": "FROZEN_EXTERNAL", "source": "MoS AR 2025-26 Annexure-V (Source: JPC)",
         "page_table": "Annexure-V p.183 / Ch.3 §3.2.3", "note": "20.8% share; feedstock split untabulated"},
        {"parameter": "route_production_FY24-25_IF", "value": 58.080, "unit": "Mt",
         "status": "FROZEN_EXTERNAL", "source": "MoS AR 2025-26 Annexure-V (Source: JPC)",
         "page_table": "Annexure-V p.183 / Ch.3 §3.2.3", "note": "38.2% share"},
        {"parameter": "route_capacity_FY24-25_BF-BOF_identifiable", "value": 34.109, "unit": "Mt",
         "status": "FROZEN_EXTERNAL", "source": "MoS AR 2025-26 Annexure-IV (Source: JPC)",
         "page_table": "Annexure-IV p.182", "note": "SAIL 20.632+RINL 7.300+NMDC 3.000+OTHER BOF 3.177"},
        {"parameter": "route_capacity_FY24-25_IF", "value": 81.920, "unit": "Mt",
         "status": "FROZEN_EXTERNAL", "source": "MoS AR 2025-26 Annexure-IV (Source: JPC)",
         "page_table": "Annexure-IV p.182 (OTHER IF row)", "note": "IF route CLOSED; FY23-24 row 68,797 kt = 68.8 Mt matches Phase-20 frozen aggregate"},
        {"parameter": "route_capacity_FY24-25_EAF_identifiable", "value": 18.923, "unit": "Mt",
         "status": "FROZEN_EXTERNAL", "source": "MoS AR 2025-26 Annexure-IV (Source: JPC)",
         "page_table": "Annexure-IV p.182", "note": "AM/NS 9.600 + OTHER EAF 9.323"},
        {"parameter": "route_capacity_FY24-25_mixed_producers", "value": 65.381, "unit": "Mt",
         "status": "FROZEN_EXTERNAL", "source": "MoS AR 2025-26 Annexure-IV (Source: JPC)",
         "page_table": "Annexure-IV p.182", "note": "TSL 21.581+JSW 34.200+JSPL 9.600; route split NOT tabulated -> SUB-GAP"},
        {"parameter": "national_capacity_FY24-25", "value": 200.333, "unit": "Mt",
         "status": "FROZEN_EXTERNAL", "source": "MoS AR 2025-26 Annexure-IV grand total (Source: JPC)",
         "page_table": "Annexure-IV p.182", "note": "Reconstructs exactly: BOF 34.109+EAF 18.923+IF 81.920+mixed 65.381=200.333"},
        {"parameter": "national_production_FY24-25", "value": 152.180, "unit": "Mt",
         "status": "FROZEN_EXTERNAL", "source": "MoS AR 2025-26 Annexure-V grand total (Source: JPC)",
         "page_table": "Annexure-V p.183", "note": "BOF 62.488+EAF 31.612+IF 58.080=152.180"},
    ]

    csv_path = os.path.join(out_dir, "FINAL_PARAMETER_CLOSURE_MATRIX.csv")
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["parameter", "value", "unit", "status", "source",
                        "page_table", "note"],
        )
        w.writeheader()
        for r in jpc_rows:
            w.writerow({k: r.get(k) for k in w.fieldnames})

    json_path = os.path.join(out_dir, "FINAL_PARAMETER_CLOSURE_MATRIX.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "phase": "24A",
                "jpc_fleet_closure": jpc_rows,
                "route_completeness_matrix": rows,
                "note": "FINAL_PARAMETER_CLOSURE_MATRIX: Phase-24A JPC-sourced route-level "
                        "fleet closure (capacity+production FY2024-25) + the regenerated "
                        "parameter completeness matrix. State-wise tables remain gated "
                        "(JPC subscription); mixed-producer route split (65.381 Mt) and "
                        "EAF feedstock split remain documented sub-gaps.",
            },
            f, indent=2, default=str,
        )
    print("wrote", csv_path)
    print("wrote", json_path)


if __name__ == "__main__":
    main()
