# Unit Consistency Audit

## Confirmed conventions

- Steel demand: `Mt`
- Route SEC: `GJ/t steel`
- Route electricity: `MWh/t steel`
- H2 route input: `kg H2/t steel`
- Electrolysis electricity: `MWh/t H2`
- Ore, scrap, coal: `t/t steel`
- Emissions: `tCO2/t steel`

## Confirmed dimensional checks

- `55 kg H2/t steel x 55 MWh/t H2 / 1000 = 3.025 MWh/t steel`
- `1.4 GJ/t steel / 3.6 = 0.389 MWh/t steel`, consistent with Scrap-EAF route electricity rounding to `0.40`
- Demand anchors remain in `Mt` and are not silently converted inside the loader

## Test coverage

- `tests/test_resources.py` checks H2 system-level combination and SEC/resource separation.
- `tests/test_unit_consistency.py` checks the H2 conversion chain and Scrap-EAF SEC-to-electricity consistency.

## Remaining gaps

- No centralized unit-conversion utility exists yet.
- Mt-to-kt or PJ-to-TWh aggregate reporting conversions are not yet implemented in code because no reporting layer exists.
