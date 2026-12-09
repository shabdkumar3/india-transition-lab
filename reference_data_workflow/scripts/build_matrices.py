# -*- coding: utf-8 -*-
"""
build_matrices.py — Generate comparison-ready matrix outputs from the
canonical workbooks.

Reads data_extraction.xlsx (quant_observations, assumptions) and
assumption_comparison.xlsx, and writes outputs/generated_matrices.xlsx with:

  matrix_indicator_by_ref_scenario  — indicator x (Reference/Scenario/Year) matrix,
      original values + units preserved, normalized values in separate columns
  matrix_assumptions_by_ref         — assumption topics x references
  matrix_coverage_missingness       — sector x missingness counts from
      gap_register

Values from different references/scenarios are never merged: each column is
one (Reference, Scenario, Year) triple; non-comparable or absent values are
marked explicitly ("Not reported", "Not comparable"...) rather than guessed.
Cells with no extracted observation/assumption row yet are marked
"Not extracted yet", which is distinct from "Not reported" (the reviewed
material was checked and does not provide the value).

Run:  python reference_data_workflow/scripts/build_matrices.py
"""
import os
from collections import OrderedDict

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "outputs", "generated_matrices.xlsx")

HDR_FILL = PatternFill("solid", fgColor="1F4E79")
HDR_FONT = Font(bold=True, color="FFFFFF", size=10)
MISS_FILL = PatternFill("solid", fgColor="FFF2CC")
MISS_FONT = Font(color="9C6500")


def rows_of(ws):
    headers = [c.value for c in next(ws.iter_rows(min_row=1, max_row=1))]
    out = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        if all(v is None for v in row):
            continue
        out.append({h: row[i] if i < len(row) else None for i, h in enumerate(headers)})
    return out


def write_sheet(wb, name, headers, rows, widths=None, mark_missing_cols=()):
    ws = wb.create_sheet(name)
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}1"
    for j, h in enumerate(headers, 1):
        c = ws.cell(row=1, column=j, value=h)
        c.fill = HDR_FILL
        c.font = HDR_FONT
        c.alignment = Alignment(vertical="center", wrap_text=True)
        ws.column_dimensions[get_column_letter(j)].width = (widths or [16] * len(headers))[j - 1]
    for i, r in enumerate(rows, 2):
        for j, h in enumerate(headers, 1):
            c = ws.cell(row=i, column=j, value=r.get(h))
            if h in mark_missing_cols and str(c.value) in (
                    "Not reported", "Unclear", "Not applicable", "Not represented",
                    "Not comparable", "Needs review", "Not extracted yet"):
                c.fill = MISS_FILL
                c.font = MISS_FONT
    return ws


