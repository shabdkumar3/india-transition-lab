# -*- coding: utf-8 -*-
"""
validate_workbook.py — Structural and referential validation for the
reference_data_workflow workbooks.

Run:  python reference_data_workflow/scripts/validate_workbook.py
Exit code 0 = all PASS, 1 = at least one FAIL.
"""
import os
import sys

from openpyxl import load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)          # reference_data_workflow/
REPO = os.path.dirname(ROOT)          # D:\niti

REQUIRED_FILES = [
    "source_register.xlsx", "scenario_register.xlsx", "data_extraction.xlsx",
    "assumption_comparison.xlsx", "gap_register.xlsx", "research_matrix.xlsx",
]

REQUIRED_SHEETS = {
    "source_register.xlsx": ["references"],
    "scenario_register.xlsx": ["scenarios"],
    "data_extraction.xlsx": ["quant_observations", "qual_observations",
                             "assumptions", "evidence", "model_mapping"],
    "assumption_comparison.xlsx": ["assumption_comparison"],
    "gap_register.xlsx": ["gap_register"],
    "research_matrix.xlsx": ["research_matrix"],
}

REQUIRED_HEADERS = {
    "source_register.xlsx|references": ["Reference_ID", "Full_Title", "Original_URL",
                                        "Local_File_Path", "Download_Status",
                                        "Content_Review_Status", "Review_Status"],
    "scenario_register.xlsx|scenarios": ["Scenario_ID", "Reference_ID",
                                         "Original_Scenario_Name", "Review_Status"],
    "data_extraction.xlsx|quant_observations": ["Observation_ID", "Reference_ID",
                                                "Scenario_ID", "Original_Value",
                                                "Original_Unit", "Normalized_Value",
                                                "Normalized_Unit", "Mock"],
    "data_extraction.xlsx|qual_observations": ["Qual_ID", "Reference_ID",
                                               "Scenario_ID", "Mock"],
    "data_extraction.xlsx|assumptions": ["Assumption_ID", "Reference_ID",
                                         "Scenario_ID", "Clarity_Confidence", "Mock"],
    "data_extraction.xlsx|evidence": ["Evidence_ID", "Reference_ID",
                                      "Linked_IDs", "Verification_Status", "Mock"],
    "data_extraction.xlsx|model_mapping": ["Mapping_ID", "Linked_IDs", "Evidence_ID",
                                           "Mapping_Status", "Mock"],
    "assumption_comparison.xlsx|assumption_comparison": ["Comparison_ID", "Reference_ID",
                                                         "Scenario_ID",
                                                         "Comparability_Status", "Mock"],
    "gap_register.xlsx|gap_register": ["Gap_ID", "Related_Reference_IDs",
                                       "Related_Scenario_IDs", "Missingness_Status",
                                       "Evidence_For_Gap", "Mock"],
    "research_matrix.xlsx|research_matrix": ["Matrix_ID", "Reference_ID", "Scenario_ID",
                                             "Observation_Assumption_ID",
                                             "Comparability_Status",
                                             "Missingness_Marking"],
}

DL_STATUSES_VALID = {"Downloaded", "Link-only", "Download failed",
                     "Not yet checked", "Access restricted", "Internal file"}
REVIEW_STATUS_VALID = {"Needs review", "In review", "Reviewed"}
MISSINGNESS_VALID = {"Reported", "Not reported", "Unclear", "Not applicable",
                     "Not represented", "Needs review"}
COMPARABILITY_VALID = {"Comparable", "Partially comparable", "Not comparable",
                       "Needs review"}
MOCK_VALID = {"MOCK", "REAL"}


class Report:
    def __init__(self):
        self.errors = []
        self.checks = 0

    def check(self, cond, msg):
        self.checks += 1
        if not cond:
            self.errors.append(msg)

    def finish(self):
        print("=" * 72)
        if self.errors:
            print(f"VALIDATION FAILED — {len(self.errors)} error(s) "
                  f"across {self.checks} checks:")
            for e in self.errors:
                print("  FAIL:", e)
            print("=" * 72)
            sys.exit(1)
        print(f"VALIDATION PASSED — {self.checks} checks, no errors.")
        print("=" * 72)
        sys.exit(0)


