# P05 | Professional capstone statistical analysis plan and reproducibility contract

**Status: pedagogical redesign; calculations and original data preserved; no empirical clinical claims.** Original dataset `data/P05.csv` is synthetic. Read `lessons/L1.md` before executing analyses. Study design and analysis cannot be inferred merely from file names.

## Question
Does randomized rehabilitation improve favorable functional outcome at week eight?

## Target estimand
Treatment-policy marginal risk difference (program minus control) among all randomized participants.

## Data audit / codebook
Verify allocation audit and concealment, eligibility, timing, adverse events and participant flow, immutable randomization list, missing outcome reasons.

Every variable must have: name, scientific definition, units, storage type, valid range, missing-value code, source, measurement time, inclusion/exclusion rule and transformation provenance. Dataset split should be **raw (unchanged) → validation log → derived analysis dataset**. Resolve duplicates by documented rules, never by silently dropping.

## Planned analysis and justification
Prespecified adjusted or unadjusted risk contrast with 95% CI; distinguish complete-case from all-randomized; missing outcomes addressed with defined assumptions and sensitivity.

## Predeclared sensitivity analyses
Worst/best-case missing-outcome bounds; multiple imputation under MAR with justified covariates; MNAR tipping-point analysis if feasible.

## Figures, tables and reporting
1. Participant/sample flow with actual observed denominators and missing-data reasons, where available.
2. Table 1 with n and appropriate summaries; standardized differences when helpful, not baseline-significance tests for trial arms.
3. Primary effect and uncertainty table: estimates, confidence intervals, units, method and analyzed n.
4. Figure matching estimand (forest/absolute risks, Kaplan–Meier, dose–response scatter/residuals, gene volcano or microbiome composition).
5. Diagnostic plots, sensitivity table and explicitly separate exploratory findings.
6. Structured Methods/Results/Discussion with clinically or biologically plausible interpretation and explicit limitations.
7. Independent rerun from CSV + codebook, checksum of raw data, recorded tool versions, regression test of numerical benchmarks.

## Software routes and limitations
- **R**: scripted authoritative workflow; use full validated design-specific model only when sufficient observations are available. Record R and package versions.
- **Python**: independent data-integrity checks, baseline summaries, and supported models (statsmodels/lifelines where installed). Record exact dependencies and tests.
- **SPSS**: CSV import, Variable View/value labels, run saved Syntax (`.sps`); check reference category and missingness before interpreting output. Native `.sav` only if verified.
- **Excel**: Power Query or immutable CSV import, explicit codebook, formula/pivot cross-check; not a substitute for complex survival/omics modeling or valid MI.
- **GraphPad Prism**: import appropriately shaped tables, plots and supported inferential tests; no claim of native `.pzfx` without actual execution. Complex longitudinal, causal, high-dimensional omics models require specialist software.

## Progressive project exercises with solution guide
1. **Foundation — cohort construction:** reproduce row count and check duplicate IDs. **Check:** compare count with original CSV; list all exclusions in an audit table.
2. **Foundation — codebook:** identify each variable's units and time of observation. **Check:** blank definitions cannot be inferred; record as metadata needed rather than fabricate.
3. **Intermediate — calculate crude summary:** independently implement numerator/denominator and effect direction in Excel plus R or Python. **Check:** reconcile before rounding.
4. **Intermediate — confidence interval:** specify sampling model, assumptions and interval procedure. **Check:** distinguish CI from hypothetical missing-data bounds.
5. **Advanced — assumption diagnostic:** assess independence, denominator, confounding, model fit or distribution according to design. **Check:** identify at least one failure that changes method.
6. **Advanced — sensitivity:** predefine change in a scientifically justified assumption. **Check:** tabulate new estimand, effect and changes, not simply alternative p-values.
7. **Expert — report:** prepare reproducible table, figure and 250-word interpretation with limitations. **Check:** figures match the dataset and all claims are qualified.
8. **Expert — peer review:** explain why the primary result is or is not clinically actionable and what new observations/data are needed. **Check:** separate computational verification from scientific validity.

## Critical limitation
Existing n=100 synthetic data were not generated as fulfillment of the n≈173/arm sample-size design. Missing allocation-concealment, recruitment, and adverse-event information must not be invented.

## Deliverable verification checklist
- [ ] Data source + license/provenance
- [ ] SAP signed before outcome examination (or retrospectively labelled as educational)
- [ ] Data dictionary and missingness audit
- [ ] Executable scripts with frozen environment
- [ ] Clean rerun and independent numerical concordance
- [ ] Full tables/figures and interpretations
- [ ] Guided exercises and complete solutions
- [ ] Verified software routes
- [ ] No unsupported causal claims or invented facts

**Current status:** This file is a specification and structured educational supplement, **not** a claim that the full capstone, all software files or its tests have been completed.
