"""
run_sensitivity_checks.py — single-variable robustness checks for
cement, aluminium, fertiliser, textile, mirroring the methodology steel's
manuscript already used (change one price/cost variable at a time, low
and high plausible values, nothing else changed, check whether the 2070
CO2 outcome moves). Results feed lib/validation-data.ts.

Run: python scripts/run_sensitivity_checks.py
"""
import asyncio, json
import httpx

BACKEND = "https://itl-backend-20sh.onrender.com"

# (sector, prefix, variable_label, override_key, low_value, high_value)
CHECKS = [
    ("cement", "cement", "Coal price adjustment", "coal_price_adj", -30, 60),
    ("cement", "cement", "Electricity price adjustment", "elec_price_adj", -20, 40),
    ("cement", "cement", "WACC", "wacc", 0.06, 0.16),
    ("cement", "cement", "Green premium", "green_premium", 0, 100),

    ("aluminium", "aluminium", "Grid electricity price adjustment", "grid_price_adj", -20, 40),
    ("aluminium", "aluminium", "RE electricity price adjustment", "re_price_adj", -20, 40),
    ("aluminium", "aluminium", "WACC", "wacc", 0.06, 0.16),
    ("aluminium", "aluminium", "Green premium", "green_premium", 0, 100),

    ("fertiliser", "fertiliser", "Gas price adjustment", "gas_price_adj", -3, 6),
    ("fertiliser", "fertiliser", "Coal price adjustment", "coal_price_adj", -30, 60),
    ("fertiliser", "fertiliser", "WACC", "wacc", 0.06, 0.16),
    ("fertiliser", "fertiliser", "Biomass price adjustment", "biomass_price_adj", -20, 40),

    ("textile", "textile", "Coal price adjustment", "coal_price_adj", -30, 60),
    ("textile", "textile", "Gas price adjustment", "gas_price_adj", -3, 6),
    ("textile", "textile", "RE electricity price adjustment", "re_price_adj", -20, 40),
    ("textile", "textile", "WACC", "wacc", 0.06, 0.16),
]


async def run_one(client, sector, prefix, key, value):
    url = f"{BACKEND}/{prefix}/api/lab"
    payload = {"scenario": "CPS", "overrides": {key: value}}
    for attempt in range(4):
        if attempt > 0:
            await asyncio.sleep(2 ** attempt)
        try:
            resp = await client.post(url, json=payload, timeout=75.0)
            resp.raise_for_status()
            data = resp.json()
            y = data.get("yearly_results", {}).get("2070")
            return y.get("co2_total") if y else None
        except Exception:
            if attempt == 3:
                return None
    return None


async def main():
    results = []
    async with httpx.AsyncClient() as client:
        # Get each sector's RUN-0 baseline once
        baselines = {}
        for sector, prefix, *_ in CHECKS:
            if sector not in baselines:
                resp = await client.post(f"{BACKEND}/{prefix}/api/lab", json={"scenario": "CPS", "overrides": {}}, timeout=75.0)
                y = resp.json().get("yearly_results", {}).get("2070")
                baselines[sector] = y.get("co2_total") if y else None
                print(f"{sector} RUN-0 2070: {baselines[sector]}")
                await asyncio.sleep(3)

        for sector, prefix, label, key, lo, hi in CHECKS:
            lo_val = await run_one(client, sector, prefix, key, lo)
            await asyncio.sleep(2)
            hi_val = await run_one(client, sector, prefix, key, hi)
            await asyncio.sleep(2)
            base = baselines[sector]
            moved = (lo_val is not None and hi_val is not None and base is not None and
                     (abs(lo_val - base) > 0.01 or abs(hi_val - base) > 0.01))
            results.append({
                "sector": sector, "label": label, "key": key, "low": lo, "high": hi,
                "baseline_2070": base, "low_2070": lo_val, "high_2070": hi_val, "moved": moved,
            })
            print(f"{sector:12s} {label:35s} base={base} low={lo_val} high={hi_val} MOVED={moved}")

    with open("scripts/sensitivity_results.json", "w") as f:
        json.dump(results, f, indent=2)
    print("\nSaved to scripts/sensitivity_results.json")


if __name__ == "__main__":
    asyncio.run(main())
