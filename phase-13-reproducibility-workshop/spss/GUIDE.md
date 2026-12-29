# SPSS — Phase 13 software track

## SPSS (not executed)
Open Syntax Editor, load `spss/audit.sps`, adjust file path, and use Run → All. Check 240 rows, 12 missing outcomes and group codes 0/1. Detect the deliberately invalid code by importing `corrupted_patients.csv` and running FREQUENCIES. For duplicate `patient_id visit` pairs use Data → Identify Duplicate Cases after sorting. Retain the discarded records in the audit log. SPSS can fit logistic regression but a full, version-verified calibration and resampling workflow is not part of this package.

## Three assigned practical tasks (answer targets)
1. Reconstruct the synthetic 2×2 table; expected risks 0.36/0.24.
2. Compare the reported RD of 0.14 with recomputed 0.12; expected discrepancy +0.02 in reported minus recomputed.
3. Check malformed arm=2 and missing outcomes=12 using compatible import/audit tools; if this capability is unavailable in the app, export CSV and use the provided Python validator, documenting the workaround.

These are shared case tasks, not 21 independently tailored sets of three exercises. They do not satisfy the requested per-lesson detailed exercise specification.
