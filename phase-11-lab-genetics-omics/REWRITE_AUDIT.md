# Phase 11 — audit and rewrite register (2026-12-29)

## Scope and evidence
Repository: `raminabiri/course-biostatistics`; base `main`; isolated branch `rewrite/phase-11`.
Inspected repository's full recursive tree (458 paths including directories), `SYLLABUS.md`, `WRITING_STYLE.md`, phase index, module READMEs for representative modules, original M73-L1 theory, exercises, solutions, all five software introductions, existing CSV and executable scripts, M79 theory/exercises, M80 and M81 examples. This is a **sampled content audit**, not a claim that every one of the hundreds of individual source files was read.

### Inventory from the GitHub tree
| Module | Original tracked files | Explicit lesson L*.md | Exercise files | Solution files |
|---|---:|---:|---:|---:|
| M73 | 53 | 3 | 3 | 3 |
| M74 | 30 | 0 (integrated README) | 1 | 1 |
| M75 | 42 | 2 | 2 | 2 |
| M76 | 42 | 2 | 2 | 2 |
| M77 | 33 | 0 (integrated README) | 1 | 1 |
| M78 | 30 | 0 (integrated README) | 1 | 1 |
| M79 | 30 | 0 (integrated README) | 1 | 1 |
| M80 | 42 | 2 | 2 | 2 |
| M81 | 46 | 2 | 2 | 2 |

Existing M73-L1 exercise file contained only E01–E10, despite an existing companion solutions file. The user's new requirement is **30 answered general exercises per lesson** plus **3 fully answered practical exercises per software per lesson**; the original sample does not comply. M79's original exercises file already includes a larger numbered bank; quantity alone is not evidence of conceptual diversity or full software coverage.

### Scientific risks to address
1. Do not equate exact-fit artificial standards with validation of LOD/LOQ; independently estimate blank/low-concentration uncertainty and validate decision criteria (ICH Q2(R2)).
2. Separate repeatability, intermediate precision, bias and total measurement uncertainty. Technical replicates are not independent biological units.
3. For qPCR, efficiency correction, stable reference genes, and biological replicate aggregation are essential; ΔΔCt is not universally valid.
4. Dilution endpoints, MIC and below-LOD values are interval-/left-censored, not exactly measured continuous values.
5. PCA is a variance decomposition, not an automatically validated causal latent-factor model. EFA/CFA require defensible identification and dimensionality.
6. Clustering distances, scaling, random starts, and validation strategy must be explicit; heatmap colors alone are not inference.
7. For gene expression, demonstrate actual count-based NB modeling using DESeq2 and voom-limma, not merely precomputed p-values.
8. For microbiome, account for compositional closure, zeros, sequencing depth, sampling designs, dispersion in PERMANOVA and batch effects.
9. For prediction, assess leakage-free pipelines, optimism, external transport, calibration and decision utility, not AUC alone.

### Honest platform matrix
| Topic | Excel | R | SPSS | Prism | Python |
|---|---|---|---|---|---|
| Calibration, elementary qPCR calculations | partial/full manual | full | partial | full for standard curves | full |
| Censoring/interval regression | limited | full with specialist packages | limited | limited | partial with specialist packages |
| PCA/EFA | limited | full | full for classical factor analysis | limited | full |
| CFA/SEM | not native | full (lavaan) | AMOS separate product, not base SPSS | not native | partial with semopy |
| Clustering/heatmap | partial | full | partial/full classical | partial | full |
| LDA/CCA/correspondence | partial | full | partial | partial/limited | full/partial |
| DESeq2/limma/GWAS | not native | full with relevant packages | not native | not native | partial using appropriate libraries |
| Microbiome PERMANOVA/CLR | partial manual | full with vegan/phyloseq | not native | limited | full with scikit-bio and compositional tools |
| Predictive ML | manual/limited | full | partial | limited | full |

These are capability categories, not claimed locally tested version-specific software features. Verify current versions and documentation before publishing workflows.

## Deliverables and gate
- M73-L1 extension: 30 numbered general exercises and complete solutions, five platform tracks with three answered tasks each in `M73-laboratory-methods/PRACTICAL_REWRITE_L1.md`, reusing the existing six-row synthetic calibration CSV. Local Python standard-library numeric cross-checks: regression slope=3, intercept=2; sample SD for 9.8/10/10.2=0.2; inverse calibration SE m=1 is 0.1106259248 and m=4 is 0.0688338234. R, SPSS, Excel, and Prism direct execution has **not** been verified by this rewrite.
- All other lessons and modules remain in original form for now. **Phase 11 is NOT complete**; do not merge on this audit alone.
- Required next gate: inspect every remaining original file, build per-lesson coverage matrix, add each >=30+15 requirement, test R and Python with recorded environments, verify manuals for proprietary software, review scientific references and URLs, cross-check all outcomes.

No files outside `phase-11-lab-genetics-omics/` are altered.
