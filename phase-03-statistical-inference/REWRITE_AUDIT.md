# Phase 03 — Repository audit and rewrite tracking

Date: 2026-12-29. Branch: `rewrite/phase-03`. Scope: only `phase-03-statistical-inference/`. Baseline: `main`.

## Inventory checked

GitHub's recursive tree shows 713 entries in this phase, including 651 files: M13 156, M14 152, M15 153, M16 189, plus the phase README. The four modules contain 13 lesson files (3+3+3+4), lesson-level exercises/solutions, 30-item module exercise banks, datasets, Excel/R/SPSS/Prism/Python workshops, references and validation records.

The phase README, the four module READMEs, four integrated lesson files (sampled), four first lesson files, four module-level exercise banks and solutions, representative individual exercise/solution files, existing validation reports and software workshops were directly read via GitHub. **A complete line-by-line audit of all 651 files has NOT yet been performed.** Binary workbooks and figures were inventoried, not validated. The baseline reports that R/Python and LibreOffice Calc/PSPP were used previously; native Excel, IBM SPSS and Prism execution is not proven.

## Confirmed strengths and gaps

- Strengths: actual case-linked lesson content; worked t confidence interval; Wilson/exact binomial CI; Welch differences; t-test tails, practical effect sizes, power; Shapiro–Wilk and Brown–Forsythe; explicit design considerations; existing reproducibility scripts and references.
- Gap: several lesson exercise sets systematically repeat the same calculation with only n, mean or SD changed. This does not meet the requested diversity of reasoning, critique and research scenarios.
- Gap: some solution entries provide only a numerical result or a one-sentence conclusion, rather than a full method, assumption check, numerical solution and clinical interpretation.
- Gap: module-level banks have 30 questions **per module**, not 30 independently audited, high-quality exercises for every individual lesson.
- Gap: every individual lesson lacks demonstrated three independent answered hands-on tasks for each of five software packages. Existing module workshop material is not a substitute.
- Gap: previously stated GUI steps in Excel, SPSS and Prism require independent authoritative documentation checks; no executable native validation is established.
- Gap: original course-wide syllabus and related prerequisites are to be cross-checked before changing existing paths or curriculum IDs.

## Statistical editorial rules

1. Estimate the estimand and identify independent sampling units before any test.
2. Explain CI repeated-sampling coverage, not a posterior probability for a fixed parameter.
3. P-values are calculated conditional on the specified null model; do not describe them as the probability the null is true.
4. Distinguish failure to reject from proof of equality; use prespecified equivalence/noninferiority testing where relevant.
5. For independent mean differences, default to Welch under uncertain variances; account for paired/clustering designs.
6. Treat normality tests as diagnostics, not automatic switches to Mann–Whitney.
7. For 2×2 endpoints, distinguish risk ratio, odds ratio and risk difference; report horizon and uncertainty.
8. Always distinguish clinical/biological thresholds from statistical rejection.
9. Never mislabel cross-software formula-based reconstruction as a native GUI run.

## Completion gates — NOT YET MET

- [ ] Every original phase file individually audited and findings tracked.
- [ ] All 13 lesson texts rewritten and mathematical examples checked.
- [ ] At least 390 distinct general exercises and comprehensive answers (13 lessons × 30).
- [ ] At least 195 practical software tasks and full answers (13 × 5 × 3).
- [ ] Shared datasets/codebooks, real workbooks and executable code validated across tools.
- [ ] Documented software feature verification, DOI and URL verification.
- [ ] GitHub CI and branch comparison showing changes confined to phase 03.

This file is a transparent **initial audit**, not a completion certificate.
