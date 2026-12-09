"""
STEP 15 — Pathway Explainability & Diagnostics: runner.

Builds transparent diagnostic layer explaining "WHY did the optimizer
choose this pathway?" from actual model results.

Outputs to data/diagnostics/:
- pathway_records.csv/.json     : technology × year records
- technology_shifts.csv/.json   : detected shifts with thresholds
- driver_attributions.csv/.json : evidence-backed drivers per shift
- cost_decomposition.csv/.json  : cost component breakdown
- constraint_pressures.csv/.json: available/used/slack/binding
- crossovers.csv/.json          : cost crossover detection
- narratives.csv/.json          : structured pathway explanations
- vol4_difference_links.csv/.json: Vol.4 differences → diagnostics
- ablation_status.csv/.json     : ablation layer interpretation
- plots/*.png                   : six compact diagnostic plots
"""

from __future__ import annotations

import csv
import json
import os
from typing import Dict, List

from steel_model.diagnostics import (
    PathwayRecords,
    build_pathway_records,
    ShiftThresholds,
    detect_shifts,
    classify_drivers,
    decompose_cost,
    compute_constraint_pressures,
    detect_crossovers,
    generate_narratives,
    narratives_to_csv_rows,
    integrate_vol4_differences,
    links_to_csv_rows,
    interpret_ablation,
    ablation_statuses_to_csv_rows,
    plots,
)
from steel_model.benchmark.engine import BenchmarkEngine
from steel_model.benchmark.vol4_register import Vol4Register
from steel_model.optimization.model import BaselineMILP, load_baseline_inputs


PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_DIR = os.path.join(PROJECT_ROOT, "configs", "optimization")
INTENSITIES_PATH = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml")
OUT = os.path.join(PROJECT_ROOT, "data", "diagnostics")

RUNS = (
    ("control", "baseline.yaml"),
    ("mode_b", "mode_b_dynamic_scrap.yaml"),
    ("diagnostic", "diagnostic_scrap_intensity.yaml"),
)


def _solve(config_name: str):
    cfg = os.path.join(CONFIG_DIR, config_name)
    inputs = load_baseline_inputs(cfg, INTENSITIES_PATH)
    result = BaselineMILP(inputs).solve()
    return inputs, result


def _write_csv(rows: List[dict], path: str, columns: List[str]) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        for r in rows:
            writer.writerow({k: r.get(k) for k in columns})


def _write_json(obj: any, path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, default=str)


