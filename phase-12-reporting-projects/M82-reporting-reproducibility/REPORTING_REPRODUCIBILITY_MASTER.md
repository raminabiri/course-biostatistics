# Phase 12 — Statistical Reporting, Reproducibility and Capstone Projects

## Scope and guardrails
Only `phase-12-reporting-projects/` may change on `rewrite/phase-12`; root syllabus and other phases remain unchanged. Preserve M82 and P01–P05 identifiers. Synthetic pre-existing datasets are didactic, not evidence from real patients.

## M82 — Reporting guideline decision table (reviewed 2026-12-29)

| Guideline | Study type | Current teaching target | Important limitation |
|---|---|---|---|
| CONSORT | Randomized trials | CONSORT **2025**; use appropriate extensions | Reporting checklist, not evidence of valid randomization or low risk of bias |
| STROBE | Observational (cohort, case–control, cross-sectional) | STROBE statement and applicable extensions, including RECORD for routinely collected health data | Does not demonstrate causal identification |
| STARD | Diagnostic accuracy | STARD **2015**, and relevant AI extensions as applicable | Not for developing a prediction model |
| PRISMA | Systematic reviews | PRISMA **2020**, PRISMA-P for protocols | Not a substitute for risk-of-bias assessment or GRADE |
| TRIPOD | Multivariable clinical prediction | **TRIPOD+AI 2024**, superseding TRIPOD 2015 checklist | Not an intervention-effect or causal-inference guideline |
| ARRIVE | In vivo animal studies | ARRIVE **2.0** (Essential 10 and Recommended Set) | Does not fix pseudoreplication or poor experimental design |
| SAMPL | General statistical reporting | SAMPL recommendations, supplementing design-specific guidelines | Not a stand-alone study-specific reporting checklist |

Official URLs: https://www.consort-spirit.org/ ; https://www.strobe-statement.org/ ; https://www.equator-network.org/reporting-guidelines/stard/ ; https://www.prisma-statement.org/ ; https://www.equator-network.org/reporting-guidelines/tripod/ ; https://arriveguidelines.org/ ; https://www.equator-network.org/reporting-guidelines/sampl/ . Verify extension/version when publishing.

### Design-specific protocol versus reporting
Study protocol defines scientific methods; prospective registration time-stamps a subset of them; a versioned, signed statistical analysis plan (SAP) translates estimands into reproducible procedures; a completed checklist describes what was reported. They are **not interchangeable**. Protocol deviations and post-hoc decisions must be disclosed, not erased.

### SAP minimum specification (template)
1. Research question, target population, eligibility, exposure/treatment, comparator.
2. Outcome and measurement time, clinical meaning, estimand, direction of contrasts.
3. Unit of randomization, intervention, measurement, and analysis; clusters and repeated measures.
4. Planned sample size and calculation assumptions; recruitment and exclusions.
5. Primary analysis population and handling of protocol deviations.
6. Data dictionary, validation rules, frozen analysis dataset and provenance.
7. Primary model, mathematical definition, design matrix, link function, covariates and rationale.
8. Assumptions/diagnostics and what happens if violated.
9. Effect measure, confidence/compatibility interval and uncertainty computation.
10. Missing-data mechanism assumptions, methods and preplanned sensitivity analyses.
11. Multiplicity family, alpha, adjustments and hierarchy of outcomes.
12. Subgroups, interactions, exploratory analyses and clear labeling.
13. Software, versions, seeds, dependency lockfiles, audit trail and approval dates.
14. Tables, figures and planned reporting guidelines.
15. Amendment log and access permissions for blinded analysis.

Example: binary favorable outcome at 8 weeks, estimand marginal risk difference (intervention minus control) in all randomized participants under a treatment-policy strategy; primary method must account for missing outcomes without claiming that complete-case analysis equals ITT. State the identification assumptions and sensitivity analyses.

### Reporting p, effect and uncertainty
Report numerator/denominator, direction of contrast, units, effect estimate and suitable interval; a p-value is neither a clinically meaningful effect nor the probability the null is true. Do not write p=0.000: use p<0.001 where warranted. State exact tests, degrees of freedom if relevant, and prespecified family of comparisons. A non-significant result is not proof of no difference. Distinguish percent from percentage-point difference, and confidence intervals from deterministic bounds of missing-data scenarios.

### Questionable research practices
**p-hacking**: choosing tests, outcomes, transformations, subgroups or stopping rules based on achieved significance while concealing choices. **HARKing**: presenting a post-hoc hypothesis as if prespecified. **Selective outcome reporting**: hiding planned outcomes. Remedy: transparent dated amendments, public data/code where ethically possible, and clearly labeled confirmatory versus exploratory analyses. Exploratory analyses are legitimate but require independent confirmation.

### Reproducibility ladder
- Computational repeatability: clean environment + fixed input + script -> same numerical result.
- Independent analytical reproducibility: separate implementation confirms estimand, cohort, denominators and results.
- Empirical replicability: new independent data yields compatible inference; not guaranteed by a script.
- Audit: preserve immutable raw data, codebook, machine-readable metadata, software versions, checksums, outputs and interpretation.
- Quarto: render parameterized `.qmd` with `quarto render report.qmd`; record Quarto, engine, package versions, lock file.
- Jupyter: restart kernel, run all cells without hidden state; preserve execution order, environment and seeds.
- SPSS: archive `.sps` syntax and variable labels alongside `.sav` and output; do not rely on screenshots.
- R: scripts + `sessionInfo()` and `renv.lock` if package-dependent.
- Python: `requirements.txt` or lockfile; include versions and runnable entry point.
- Excel: separate raw / transformation / report sheets; inspect formulas and recalc; workbook alone is not a robust immutable analysis script.
- Prism: archive raw import, analysis settings and export. A native `.pzfx` must not be claimed unless actually created and verified.

## Critical review rubric
Assess selection bias, measurement, time zero, confounding, missingness, overfitting, multiplicity, analytic flexibility, uncertainty, biological/clinical plausibility, reporting completeness and robustness. A checklist-complete manuscript can still be statistically invalid.

## Teaching-level example
For the existing small M82 worksheet, intervention 3/6 and control 1/6 yield a risk difference of 0.3333, positive in favor of intervention. One additional favorable outcome in either arm shifts the difference by 1/6. These twelve observations are only for explaining denominators; they are not adequate support for a real clinical decision.

## Approved references and software documentation
- CONSORT 2025: https://www.consort-spirit.org/
- TRIPOD+AI (2024): https://www.equator-network.org/reporting-guidelines/tripod/
- PRISMA 2020: https://www.prisma-statement.org/
- STARD 2015: https://www.equator-network.org/reporting-guidelines/stard/
- STROBE: https://www.strobe-statement.org/
- ARRIVE 2.0: https://arriveguidelines.org/
- SAMPL: https://www.equator-network.org/reporting-guidelines/sampl/
- Quarto: https://quarto.org/docs/
- Jupyter: https://docs.jupyter.org/
- IBM SPSS documentation: https://www.ibm.com/docs/en/spss-statistics
- GraphPad guides: https://www.graphpad.com/guides/prism/latest/
- R manuals: https://cran.r-project.org/manuals.html
- Python: https://docs.python.org/3/

**Limitations:** The current M82 L1 exercise bank has 30 questions and 30 answers, but this expanded reference is not equivalent to a fully rewritten multi-lesson course with 30 fresh explained exercises and 15 answered software exercises *for each lesson*. Project expansion remains separate work; do not mark complete without validated analyses and files.
