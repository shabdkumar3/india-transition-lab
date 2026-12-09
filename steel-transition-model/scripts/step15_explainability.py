"""
STEP 15 — Pathway explainability and diagnostics runner.
"""

from __future__ import annotations

import os

from steel_model.optimization.model import BaselineMILP, load_baseline_inputs
from steel_model.explainability import (
    generate_technology_diagnostics,
    detect_technology_shifts,
    run_constraint_diagnostics,
    run_crossover_analysis,
    generate_pathway_events,
    generate_benchmark_diagnostics,
    export_explainability_results,
    generate_explainability_plots,
)

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASELINE_CONFIG = os.path.join(PROJECT_ROOT, "configs", "optimization", "baseline.yaml")
INTENSITIES_PATH = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml")
BENCHMARK_DIR = os.path.join(PROJECT_ROOT, "data", "benchmark")
OUT_DIR = os.path.join(PROJECT_ROOT, "data", "explainability")
ARTIFACTS_DIR = r"C:\Users\vishe\.gemini\antigravity\brain\54dd158c-b552-466d-ab18-1206d414b95d"


def main() -> None:
    print("[step15] loading baseline inputs and solving...")
    inputs = load_baseline_inputs(BASELINE_CONFIG, INTENSITIES_PATH)
    res = BaselineMILP(inputs).solve()
    print(f"         status={res.status_label} objective={res.objective_value:.4f}")

    print("[step15] running technology diagnostics...")
    diagnostics = generate_technology_diagnostics(inputs, res)

    print("[step15] running technology shift detection...")
    shifts = detect_technology_shifts(inputs, res)

    print("[step15] running constraint diagnostics...")
    constraints = run_constraint_diagnostics(inputs, res)

    print("[step15] running cost crossover analysis (BF-BOF vs NG-DRI-EAF)...")
    crossovers = run_crossover_analysis(inputs, "BF-BOF", "NG-DRI-EAF")

    print("[step15] running pathway events interpreter...")
    events = generate_pathway_events(shifts, constraints)

    print("[step15] linking Vol.4 benchmark diagnostics...")
    benchmarks = generate_benchmark_diagnostics(inputs, BENCHMARK_DIR)

    print("[step15] exporting explainability results...")
    export_explainability_results(
        diagnostics, shifts, constraints, crossovers, events, benchmarks, OUT_DIR
    )

    print("[step15] generating compact plots...")
    generate_explainability_plots(
        diagnostics, shifts, constraints, crossovers, benchmarks, OUT_DIR, ARTIFACTS_DIR
    )
    print("[step15] done!")


if __name__ == "__main__":
    main()
