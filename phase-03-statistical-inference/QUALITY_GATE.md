# Phase 03 — QC snapshot (2026-12-29)

## Scope and Git state

- Branch: `rewrite/phase-03`, created from `main`.
- All new edits are confined to `phase-03-statistical-inference/`.
- Original material preserved and supplementary revised chapters added without silently overwriting unverified source work.

## Verified baseline

- Recursive GitHub tree enumerated 651 phase-level blobs in four modules; 13 original lesson Markdown files.
- Directly reviewed phase README; module READMEs; sample lesson chapters; original exercise banks and corresponding solutions; original workshop and existing validation statements.
- Existing `VALIDATION.md` files explicitly state that native Excel, IBM SPSS and GraphPad Prism execution was *not* demonstrated.
- Some baseline questions systematically repeat calculations with different values and some solutions are insufficiently explanatory.

## Current deliverables

- Initial repository audit, 4 scholarly supplementary chapters (M13–M16), this QC note.
- Chapters cover estimands, CI coverage and proportion intervals, t testing and P-value interpretation, clinical relevance, effect size and prospective power, assumptions and a design-first selection matrix.
- DOI/URL pointers are provided for research literature and software references; automated link resolution and version-specific GUI validation are not certified.

## Explicit non-completion

The request requires 13 comprehensively rewritten individual lessons, at least 390 varied answered general questions, 195 fully answered five-software practical tasks, validated files for each lesson, and complete inspection of all baseline phase content. These requirements are **not yet satisfied**, and the present changes are not to be represented as the completed course.

## Release criteria

1. Individual audit record for each baseline source file, including image and binary inspection where technically possible.
2. Every original lesson replaced or comprehensively revised with mathematical derivations, assumptions, manual examples, clinical/biological contexts and authentic references.
3. Per-lesson check of 30 original nontrivial questions and complete explanatory solutions (not repetitive numeric substitutions).
4. Per-lesson software matrix: Excel, R, SPSS, Prism and Python × 3 complete tasks, full answers and shared comparison data.
5. Numerical regression tests and environment versions; unsupported native application operations clearly labeled.
6. Independent checks of DOI, software documentation and references.
7. Diff against main limited to phase 03; do not merge until gates pass.