def main():
    dx = load_workbook(os.path.join(ROOT, "data_extraction.xlsx"), data_only=True)
    ac = load_workbook(os.path.join(ROOT, "assumption_comparison.xlsx"), data_only=True)
    gr = load_workbook(os.path.join(ROOT, "gap_register.xlsx"), data_only=True)
    sr = load_workbook(os.path.join(ROOT, "source_register.xlsx"), data_only=True)

    quant = rows_of(dx["quant_observations"])
    assum = rows_of(dx["assumptions"])
    cmps = rows_of(ac["assumption_comparison"])
    gaps = rows_of(gr["gap_register"])
    refs = {r["Reference_ID"]: r for r in rows_of(sr["references"])}

    wb = Workbook()
    wb.remove(wb.active)

    # ---- matrix 1: quantitative indicators by reference/scenario/year ----
    # Columns are keyed by (Reference, Scenario, Year) so that two observations
    # of the same indicator under one scenario but different years (e.g. 2050
    # and 2070 cement production) never shadow each other.
    pairs = OrderedDict()
    for r in quant:
        key = (r["Reference_ID"], r["Scenario_ID"], str(r.get("Year_Period") or ""))
        pairs.setdefault(key, [])
        pairs[key].append(r)
    indicators = sorted({r["Indicator_Variable"] for r in quant})
    headers = ["Indicator_Variable"]
    for (ref, scen, yr) in pairs:
        label = f"{ref} | {scen}" + (f" | {yr}" if yr else "")
        headers += [f"{label} value", f"{label} unit", f"{label} normalized",
                    f"{label} norm.unit", f"{label} year", f"{label} mark"]
    rows = []
    for ind in indicators:
        row = {"Indicator_Variable": ind}
        for (ref, scen, yr), recs in pairs.items():
            label = f"{ref} | {scen}" + (f" | {yr}" if yr else "")
            rec = next((x for x in recs if x["Indicator_Variable"] == ind), None)
            if rec is None:
                # 'Not extracted yet' = no observation row exists for this
                # indicator/column so far. Deliberately DISTINCT from
                # 'Not reported', which means the reviewed source material
                # was checked and does not provide the value.
                row[f"{label} value"] = ""
                row[f"{label} mark"] = "Not extracted yet"
                continue
            mock = str(rec.get("Mock") or "")
            mark = str(rec.get("Uncertainty_Caveats") or "") or "Value"
            if not str(rec.get("Original_Value") or "").strip():
                row[f"{label} value"] = ""
                row[f"{label} mark"] = "Not reported"
            else:
                row[f"{label} value"] = rec["Original_Value"]
                row[f"{label} unit"] = rec["Original_Unit"]
                row[f"{label} normalized"] = rec.get("Normalized_Value")
                row[f"{label} norm.unit"] = rec.get("Normalized_Unit")
                row[f"{label} year"] = rec.get("Year_Period")
                row[f"{label} mark"] = ("MOCK — " if mock == "MOCK" else "") + mark
        rows.append(row)
    write_sheet(wb, "matrix_indicator_by_scen", headers, rows,
                widths=[28] + [12] * (len(headers) - 1),
                mark_missing_cols=tuple(h for h in headers if h.endswith(" mark")))

    # ---- matrix 2: assumptions by reference ----
    topics = sorted({a["Topic_Category"] for a in assum})
    ref_cols = sorted({a["Reference_ID"] for a in assum})
    headers = ["Topic_Category"]
    for ref in ref_cols:
        headers += [f"{ref} value/description", f"{ref} unit", f"{ref} scenario",
                    f"{ref} clarity"]
    rows = []
    for t in topics:
        row = {"Topic_Category": t}
        for ref in ref_cols:
            rec = next((a for a in assum
                        if a["Topic_Category"] == t and a["Reference_ID"] == ref), None)
            key = ref
            if rec is None:
                # no assumption row extracted yet for this topic/reference
                row[f"{key} value/description"] = "Not extracted yet"
            elif not str(rec.get("Assumption_Value_Description") or "").strip():
                row[f"{key} value/description"] = "Not reported"
                row[f"{key} clarity"] = rec.get("Clarity_Confidence")
            else:
                row[f"{key} value/description"] = rec["Assumption_Value_Description"]
                row[f"{key} unit"] = rec.get("Unit")
                row[f"{key} scenario"] = rec.get("Scenario_ID")
                row[f"{key} clarity"] = rec.get("Clarity_Confidence")
        rows.append(row)
    write_sheet(wb, "matrix_assumptions_by_ref", headers, rows,
                widths=[24] + [26, 10, 14, 12] * len(ref_cols),
                mark_missing_cols=tuple(h for h in headers if h.endswith("clarity")))

    # ---- matrix 3: coverage / missingness ----
    from collections import Counter
    cnt = Counter((g.get("Sector"), g.get("Missingness_Status")) for g in gaps)
    sectors = sorted({g.get("Sector") for g in gaps})
    statuses = sorted({g.get("Missingness_Status") for g in gaps})
    headers = ["Sector"] + statuses
    rows = []
    for s in sectors:
        row = {"Sector": s}
        for st in statuses:
            row[st] = cnt.get((s, st), 0)
        rows.append(row)
    write_sheet(wb, "matrix_coverage_missingness", headers, rows,
                widths=[18] + [14] * len(statuses))

    # ---- matrix 4: comparability overview from comparison workbook ----
    headers = ["Comparison_Topic", "Reference_ID", "Scenario_ID",
               "Comparability_Status", "Key_Difference", "Mock"]
    rows = [{h: c.get(h) for h in headers} for c in cmps]
    write_sheet(wb, "matrix_comparability", headers, rows,
                widths=[26, 12, 14, 18, 50, 8],
                mark_missing_cols=("Comparability_Status",))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    wb.save(OUT)
    print("Wrote", os.path.relpath(OUT, os.path.dirname(ROOT)))


if __name__ == "__main__":
    main()
