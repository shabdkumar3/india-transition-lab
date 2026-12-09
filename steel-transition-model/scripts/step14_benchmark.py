"""
STEP 14 — Vol.4 benchmark reconstruction & consistency assessment: runner.

Solves the three Step 13 runs (control baseline, Mode B dynamic scrap,
diagnostic scrap-intensity) plus the +deployment ablation config, then
produces into data/benchmark/:

  - v4_benchmark.csv / .json   : machine-readable comparison table (ours vs
                                 Vol.4) for every run label
  - attribution.csv            : evidence-backed drivers for each MATERIAL
                                 DIFFERENCE
  - ablation.csv / .json       : one-layer-at-a-time ablation analysis
  - plots/*.png                : five compact plots

Hard rules (Step 14 §19, §21): differences are REPORTED, never silently
reconciled; nothing is fabricated; Vol.4 is never modified.
"""

from __future__ import annotations

import csv
import json
import os
from collections import Counter
from typing import Dict

from steel_model.benchmark.ablation import (
    build_ablation,
    to_csv as ablation_to_csv,
    to_json as ablation_to_json,
)
from steel_model.benchmark.attribution import attribution_table
from steel_model.benchmark.engine import BenchmarkEngine
from steel_model.benchmark import plots
from steel_model.benchmark.vol4_register import Vol4Register
from steel_model.optimization.model import BaselineMILP, load_baseline_inputs

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_DIR = os.path.join(PROJECT_ROOT, "configs", "optimization")
INTENSITIES_PATH = os.path.join(PROJECT_ROOT, "configs", "resources", "steel_intensities.yaml")
OUT = os.path.join(PROJECT_ROOT, "data", "benchmark")

RUNS = (
    ("control", "baseline.yaml"),
    ("mode_b", "mode_b_dynamic_scrap.yaml"),
    ("diagnostic", "diagnostic_scrap_intensity.yaml"),
)

ATTRIBUTION_COLUMNS = [
    "metric", "year", "scenario", "ours", "vol4",
    "difference_description", "driver", "evidence", "confidence",
]


def _solve(config_name: str):
    cfg = os.path.join(CONFIG_DIR, config_name)
    inputs = load_baseline_inputs(cfg, INTENSITIES_PATH)
    result = BaselineMILP(inputs).solve()
    return inputs, result


def _write_attribution_csv(rows: list, path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=ATTRIBUTION_COLUMNS)
        writer.writeheader()
        for r in rows:
            writer.writerow({k: r.get(k) for k in ATTRIBUTION_COLUMNS})


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    register = Vol4Register()
    engine = BenchmarkEngine(register)

    runs: Dict[str, tuple] = {}
    for label, cfg in RUNS:
        print(f"[step14] solving {label} ({cfg}) ...")
        inputs, result = _solve(cfg)
        runs[label] = (inputs, result)
        print(f"         status={result.status_label} objective={result.objective_value}")

    # +deployment ablation layer (Step 14 §13 finding: INFEASIBLE without
    # route-level existing capacity).
    print("[step14] solving +deployment ablation layer ...")
    d_inputs, d_result = None, None
    try:
        d_inputs, d_result = _solve("ablation_deployment.yaml")
        print(f"         status={d_result.status_label}")
    except Exception as exc:  # noqa: BLE001
        print(f"         error: {exc}")

    # ---- comparison table (all run labels) ----------------------------
    all_rows = []
    for label, (inputs, result) in runs.items():
        all_rows.extend(engine.build_table(inputs, result, run_label=label))
    engine.to_csv(all_rows, os.path.join(OUT, "v4_benchmark.csv"))
    engine.to_json(all_rows, os.path.join(OUT, "v4_benchmark.json"))
    print(f"[step14] comparison rows: {len(all_rows)}")

    # ---- difference attribution ---------------------------------------
    att = attribution_table(all_rows)
    _write_attribution_csv(att, os.path.join(OUT, "attribution.csv"))
    print(f"[step14] attribution rows: {len(att)}")

    # ---- ablation -----------------------------------------------------
    ablation_rows = build_ablation(register, {
        "control": (
            runs["control"][0], runs["control"][1],
            "Step 8/12 control baseline (Mode A)",
        ),
        "scrap": (
            runs["mode_b"][0], runs["mode_b"][1],
            "Mode B dynamic scrap: VACUOUS — Scrap-EAF scrap intensity is null, "
            "so the scrap availability constraint is not binding (mix unchanged)",
        ),
        "deployment": (
            d_inputs, d_result,
            "INFEASIBLE: construction lead times with zero route-level existing "
            "capacity cannot serve 2024 demand (Step 14 §13 finding; needs "
            "existing-fleet data, not a fabrication)",
        ),
        "learning": (
            None, None,
            "DEFERRED: steel-route learning rates are EXTERNAL_PENDING; no rates "
            "are fabricated (Step 14 §13)",
        ),
    })
    ablation_to_csv(ablation_rows, os.path.join(OUT, "ablation.csv"))
    ablation_to_json(ablation_rows, os.path.join(OUT, "ablation.json"))
    print(f"[step14] ablation rows: {len(ablation_rows)}")

    # ---- plots --------------------------------------------------------
    ctrl_inputs, ctrl_result = runs["control"]
    plots_dir = os.path.join(OUT, "plots")
    plots.plot_demand(register, ctrl_inputs, os.path.join(plots_dir, "demand.png"))
    plots.plot_technology_shares(register, ctrl_result, os.path.join(plots_dir, "technology_mix_2070.png"))
    plots.plot_emissions(register, ctrl_inputs, ctrl_result, os.path.join(plots_dir, "co2_intensity.png"))
    plots.plot_h2(register, ctrl_result, os.path.join(plots_dir, "green_h2.png"))
    plots.plot_cost_ablation(ablation_rows, os.path.join(plots_dir, "ablation_cost.png"))
    print("[step14] plots written to data/benchmark/plots/")

    # ---- summary ------------------------------------------------------
    by_status = Counter(r["comparison_status"] for r in all_rows)
    by_sci = Counter(r["scientific_status"] for r in all_rows)
    print(json.dumps({
        "rows": len(all_rows),
        "comparison_status": dict(by_status),
        "scientific_status": dict(by_sci),
        "ablation_layers": len(ablation_rows),
    }, indent=2))


if __name__ == "__main__":
    main()