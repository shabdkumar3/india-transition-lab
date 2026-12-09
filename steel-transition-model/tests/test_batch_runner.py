"""
Tests for the batch experiment runner (Step 16).
"""

from __future__ import annotations

import os
import pytest
import tempfile
import yaml

from steel_model.batch import run_batch

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS_DIR = os.path.join(PROJECT_ROOT, "configs", "runs")


def test_batch_runner_execution():
    """Verify that run_batch executes a list of valid configurations successfully."""
    # Create a temporary batch config yaml
    batch_data = {
        "runs": [
            "configs/runs/mode_a_baseline.yaml",
            "configs/runs/mode_b_scrap.yaml",
        ]
    }
    
    temp_fd, temp_path = tempfile.mkstemp(suffix=".yaml")
    os.close(temp_fd)
    try:
        # Write temporary batch file relative to PROJECT_ROOT
        with open(temp_path, "w", encoding="utf-8") as f:
            yaml.dump(batch_data, f)
            
        # Run batch
        run_batch(temp_path)
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)


def test_batch_runner_aborts_on_invalid_config():
    """Verify that batch runner exits early if any configuration fails validation."""
    batch_data = {
        "runs": [
            "configs/runs/mode_a_baseline.yaml",
            "configs/runs/mode_b_learning_m1.yaml",  # M1 electrolyser learning is enabled in B but triggers validation if exogenous is also active (Wait, learning_m1 is technically valid on its own, let's create an explicitly invalid one here).
        ]
    }
    
    # Let's create a custom invalid config
    invalid_cfg_data = {
        "base_config": "configs/optimization/baseline.yaml",
        "overrides": {
            "mode": "MODE_A",
            "use_endogenous_learning": True  # Blocked in Mode A
        }
    }
    
    temp_fd, temp_path = tempfile.mkstemp(suffix=".yaml")
    os.close(temp_fd)
    
    temp_fd2, temp_invalid_cfg_path = tempfile.mkstemp(suffix=".yaml", dir=RUNS_DIR)
    os.close(temp_fd2)

    try:
        with open(temp_invalid_cfg_path, "w", encoding="utf-8") as f:
            yaml.dump(invalid_cfg_data, f)

        # Batch pointing to it
        batch_data["runs"].append(f"configs/runs/{os.path.basename(temp_invalid_cfg_path)}")
        
        with open(temp_path, "w", encoding="utf-8") as f:
            yaml.dump(batch_data, f)
            
        # Expect SystemExit due to validation failure
        with pytest.raises(SystemExit):
            run_batch(temp_path)
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        if os.path.exists(temp_invalid_cfg_path):
            os.remove(temp_invalid_cfg_path)
