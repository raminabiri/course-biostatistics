# R — Phase 13 software track

## R (base R path)
Run `Rscript r/reproduce.R` from phase root; `read.csv` imports the CSV; `stopifnot` stops on violated assumptions, and `aggregate(outcome~arm,...)` summarises observed binary outcomes (missing excluded). For M86 fit on development only: `fit <- glm(outcome~age+score+arm, family=binomial(),data=subset(x,cohort=="development"))`. Predict on external `newdata` with `predict(fit,newdata=external,type="response")`. AUC, Brier and calibration require correctly coded endpoints, independent evaluation and uncertainty; never refit on the test set. R code is provided but its execution was not verified here.

## Three assigned practical tasks (answer targets)
1. Reconstruct the synthetic 2×2 table; expected risks 0.36/0.24.
2. Compare the reported RD of 0.14 with recomputed 0.12; expected discrepancy +0.02 in reported minus recomputed.
3. Check malformed arm=2 and missing outcomes=12 using compatible import/audit tools; if this capability is unavailable in the app, export CSV and use the provided Python validator, documenting the workaround.

These are shared case tasks, not 21 independently tailored sets of three exercises. They do not satisfy the requested per-lesson detailed exercise specification.
