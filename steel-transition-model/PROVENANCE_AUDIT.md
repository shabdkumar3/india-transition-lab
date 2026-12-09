# Provenance Audit

## Result

Provenance handling is structurally enforced and the main cross-model conflict has been removed.

## Verified rules

- `V4` records require Vol. 4 source references.
- `DERIVED` records require derivation formulas.
- Pending economic parameters remain explicit `null`.
- Technology cards now preserve explicit `null` pending resource coefficients.
- Step 5 registry is the authoritative location for resource and emissions coefficients.

## Resolved provenance conflicts

- Technology card `iron_ore` provenance is now `EXTERNAL_PENDING`, matching Step 5.
- BF-BOF and Coal-DRI coal entries are no longer left as unsupported deterministic values.
- Scrap-EAF scrap is no longer represented as sourced fact.
- H2-DRI-EAF hydrogen in technology cards is now aligned with V4 provenance.

## Remaining provenance debt

- Availability factors remain project proposals.
- Route lifetimes remain project proposals.
- CAPEX, FOM, and VOM remain external pending.
- Learning and deployment remain unresolved and deferred.
