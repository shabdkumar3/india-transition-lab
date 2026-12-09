# Step 5 Integration Audit

## Result

The Step 5 resource/intensity engine now integrates cleanly with Steps 1-4.

## Confirmed integration points

- Canonical technology IDs match the broader codebase after asset alias normalization.
- H2 route intensity and electrolysis electricity remain separated.
- Resource registry remains the authoritative coefficient layer for optimization-facing resource use.
- Technology cards no longer contradict the audited Step 5 registry on the known disputed parameters.

## Confirmed Step 5 scientific positions

- BF-BOF coking coal derivation from total SEC is removed.
- Coal-DRI coal derivation from total SEC is removed.
- Scrap-EAF gross scrap intensity is not treated as sourced fact.
- Ore intensities are preserved only as working estimates with `EXTERNAL_PENDING` provenance.

## Remaining Step 5 open items

- External confirmation of ore intensities.
- External confirmation of coking coal and non-coking coal intensities.
- External confirmation of Scrap-EAF melt yield / gross scrap charge.
