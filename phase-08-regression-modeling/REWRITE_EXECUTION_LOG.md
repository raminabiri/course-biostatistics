# Phase 08 — Reproducibility and source verification log
Date: 2026-12-29. Branch: rewrite/phase-08. Scope: M46–M54 only.

## M46 synthetic dataset, Python validation
The newly introduced file M46-simple-linear-regression/data/M46_crossplatform.csv was recreated byte-for-byte in an isolated runtime and the content of M46_crossplatform_validation.py was executed against that recreation. This is a direct execution check on the supplied script contents, not a GitHub Actions run.

Runtime versions: Python 3.13 environment; numpy 2.3.5; scipy 1.17.0; pandas 2.2.3; statsmodels 0.14.6.

Observed:
- n=8; Sxx=42; Sxy=40
- intercept 1.2142857142857144; slope 0.9523809523809523
- R-squared 0.9070294784580498
- SSE 3.904761904761906; MSE 0.650793650793651
- SE(slope) 0.12447926302665178; t=7.650920556760058
- two-sided p=0.0002604000243872524
- 95% CI slope: [0.6477911684592448,1.256970736302659]
- at x=5: fitted=5.97619; 95% mean CI [5.261864,6.690517]; 95% observation PI [3.87695,8.075431]
- six regression identity assertions passed, no failed Python assertion.

The script exists on GitHub in the branch; this execution does **not** establish completion of all M46 exercises or executions in other modules.

## Execution not performed
- Rscript unavailable in this sandbox. The new R validation code has been authored but **not run** here.
- Excel, SPSS and GraphPad Prism GUI were **not run** here.
- Existing repo's historical VALIDATION.md assertions were inspected as documentation only, not treated as independently rerun.
- A formula-based XLSX training workbook was built separately in the response environment. Its local workbook creation should not be confused with a native SPSS .sav or GraphPad .pzfx project, and the XLSX was not pushed to GitHub during this run.

## Source and educational video verification
Two actual YouTube video pages were found via live search (availability of future playback not guaranteed):
1. StatQuest — Linear Regression, Clearly Explained!!! (2017-07-24), https://www.youtube.com/watch?v=nk2CQITm_eo
2. StatQuest — Logistic Regression in R, Clearly Explained!!!! (2018-07-26), https://www.youtube.com/watch?v=C4N3_XJJ-jU

Documentation URLs checked via web search:
- GraphPad 4PL: https://www.graphpad.com/guides/prism/latest/curve-fitting/reg_dr_stim_variable.htm
- GraphPad asymmetric 5PL: https://www.graphpad.com/guides/prism/latest/curve-fitting/reg_asymmetric_dose_response_ec.htm
- GraphPad distinguishes logistic dose-response vs individual-level logistic regression: https://www.graphpad.com/support/faqid/618/
- R GLM family: https://search.r-project.org/R/refmans/stats/html/family.html
- Statsmodels ZINB: https://www.statsmodels.org/dev/generated/statsmodels.discrete.count_model.ZeroInflatedNegativeBinomialP.html

Each lesson should ultimately have method-specific scientific references and verified educational videos; this list is only an initial verified selection.

## Release gate
The phase has 25 existing main lessons. Full requested minimum remains 750 distinct general exercises and 375 software exercises, each with a worked solution, plus executed and audited scripts and software-specific support matrices. The current branch is a **partial rewrite and methodological audit**; no claim of completion is made. Do not merge solely based on this log.