def load(fname):
    path = os.path.join(ROOT, fname)
    wb = load_workbook(path, data_only=True)
    return wb


def rows_of(ws, n_cols):
    """Return (rows, headers); rows are dicts keyed by header."""
    headers = [c.value for c in next(ws.iter_rows(min_row=1, max_row=1, max_col=n_cols))]
    out = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        if all(v is None for v in row):
            continue
        out.append({h: row[i] if i < len(row) else None
                    for i, h in enumerate(headers)})
    return out, headers


def main():
    rep = Report()

    # ---- 1. files exist ----
    for f in REQUIRED_FILES:
        rep.check(os.path.isfile(os.path.join(ROOT, f)), f"missing file: {f}")

    # ---- 2/3. sheets + headers ----
    workbooks = {}
    for f in REQUIRED_FILES:
        if not os.path.isfile(os.path.join(ROOT, f)):
            continue
        try:
            workbooks[f] = load(f)
        except Exception as e:
            rep.check(False, f"{f}: cannot open ({e})")
            continue
        wb = workbooks[f]
        for s in REQUIRED_SHEETS[f]:
            rep.check(s in wb.sheetnames, f"{f}: missing sheet '{s}'")

    def get(f, s):
        wb = workbooks.get(f)
        if wb is None or s not in wb.sheetnames:
            return None, None
        return rows_of(wb[s], wb[s].max_column)

    for key, req in REQUIRED_HEADERS.items():
        f, s = key.split("|")
        _, headers = get(f, s)
        if headers is None:
            continue
        for h in req:
            rep.check(h in headers, f"{f}[{s}]: missing required column '{h}'")

    refs, _ = get("source_register.xlsx", "references")
    scens, _ = get("scenario_register.xlsx", "scenarios")
    quant, _ = get("data_extraction.xlsx", "quant_observations")
    qual, _ = get("data_extraction.xlsx", "qual_observations")
    assum, _ = get("data_extraction.xlsx", "assumptions")
    evid, _ = get("data_extraction.xlsx", "evidence")
    maps, _ = get("data_extraction.xlsx", "model_mapping")
    cmps, _ = get("assumption_comparison.xlsx", "assumption_comparison")
    gaps, _ = get("gap_register.xlsx", "gap_register")
    mats, _ = get("research_matrix.xlsx", "research_matrix")

    # ---- 4/5. ID presence + uniqueness ----
    def uniq(records, key, label):
        ids = [r.get(key) for r in records]
        rep.check(all(i for i in ids), f"{label}: rows missing {key}")
        seen, dups = set(), set()
        for i in ids:
            if i in seen:
                dups.add(i)
            seen.add(i)
        rep.check(not dups, f"{label}: duplicate {key} values: {sorted(dups)}")
        return set(i for i in ids if i)

    ref_ids = uniq(refs, "Reference_ID", "source_register")
    scen_ids = uniq(scens, "Scenario_ID", "scenario_register")
    uniq(quant, "Observation_ID", "quant_observations")
    uniq(qual, "Qual_ID", "qual_observations")
    uniq(assum, "Assumption_ID", "assumptions")
    uniq(evid, "Evidence_ID", "evidence")
    uniq(maps, "Mapping_ID", "model_mapping")
    uniq(cmps, "Comparison_ID", "assumption_comparison")
    uniq(gaps, "Gap_ID", "gap_register")
    uniq(mats, "Matrix_ID", "research_matrix")

    # ---- 6. scenarios -> known reference ----
    for r in scens:
        rep.check(r.get("Reference_ID") in ref_ids,
                  f"scenario {r.get('Scenario_ID')}: unknown Reference_ID "
                  f"'{r.get('Reference_ID')}'")

    # ---- 7. extracted records -> known reference/scenario ----
    obs_ids = set()
    for recs, idk, label in [(quant, "Observation_ID", "quant_observations"),
                             (qual, "Qual_ID", "qual_observations"),
                             (assum, "Assumption_ID", "assumptions")]:
        for r in recs:
            rep.check(r.get("Reference_ID") in ref_ids,
                      f"{label} {r.get(idk)}: unknown Reference_ID "
                      f"'{r.get('Reference_ID')}'")
            sid = r.get("Scenario_ID")
            if sid not in (None, "", "N/A"):
                rep.check(sid in scen_ids,
                          f"{label} {r.get(idk)}: unknown Scenario_ID '{sid}'")
            obs_ids.add(r.get(idk))

    # ---- 8. evidence -> reference + known observation/assumption ----
    for r in evid:
        rep.check(r.get("Reference_ID") in ref_ids,
                  f"evidence {r.get('Evidence_ID')}: unknown Reference_ID "
                  f"'{r.get('Reference_ID')}'")
        linked = str(r.get("Linked_IDs") or "")
        for lid in [x.strip() for x in linked.replace(";", ",").split(",") if x.strip()]:
            rep.check(lid in obs_ids,
                      f"evidence {r.get('Evidence_ID')}: linked ID '{lid}' not a "
                      f"known observation/assumption")

    # ---- 9. model mappings -> known observation/assumption ----
    evid_ids = {r.get("Evidence_ID") for r in evid}
    for r in maps:
        linked = str(r.get("Linked_IDs") or "")
        for lid in [x.strip() for x in linked.replace(";", ",").split(",") if x.strip()]:
            rep.check(lid in obs_ids,
                      f"mapping {r.get('Mapping_ID')}: linked ID '{lid}' not known")
        eid = r.get("Evidence_ID")
        if eid not in (None, "", "N/A"):
            rep.check(eid in evid_ids,
                      f"mapping {r.get('Mapping_ID')}: unknown Evidence_ID '{eid}'")

    # ---- 10. controlled vocabularies ----
    for r in refs:
        rep.check(r.get("Download_Status") in DL_STATUSES_VALID,
                  f"{r.get('Reference_ID')}: invalid Download_Status "
                  f"'{r.get('Download_Status')}'")
        rep.check(r.get("Review_Status") in REVIEW_STATUS_VALID,
                  f"{r.get('Reference_ID')}: invalid Review_Status "
                  f"'{r.get('Review_Status')}'")
    for r in gaps:
        rep.check(r.get("Missingness_Status") in MISSINGNESS_VALID,
                  f"{r.get('Gap_ID')}: invalid Missingness_Status "
                  f"'{r.get('Missingness_Status')}'")
    for r in cmps:
        rep.check(r.get("Comparability_Status") in COMPARABILITY_VALID,
                  f"{r.get('Comparison_ID')}: invalid Comparability_Status "
                  f"'{r.get('Comparability_Status')}'")
    for r in mats:
        rep.check(r.get("Comparability_Status") in COMPARABILITY_VALID,
                  f"{r.get('Matrix_ID')}: invalid Comparability_Status")
        rep.check(r.get("Missingness_Marking") in MISSINGNESS_VALID,
                  f"{r.get('Matrix_ID')}: invalid Missingness_Marking")

    # ---- 11. quant values need units or explicit no-unit reason ----
    for r in quant:
        if r.get("Original_Value") not in (None, "", "NOT REPORTED"):
            rep.check(r.get("Original_Unit") not in (None, ""),
                      f"{r.get('Observation_ID')}: numeric value without unit")
        if r.get("Normalized_Value") not in (None, ""):
            rep.check(r.get("Normalized_Unit") not in (None, ""),
                      f"{r.get('Observation_ID')}: normalized value without unit")
            rep.check(str(r.get("Conversion_Method_Rationale") or "").strip() != "",
                      f"{r.get('Observation_ID')}: normalized value without "
                      f"conversion method")

    # ---- 12/13. comparisons preserve source identity; gaps need evidence ----
    for r in cmps:
        rep.check(r.get("Reference_ID") in ref_ids,
                  f"{r.get('Comparison_ID')}: unknown Reference_ID")
        rep.check(r.get("Scenario_ID") in scen_ids,
                  f"{r.get('Comparison_ID')}: unknown Scenario_ID")
    for r in gaps:
        has_ref = str(r.get("Related_Reference_IDs") or "").strip() != ""
        has_evid = str(r.get("Evidence_For_Gap") or "").strip() != ""
        rep.check(has_ref and has_evid,
                  f"{r.get('Gap_ID')}: gap record needs related references and "
                  f"supporting evidence (or explicit review requirement)")

    # ---- 14. no silent mixing: matrix rows must name a single ref+scenario ----
    for r in mats:
        rep.check(r.get("Reference_ID") in ref_ids,
                  f"{r.get('Matrix_ID')}: unknown Reference_ID in matrix")
        rep.check(r.get("Scenario_ID") in scen_ids,
                  f"{r.get('Matrix_ID')}: unknown Scenario_ID in matrix")
        oid = r.get("Observation_Assumption_ID")
        rep.check(oid in obs_ids,
                  f"{r.get('Matrix_ID')}: matrix cell '{oid}' does not link to a "
                  f"known observation/assumption")

    # ---- 15. mock rows visibly labelled ----
    for recs, idk in [(quant, "Observation_ID"), (qual, "Qual_ID"),
                      (assum, "Assumption_ID"), (evid, "Evidence_ID"),
                      (maps, "Mapping_ID"), (cmps, "Comparison_ID"),
                      (gaps, "Gap_ID")]:
        for r in recs:
            rep.check(r.get("Mock") in MOCK_VALID,
                      f"{r.get(idk)}: Mock column must be MOCK or REAL")

    # ---- 16. source register: downloaded paths resolve; status distinction ----
    for r in refs:
        st = r.get("Download_Status")
        local = str(r.get("Local_File_Path") or "").strip()
        if st == "Downloaded":
            rep.check(local != "", f"{r.get('Reference_ID')}: Downloaded but no "
                                   f"Local_File_Path")
            if local:
                p1 = os.path.join(ROOT, local)
                p2 = os.path.join(REPO, local)
                rep.check(os.path.isfile(p1) or os.path.isfile(p2),
                          f"{r.get('Reference_ID')}: local path does not exist: {local}")
        if st == "Link-only":
            rep.check(str(r.get("Original_URL") or "").startswith("http"),
                      f"{r.get('Reference_ID')}: Link-only but no URL")
            rep.check(str(r.get("Content_Review_Status")) == "Not reviewed",
                      f"{r.get('Reference_ID')}: Link-only source must remain "
                      f"'Not reviewed' until the file is obtained")
        if st == "Internal file":
            repo_path = str(r.get("Repo_Relative_Path_Original") or "").strip()
            rep.check(repo_path != "" and os.path.isfile(os.path.join(REPO, repo_path)),
                      f"{r.get('Reference_ID')}: Internal file path not found in repo: "
                      f"{repo_path}")

    # ---- 17. register distinguishes checked vs unchecked ----
    for r in refs:
        st, rev = r.get("Download_Status"), r.get("Content_Review_Status")
        if st in ("Link-only", "Not yet checked", "Download failed"):
            rep.check(rev == "Not reviewed",
                      f"{r.get('Reference_ID')}: unchecked candidate must be "
                      f"'Not reviewed'")
        if st == "Internal file":
            rep.check(str(r.get("Repo_Relative_Path_Original") or "").strip() != "",
                      f"{r.get('Reference_ID')}: internal file should record its "
                      f"repo-relative path")

    rep.finish()


if __name__ == "__main__":
    main()
