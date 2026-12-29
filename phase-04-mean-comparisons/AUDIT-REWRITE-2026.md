# Phase 04 rewrite audit — 2026-12-29

## Source scope and preservation
- Baseline: `main`; rewrite branch: `rewrite/phase-04`.
- Scope: `phase-04-mean-comparisons/` only. Existing module IDs M17–M29 and paths remain unchanged.
- Inspected: repository metadata, `SYLLABUS.md` Phase 04, `WRITING_STYLE.md`, the Phase 04 README, all 13 module root listings, M17 lesson/exercise/solution/implementation listings, M17 L1 and exercise samples, M20/M25/M26/M28/M29 integrated lessons, M29 software workshop, and M28 README.
- **This is a preliminary sampled audit, not a completed full-file audit**. No assertion is made that every source file, executable, workbook, or URL has been tested.

## Confirmed strengths
- All 13 named module directories exist. Each has a module README, RUNS.md, VALIDATION.md, integrated `lessons/README.md`, exercise and solution folders, data folders, and separate Excel, SPSS, Prism, R, and Python teaching paths.
- Several integrated lessons already have worked numerical examples, including M20 sums of squares, M25 covariance matrices, M26 MANOVA and M28 blocked/Latin-square designs.
- M29 explains direction of differences, equivalence margins and the two one-sided-tests concept.
- Some existing exercises have explicit solution links; do not erase or invalidate these links.

## Verified audit concerns
1. The repository's `WRITING_STYLE.md` says mathematical proofs are outside the main course, while the updated Phase 04 specification demands derivations and deeper mathematical foundations. For **this phase**, deeper derivations should be added without editing the global style guide.
2. In M17 `exercises/L1.md`, several problems vary the same numerical quantities without changing the assessed skill. The revised curriculum requires genuinely distinct tasks and expanded clinical/lab decision problems.
3. M17 `solutions/module.md` presents steps for a number of exercises, but sampled solutions are markedly shorter than the user's newly required detailed explanation of assumptions, estimand, uncertainty and clinical context.
4. M29 `software-workshop.md` includes spreadsheet/SPSS calculations and Prism visualization for equivalence; *visualization of a confidence interval is not proof of native TOST support*. Software support must be classified per operation, and each actual native calculation validated.
5. The module-level bank of 30 exercises cannot replace **30 general answered exercises per individual lesson**, plus 3 exercises per each of the five programs, as specified by the new contract.
6. Existing `VALIDATION.md` reports are documentation only unless independently reproduced in an available runtime. SPSS and Prism execution must not be claimed without those applications.

## Required lesson-by-lesson acceptance criteria
- Full mathematical derivation, estimand, design/unit of analysis, sampling model, assumptions, diagnostics, violations and valid alternatives.
- Worked manually calculated dataset, effect size, confidence interval, p-value, article reporting and scientific interpretation.
- At least 30 **distinct** general exercises with individually fully worked solutions per lesson (8 introductory, 8 intermediate, 8 advanced, 6 expert).
- Each lesson: separate Excel, R, SPSS, GraphPad Prism and Python guided methods with >=3 answered application-specific exercises, labeling unsupported operations honestly.
- Shared CSV dataset(s), source/provenance, codebook, declared seed where generated; cross-software numeric reference table.
- Executable code and environment information with validation status separated as executed, independently checked, documented-only, and unavailable.
- Real referenced URLs checked; no invented menu commands or native binary files.
- Keep existing links stable, preserve archival lesson/exercise files until new material is validated.

## Method-specific technical checkpoints
- M17: known population variance vs estimated variance and t pivot.
- M18: Student pooled estimator versus Welch–Satterthwaite, heteroscedasticity and unequal group sizes.
- M19: correlation of pairs, distribution of within-pair differences and SD of differences.
- M20: SS decomposition, estimands, preplanned contrasts, F-test and multiplicity, Welch and Games–Howell.
- M21: interaction before main-effects interpretations, marginal means, unbalanced SS type definitions and coding.
- M22/M23: within-participant covariance, sphericity restrictions and degrees-of-freedom corrections, missingness and mixed-model alternatives.
- M24: covariate measured before intervention, group–covariate slopes, adjusted means and interpretation.
- M25–M27: covariance invertibility, multivariate normality, multiple response estimand, covariance heterogeneity and follow-ups.
- M28: unit of randomization, block, Latin square, nested structure, period/sequence effects in crossover, random intercepts and variance components.
- M29: clinically defended prespecified margins, directional NI, TOST, confidence level and sensitivity analyses.

## Work status (accurate as of initial commit)
- GitHub branch: created.
- Source scan: partial; thirteen module root directories enumerated.
- New complete lessons: **0**.
- New answered exercises: **0**.
- Runtime-validated SPSS/Prism work: **0**.
- Main branch changed: **no**.

This document should be updated as actual independent checks are completed; it must not be treated as a certificate of completion.
