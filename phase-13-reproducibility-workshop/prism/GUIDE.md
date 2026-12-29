# Prism — Phase 13 software track

## GraphPad Prism (native project not generated)
Create a Contingency table with rows Intervention / Control and columns Event / No event. Enter 18,32 and 12,38. Verify row risks 36% versus 24%; RD 12 percentage points. Prism can graph these summaries but is not a relational-database validator and does not provide the full longitudinal merge audit, multiple imputation or production-grade external calibration pipeline natively. Save .pzfx in the licensed application if available, record version and export settings. Not executed here.

## Three assigned practical tasks (answer targets)
1. Reconstruct the synthetic 2×2 table; expected risks 0.36/0.24.
2. Compare the reported RD of 0.14 with recomputed 0.12; expected discrepancy +0.02 in reported minus recomputed.
3. Check malformed arm=2 and missing outcomes=12 using compatible import/audit tools; if this capability is unavailable in the app, export CSV and use the provided Python validator, documenting the workaround.

These are shared case tasks, not 21 independently tailored sets of three exercises. They do not satisfy the requested per-lesson detailed exercise specification.