def main() -> None:
    os.makedirs(OUT, exist_ok=True)

    print("[step15] Loading Vol.4 register and benchmark engine...")
    register = Vol4Register()
    benchmark_engine = BenchmarkEngine(register)

    # Solve required runs
    runs_data = {}
    for label, cfg in RUNS:
        print(f"[step15] Solving {label} ({cfg})...")
        inputs, result = _solve(cfg)
        runs_data[label] = (inputs, result)
        print(f"         status={result.status_label} objective={result.objective_value}")

    # Get control run (primary for diagnostics)
    ctrl_inputs, ctrl_result = runs_data["control"]
    mode_b_inputs, mode_b_result = runs_data["mode_b"]
    diag_inputs, diag_result = runs_data["diagnostic"]

    # Attempt deployment ablation
    dep_inputs, dep_result = None, None
    try:
        print("[step15] Solving +deployment ablation...")
        dep_inputs, dep_result = _solve("ablation_deployment.yaml")
        print(f"         status={dep_result.status_label}")
    except Exception as exc:
        print(f"         error: {exc}")

    # ---- 1. Technology Pathway Record ----
    print("[step15] Building technology pathway records...")
    pathway_records = build_pathway_records(ctrl_inputs, ctrl_result)
    _write_csv(
        pathway_records.to_csv_rows(),
        os.path.join(OUT, "pathway_records.csv"),
        list(pathway_records.records[0].to_dict().keys()) if pathway_records.records else [],
    )
    _write_json(pathway_records.to_csv_rows(), os.path.join(OUT, "pathway_records.json"))

    # ---- 2. Technology Shift Detection ----
    print("[step15] Detecting technology shifts...")
    thresholds = ShiftThresholds()  # uses documented defaults
    shifts = detect_shifts(pathway_records.records, thresholds)
    shift_rows = [{
        "technology": s.technology,
        "year": s.year,
        "shift_type": s.shift_type,
        "magnitude": s.magnitude,
        "previous_value": s.previous_value,
        "current_value": s.current_value,
        "threshold_used": s.threshold_used,
        "confidence": s.confidence,
    } for s in shifts]
    _write_csv(shift_rows, os.path.join(OUT, "technology_shifts.csv"),
               ["technology", "year", "shift_type", "magnitude", "previous_value", "current_value", "threshold_used", "confidence"])
    _write_json(shift_rows, os.path.join(OUT, "technology_shifts.json"))

    # ---- 3. Cost Decomposition ----
    print("[step15] Computing cost decomposition...")
    cost_decomp = decompose_cost(ctrl_inputs, ctrl_result)
    cost_rows = []
    for (route, year), decomp in cost_decomp.items():
        row = {"route": route, "year": year}
        row.update(decomp)
        cost_rows.append(row)
    _write_csv(cost_rows, os.path.join(OUT, "cost_decomposition.csv"),
               ["route", "year", "total", "capex", "fom", "vom", "fuel", "resource", "electricity", "carbon",
                "capex_status", "fom_status", "vom_status", "scrap_cost_status"])
    _write_json(cost_rows, os.path.join(OUT, "cost_decomposition.json"))

    # ---- 4. Constraint Pressures ----
    print("[step15] Computing constraint pressures...")
    pressures = compute_constraint_pressures(ctrl_inputs, ctrl_result)
    pressure_rows = []
    for (route, year), pres in pressures.items():
        row = {"route": route, "year": year}
        row.update(pres)
        pressure_rows.append(row)
    _write_csv(pressure_rows, os.path.join(OUT, "constraint_pressures.csv"),
               ["route", "year", "capacity_available", "capacity_used", "capacity_slack", "capacity_pressure", "capacity_binding",
                "deployment_available", "deployment_used", "deployment_slack", "deployment_pressure", "deployment_binding",
                "scrap_available", "scrap_used", "scrap_slack", "scrap_pressure", "scrap_binding",
                "resource_pressure", "emission_pressure", "learning_effect"])
    _write_json(pressure_rows, os.path.join(OUT, "constraint_pressures.json"))

    # ---- 5. Driver Attribution ----
    print("[step15] Classifying drivers for shifts...")
    driver_rows = []
    for shift in shifts:
        drivers = classify_drivers(
            shift, ctrl_inputs, ctrl_result, cost_decomp, pressures, pathway_records.records
        )
        for d in drivers:
            driver_rows.append({
                "technology": shift.technology,
                "year": shift.year,
                "shift_type": shift.shift_type,
                "driver": d.driver,
                "evidence": d.evidence,
                "confidence": d.confidence,
                "supporting_data": json.dumps(d.supporting_data),
            })
    _write_csv(driver_rows, os.path.join(OUT, "driver_attributions.csv"),
               ["technology", "year", "shift_type", "driver", "evidence", "confidence", "supporting_data"])
    _write_json(driver_rows, os.path.join(OUT, "driver_attributions.json"))

    # ---- 6. Cost Crossovers ----
    print("[step15] Detecting cost crossovers...")
    crossovers = detect_crossovers(ctrl_inputs, ctrl_result)
    crossover_rows = [{
        "route_a": c.route_a,
        "route_b": c.route_b,
        "crossover_year": c.crossover_year,
        "cost_a_before": c.cost_a_before,
        "cost_b_before": c.cost_b_before,
        "cost_a_after": c.cost_a_after,
        "cost_b_after": c.cost_b_after,
        "direction": c.direction,
        "status": c.status,
        "limitation": c.limitation,
    } for c in crossovers]
    _write_csv(crossover_rows, os.path.join(OUT, "crossovers.csv"),
               ["route_a", "route_b", "crossover_year", "cost_a_before", "cost_b_before", "cost_a_after", "cost_b_after", "direction", "status", "limitation"])
    _write_json(crossover_rows, os.path.join(OUT, "crossovers.json"))

    # ---- 7. Pathway Narratives ----
    print("[step15] Generating pathway narratives...")
    narratives = generate_narratives(ctrl_inputs, ctrl_result, shifts)
    _write_csv(narratives_to_csv_rows(narratives), os.path.join(OUT, "narratives.csv"),
               ["technology", "year", "change_type", "share_change", "associated_drivers", "active_constraints", "limiting_data", "interpretation_status"])
    _write_json([n.to_dict() for n in narratives], os.path.join(OUT, "narratives.json"))

    # ---- 8. Vol.4 Difference Integration ----
    print("[step15] Linking Vol.4 differences to diagnostics...")
    # Build benchmark table for control run
    bench_rows = benchmark_engine.build_table(ctrl_inputs, ctrl_result, run_label="control")
    vol4_links = integrate_vol4_differences(bench_rows, pathway_records, ctrl_inputs, ctrl_result)
    _write_csv(links_to_csv_rows(vol4_links), os.path.join(OUT, "vol4_difference_links.csv"),
               ["metric", "year", "scenario", "model_value", "vol4_value", "difference_pct", "comparison_status",
                "associated_drivers", "limiting_data", "active_constraints", "interpretation"])
    _write_json(links_to_csv_rows(vol4_links), os.path.join(OUT, "vol4_difference_links.json"))

    # ---- 9. Ablation Interpretation ----
    print("[step15] Interpreting ablation layers...")
    ablation_statuses = interpret_ablation(
        ctrl_inputs, ctrl_result,
        mode_b_inputs, mode_b_result,
        dep_inputs, dep_result,
        learning_enabled=False,
    )
    _write_csv(ablation_statuses_to_csv_rows(ablation_statuses), os.path.join(OUT, "ablation_status.csv"),
               ["layer", "implemented", "functional", "status_text", "evidence", "limiting_factors"])
    _write_json(ablation_statuses_to_csv_rows(ablation_statuses), os.path.join(OUT, "ablation_status.json"))

    # ---- 10. Diagnostic Plots ----
    print("[step15] Generating diagnostic plots...")
    plots_dir = os.path.join(OUT, "plots")
    plots.plot_technology_shares(pathway_records, os.path.join(plots_dir, "technology_shares.png"))
    plots.plot_capacity_changes(pathway_records, os.path.join(plots_dir, "capacity_changes.png"))
    plots.plot_effective_costs(pathway_records, os.path.join(plots_dir, "effective_costs.png"))
    plots.plot_constraint_pressures(pathway_records, os.path.join(plots_dir, "constraint_pressures.png"))
    plots.plot_vol4_comparison(vol4_links, os.path.join(plots_dir, "vol4_comparison.png"))
    # Sensitivity tornado would need sensitivity results
    plots.plot_sensitivity_tornado({}, os.path.join(plots_dir, "sensitivity_tornado.png"))
    print(f"[step15] Plots written to {plots_dir}/")

    # ---- Summary ----
    print(json.dumps({
        "pathway_records": len(pathway_records.records),
        "technology_shifts": len(shifts),
        "cost_decomposition_rows": len(cost_rows),
        "constraint_pressures": len(pressure_rows),
        "driver_attributions": len(driver_rows),
        "crossovers": len(crossovers),
        "narratives": len(narratives),
        "vol4_links": len(vol4_links),
        "ablation_layers": len(ablation_statuses),
    }, indent=2))


if __name__ == "__main__":
    main()