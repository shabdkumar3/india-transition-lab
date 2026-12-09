"""
Wrapper script to run experiment configs (Step 16).
"""

from __future__ import annotations

import os
import sys

# Ensure project root is in Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, os.path.join(project_root, "src"))

from steel_model.run import run_experiment

if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] != "--config":
        print("Usage: python scripts/run_experiment.py --config <path>")
        sys.exit(1)

    config_path = sys.argv[2]
    try:
        path = run_experiment(config_path)
        print(f"\n[Success] Experiment results saved to: {path}")
    except Exception as exc:
        print(f"\n[Error] Experiment execution FAILED: {exc}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
