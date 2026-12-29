# Excel — Phase 13 software track

## Excel / Power Query (not executed in Microsoft Excel)
Import `data/teaching_publication.csv` with Data → From Text/CSV into A1:C3. D1: risk. D2: `=B2/C2`; D3: `=B3/C3`. F2: `=D2-D3` (0.12). F3: `=D2/D3` (1.50). F4: `=IF(ABS(F2-0.14)>0.000001,"DISCREPANCY","MATCH")`. Check intervention is row 2 before copying formulas. Other locales may require semicolons. Use Power Query to type IDs as text and assert uniqueness, but preserve raw CSV. A sheet cannot replace a recorded model-fitting pipeline and complete external validation.

## Three assigned practical tasks (answer targets)
1. Reconstruct the synthetic 2×2 table; expected risks 0.36/0.24.
2. Compare the reported RD of 0.14 with recomputed 0.12; expected discrepancy +0.02 in reported minus recomputed.
3. Check malformed arm=2 and missing outcomes=12 using compatible import/audit tools; if this capability is unavailable in the app, export CSV and use the provided Python validator, documenting the workaround.

These are shared case tasks, not 21 independently tailored sets of three exercises. They do not satisfy the requested per-lesson detailed exercise specification.
