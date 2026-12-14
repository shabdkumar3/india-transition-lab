"""
rebake_canonical.py — regenerate ONLY the 40 canonical static-runs files
(5 sectors x 2 scenarios x 4 demand models) against the live deployed
backend, preserving the EXACT existing on-disk JSON schema (no trimming
change — some of prebake_runs.py's current output was pre-trim-refactor
and this script intentionally matches what's on disk today, to avoid a
format regression while fixing the underlying stale-value bug).

Root cause this fixes: prebake_runs.py skips any file that already exists
on disk ("if out_path.exists(): return ... cached"), so after model/config
fixes landed in the backend code, the committed static JSON was NEVER
regenerated. cement_CPS_niti.json was serving 703.22 Mt (stale) while the
live solver now correctly returns 614.68 Mt for the same canonical inputs.

Run: python scripts/rebake_canonical.py
"""
import asyncio, json, os, sys
from pathlib import Path
import httpx

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_cache_freshness import model_hash

BACKEND = os.environ.get("BACKEND_URL", "https://itl-backend-20sh.onrender.com")
OUT_DIR = Path(__file__).resolve().parents[1] / "unified-frontend" / "public" / "static-runs"

SCENARIOS = ["CPS", "NZS"]
DEMAND_KEYS = ["niti", "model_fitted", "india_policy", "international"]

STEEL_ANCHORS = {
    "niti":          {"2024": 144.29, "2050": 624.0,  "2070": 821.0},
    "model_fitted":  {"2024": 144.8,  "2030": 193.1,  "2035": 241.5, "2040": 297.0,
                      "2050": 423.5,  "2060": 554.2,  "2070": 668.6},
    "india_policy":  {"2024": 144.0,  "2030": 222.0,  "2035": 280.0, "2040": 332.0,
                      "2050": 458.0,  "2060": 524.0,  "2070": 580.0},
    "international": {"2024": 144.0,  "2030": 196.0,  "2035": 246.0, "2040": 296.0,
                      "2050": 392.0,  "2060": 455.0,  "2070": 496.0},
}

SECTORS = {
    "steel":      ("steel",      True),
    "cement":     ("cement",     False),
    "aluminium":  ("aluminium",  False),
    "textile":    ("textile",    False),
    "fertiliser": ("fertiliser", False),
}


def build_payload(sector: str, is_steel: bool, scenario: str, demand_key: str) -> dict:
    if is_steel:
        return {"scenario": scenario, "overrides": {"demand_anchors": STEEL_ANCHORS[demand_key]}}
    return {"scenario": scenario, "overrides": {"demand_model": demand_key}}


async def fetch_one(client: httpx.AsyncClient, sector: str, prefix: str, scenario: str, demand_key: str) -> tuple[str, bool, str]:
    label = f"{sector}_{scenario}_{demand_key}"
    url = f"{BACKEND}/{prefix}/api/run"
    payload = build_payload(sector, SECTORS[sector][1], scenario, demand_key)
    out_path = OUT_DIR / f"{label}.json"

    old_2070 = None
    if out_path.exists():
        try:
            old = json.loads(out_path.read_text(encoding="utf-8"))
            y = old.get("yearly_results", {}).get("2070") or old.get("yearly_results", {}).get(2070)
            if y:
                old_2070 = y.get("co2_total")
        except Exception:
            pass

    for attempt in range(4):
        if attempt > 0:
            await asyncio.sleep(2 ** attempt)
        try:
            resp = await client.post(url, json=payload, timeout=90.0)
            resp.raise_for_status()
            data = resp.json()
            if data.get("status") not in ("ok", "optimal", "OPTIMAL"):
                if attempt < 3:
                    continue
                return label, False, f"non-ok status: {data.get('status')}"

            new_y = data.get("yearly_results", {}).get("2070") or data.get("yearly_results", {}).get(2070)
            new_2070 = new_y.get("co2_total") if new_y else None

            data["_model_hash"] = model_hash(sector)
            data["_baked_at"] = __import__("datetime").datetime.utcnow().isoformat() + "Z"
            out_path.write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")

            changed = ""
            if old_2070 is not None and new_2070 is not None and abs(old_2070 - new_2070) > 0.01:
                changed = f"  CHANGED: {old_2070} -> {new_2070}"
            return label, True, f"2070={new_2070}{changed}"
        except Exception as exc:
            if attempt == 3:
                return label, False, str(exc)
    return label, False, "exhausted retries"


async def main():
    async with httpx.AsyncClient() as client:
        tasks = []
        for sector, (prefix, is_steel) in SECTORS.items():
            for scenario in SCENARIOS:
                for demand_key in DEMAND_KEYS:
                    tasks.append(fetch_one(client, sector, prefix, scenario, demand_key))
        results = await asyncio.gather(*tasks)

    ok = sum(1 for _, s, _ in results if s)
    print(f"\n{ok}/{len(results)} canonical files regenerated\n")
    for label, success, msg in sorted(results):
        status = "OK" if success else "FAIL"
        print(f"  [{status}] {label:40s} {msg}")


if __name__ == "__main__":
    asyncio.run(main())
