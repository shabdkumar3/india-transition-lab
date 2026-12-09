# Step 1-4 Audit

## Result

Steps 1-4 are now internally aligned at the code level.

## Findings

- Step 1 provenance enforcement is active through `ProvenanceRecord`.
- Step 1 mode definitions now enforce a real Mode A / Mode B separation in config validation.
- Step 2 technology cards still exist as descriptive route cards, but the audited resource source of truth is the Step 5 registry.
- Step 3 demand ingestion remains correctly limited to the published 2024, 2050, and 2070 anchors.
- Step 4 no longer breaks on the route namespace mismatch because legacy underscore asset IDs are mapped explicitly into canonical route IDs.

## Remaining Step 1-4 limitations

- Technology card economics remain pending.
- Asset cohorts remain Mode B representative proposals rather than source-backed plant vintages.
- Technology cards still use simplified local resource names such as `coal` and `electricity`; the authoritative optimization-facing naming lives in Step 5.
