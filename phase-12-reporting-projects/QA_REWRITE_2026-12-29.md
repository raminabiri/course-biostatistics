# Phase 12 — Scientific and computational quality-control report (2026-12-29)

## Scope and status
Branch: `rewrite/phase-12`, created from `main`. This is a **partial, clearly marked revision**. New files are confined to `phase-12-reporting-projects/`; no modifications to `main`, root `SYLLABUS.md` or earlier/later phases. GitHub API tree of main was read (8,772 entries, not truncated). Phase 12 contained 136 blobs (including 42 zero-byte `.gitkeep` files), 94 nonempty blobs, with 74 nonzero blobs smaller than 1 KB. The 5 primary project lessons, original datasets, exercise banks and solutions, M82 lessons/exercises/solutions, software route examples and existing validation declarations were inspected. No runtime execution of GitHub-hosted scripts, Excel, SPSS, Prism, or R is claimed in this audit.

## Existing scientific strengths
- M82 already has a coherent worked 3/6 vs 1/6 reporting illustration and a **30-question** M82-L1 exercise file, with matching answers.
- Both original M82 Quarto and Jupyter report files exist; VALIDATION.md documents earlier runs, which were *not independently repeated now*.
- Each project has concise illustrative material and R/Python script examples.
- P01 and P02 explicitly distinguish effect measures; P03 calls out pseudoreplication; P04 separates expression summary from composition; P05 distinguishes missingness scenario bounds from confidence intervals.

## Critical gaps and risks
**FAIL — capstone depth:** P01–P05 each originally contain only **three stage exercises** and short solutions, rather than a complete question-to-publication pipeline. Small CSV examples do not constitute professional-level capstones.
**FAIL — software exercises:** A minimum of 3 independently answered exercises for each of the 5 software routes per lesson is not documented for the projects.
**FAIL — raw-data completeness:** P04 has only 12 summarized p-values/log2FC values and two composition observations; raw count matrix and sample-level metadata are absent, preventing re-fitting omics models.
**FAIL — external validity and power:** P01 has 40 synthetic patients/12 outcomes; P02 has 40 individuals/8 events; P05 has 100 synthetic randomized arms in aggregate, whereas its teaching sample-size example targets approximately 173 per arm. Full adjusted/confirmatory analyses cannot be credibly asserted.
**FAIL — full executable pipeline:** Raw-to-codebook-to-clean-to-analysis-to-table/figure-to-report with independent environment validation has not been built for all five projects.
**NEEDS REVIEW — references:** Legacy videos, software menus and document URLs must be individually verified. New master reporting document uses identifiable publisher documentation URLs.
**PASS with scope caveat — M82 practice count:** Existing M82 L1 includes 30 general exercises and matching responses, but not every response is a full step-by-step scientific solution; 15 separately documented software exercises are not yet certified.
**NEEDS REVIEW — teaching progression:** One M82 lesson combines important topics too compactly to genuinely teach seven standards, SAP, questionable practices, reproducibility and critical appraisal across all four levels.

## Improvements committed in this branch
- `M82-reporting-reproducibility/REPORTING_REPRODUCIBILITY_MASTER.md`: explicit version-aware guidelines, detailed SAP, reproducibility hierarchy and QA standards.
- `P01...P05/SAP_AND_CAPSTONE.md`: project-specific question, estimand, design checks, model rationale, sensitivity analysis, five-software scope and stage exercises with solution guidance.

## Release acceptance criteria (not achieved)
1. Expanded academically substantive lesson files with >=30 distinct general questions and thorough solutions *per lesson*.
2. >=3 validated practical exercises **per** Excel/R/SPSS/Prism/Python route *per lesson*, with recognized capability limitations.
3. Full generated or properly licensed raw datasets, machine-readable codebooks, derivation scripts, unit tests and output artifacts for P01–P05.
4. Actual execution of R/Python/Quarto/Jupyter and independent numerical concordance, with logs; native software output tested where available, explicitly unverified otherwise.
5. Official source/version URL audit and no broken claims.
6. Confirm no changed paths outside the phase.
7. Peer-review-ready Results + Discussion and limitations for each project.

**Decision:** NOT READY FOR MERGE as a completed Phase 12 rewrite. This branch is a documented design/audit improvement, not a fully satisfied delivery.
