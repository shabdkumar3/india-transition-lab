"""
check_cache_freshness.py — cache-integrity guard for unified-frontend/public/static-runs/.

Addresses the "the static cache can silently go stale after a model fix and
nobody notices" failure mode found 2026-12-14 (cement's canonical cache was
off by up to 2x after a config fix was never followed by a rebake). This
script computes a hash of every file that can change a sector's model
output, compares it against the hash stamped into each canonical static
file by rebake_canonical.py, and reports which ones are now stale.

This is NOT automatic invalidation at request time (that would need the
backend to compute and return its own config hash on every response, a
larger change left for a future session — see RESEARCH_SYSTEM_PLAN.md).
This IS the "explicit regeneration command" + "automated regression test"
layer: run it before every deploy, or wire it into CI.

Usage:
    python scripts/check_cache_freshness.py            # report only
    python scripts/check_cache_freshness.py --strict    # exit 1 if any stale
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATIC_DIR = ROOT / "unified-frontend" / "public" / "static-runs"

# Every file whose content can change a sector's canonical model output.
# Keep in sync with combined_backend.py's actual imports.
SECTOR_SOURCE_FILES: dict[str, list[str]] = {
    "steel": [
        "steel-transition-model/src/steel_model/optimization/model.py",
        "steel-transition-model/src/steel_model/optimization/constraints.py",
        "steel-transition-model/src/steel_model/run.py",
        "steel-transition-model/webapp/app/main.py",
        "steel-transition-model/webapp/app/scenarios.py",
    ],
    "cement": [
        "sector-backends/cement_backend_v3.py",
        "sector-backends/configs/cement_config.yaml",
    ],
    "aluminium": [
        "sector-backends/aluminium_backend_v3.py",
        "sector-backends/configs/aluminium_config.yaml",
    ],
    "textile": [
        "sector-backends/textile_backend_v3.py",
        "sector-backends/configs/textile_config.yaml",
    ],
    "fertiliser": [
        "sector-backends/fertiliser_backend_v3.py",
        "sector-backends/configs/fertiliser_config.yaml",
    ],
}


def model_hash(sector: str) -> str:
    h = hashlib.sha256()
    for rel in SECTOR_SOURCE_FILES[sector]:
        p = ROOT / rel
        if not p.exists():
            h.update(f"MISSING:{rel}".encode())
            continue
        h.update(p.read_bytes())
    return h.hexdigest()[:16]


def main() -> int:
    strict = "--strict" in sys.argv
    stale: list[str] = []
    missing_hash: list[str] = []

    current_hashes = {sector: model_hash(sector) for sector in SECTOR_SOURCE_FILES}

    print("Current model hashes:")
    for sector, h in current_hashes.items():
        print(f"  {sector:12s} {h}")
    print()

    for f in sorted(STATIC_DIR.glob("*.json")):
        if f.name == "manifest.json":
            continue
        sector = f.name.split("_")[0]
        if sector not in current_hashes:
            continue
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        stamped = data.get("_model_hash")
        if stamped is None:
            missing_hash.append(f.name)
        elif stamped != current_hashes[sector]:
            stale.append(f.name)

    print(f"Checked {len(list(STATIC_DIR.glob('*.json')))} static files.")
    if missing_hash:
        print(f"\n{len(missing_hash)} files have NO _model_hash stamp (baked before this check existed):")
        for n in missing_hash[:20]:
            print(f"  {n}")
        if len(missing_hash) > 20:
            print(f"  ... and {len(missing_hash) - 20} more")
    if stale:
        print(f"\n{len(stale)} files are STALE (model source changed since bake):")
        for n in stale:
            print(f"  {n}")
        print("\nRun: python scripts/rebake_canonical.py   (canonical 40 only)")
        print("  or regenerate the specific stale sweep files via scripts/prebake_runs.py")
    if not stale and not missing_hash:
        print("\nAll stamped canonical files match current model source. Cache is fresh.")

    if strict and (stale or missing_hash):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
