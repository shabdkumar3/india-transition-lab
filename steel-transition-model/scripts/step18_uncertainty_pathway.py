"""
STEP 18 — UNCERTAINTY-BOUNDED PATHWAY STUDY: runner.

Determines how the three remaining unresolved empirical parameters
(scrap-EAF scrap intensity, Coal-DRI-IF DRI charge ratio, existing fleet)
affect pathway conclusions under the Vol.4-consistent Mode B policy
scenarios (CPS / NZS).

Outputs to data/uncertainty/:
- pathway_scenarios.csv            : flattened per-scenario key-year records
- pathway_scenarios.json           : full nested scenario records
- robustness_metrics.json          : metrics + question answers A-F
- plots/*.png                      : technology_range, h2_range, co2_range,
                                     investment_range, cost_range

Science contract: no parameter is frozen; scenario constructions carry
explicit provenance; the official Mode A baseline is re-verified, never
modified; no new MILP mathematics, no ML, no Vol.4 changes, no carbon
price, no new policy constraints.
"""

from __future__ import annotations

import json
import os
import time

from steel_model.optimization.model import BaselineMILP, load_baseline_inputs
from steel_model.uncertainty.pathway import (
    PathwayScenarioEngine,
    answer_study_questions,
    compute_robustness_metrics,
    export_results,
    generate_pathway_plots,
    verify_control_baselines,
)
from steel_model.uncertainty.pathway import (
    BASELINE_CONFIG,
    FROZEN_BASELINE_OBJECTIVE,
    INTENSITIES_PATH,
    PATHWAY_REGISTRY_PATH,
)

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(PROJECT_ROOT, "data", "uncertainty")
PLOTS = os.path.join(OUT, "plots")


def verify_baseline() -> float:
    """Re-verify the official Mode A baseline without touching its config."""
    inputs = load_baseline_inputs(BASELINE_CONFIG, INTENSITIES_PATH)
    res = BaselineMILP(inputs).solve()
    assert res.status == 0, f"Baseline not optimal: {res.status_label}: {res.message}"
    assert abs(res.objective_value - FROZEN_BASELINE_OBJECTIVE) / FROZEN_BASELINE_OBJECTIVE < 1e-9, (
        f"Baseline drifted: {res.objective_value}"
    )
    return res.objective_value


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(PLOTS, exist_ok=True)

    print("[step18] Re-verifying official Mode A baseline (must stay 506,663.0862 M USD)...")
    baseline_obj = verify_baseline()
    print(f"         baseline objective = {baseline_obj}")

    print(f"[step18] Loading pathway uncertainty registry: {os.path.basename(PATHWAY_REGISTRY_PATH)}")
    engine = PathwayScenarioEngine()

    print("[step18] Running uncertainty-bounded scenario matrix (CPS x NZS, "
          "2 scrap x 2 DRI x 3 fleet = 12 scenarios per policy + controls)...")
    t0 = time.time()
    results = engine.run_matrix()
    print(f"         {len(results)} runs completed in {time.time() - t0:.2f}s")

    print("[step18] Verifying CONTROL runs reproduce the official baseline...")
    control_objs = verify_control_baselines(results)
    for sid, obj in control_objs.items():
        print(f"         {sid} = {obj}")

    print("[step18] Computing robustness metrics...")
    metrics = compute_robustness_metrics(results)

    print("[step18] Answering study questions A-F...")
    answers = answer_study_questions(results, metrics)

    print("[step18] Exporting CSV/JSON + generating plots...")
    export_results(results, metrics, answers, OUT)
    generate_pathway_plots(results, PLOTS)

    # Console summary
    feas = sum(1 for r in results.values() if r["solver_status"] == 0)
    print(f"         feasible: {feas}/{len(results)}")
    for tech, st in metrics["technology_stats"].items():
        if st["n_feasible_scenarios"]:
            print(
                f"         {tech:14s} presence={st['presence_frequency']:.2f} "
                f"share mean={st['share_mean']:.3f} "
                f"(min {st['share_min']:.3f}, max {st['share_max']:.3f})"
            )
    print("\n[step18] Answers A-F:")
    print(json.dumps(answers, indent=2, default=str))

    print(f"\n[step18] Outputs written to {OUT}/")
    print("Done.")


if __name__ == "__main__":
    main()
