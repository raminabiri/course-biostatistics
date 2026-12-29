# Phase 05 — source audit and rewrite gate (2026-12-29)

## Scope and evidence
Branch: `rewrite/phase-05` (created from `main`). Only files within `phase-05-nonparametric-tests/` may change. The original source includes M30–M33, each with L1–L3 lessons, exercise files, individually linked solutions, datasets, Excel workbooks, R/Python scripts, SPSS/Prism instructions, references, RUNS.md, and VALIDATION.md. This is a **targeted revision of existing work**, not a blank rewrite.

Inspected: `SYLLABUS.md`, phase README, module README/VALIDATION/RUNS, representative original lessons including M30 L1–L3, M31 L1–L3, M32 L1–L3, M33 L1–L3, sample general exercises and individual solutions, and R/Prism software guides. Git tree and filenames inspected across the four modules. **Not every one of the hundreds of individual solution files or binary workbook internals was independently read or executed in this session.** Do not treat this as exhaustive line-by-line certification.

## Preserved strengths
- M30: correctly distinguishes conditional sign counts from magnitude, distinguishes paired differences from differences of marginal medians, discusses zeros and an exact reference distribution.
- M31: covers Mann–Whitney, two-sample KS, median test, Hodges–Lehmann, ties and permutation calibration.
- M32: distinguishes independent groups, prespecified ordered trend, and blocked/paired multiple conditions, including J–T, Friedman, Quade and Kendall's W.
- M33: explicitly distinguishes alignment and ranking per term in ART from pooled-rank Scheirer–Ray–Hare and uses a separate rank-covariate comparison.

## Material defects / risks
1. The minimum “30 exercises” is often met **per lesson by count**, but many items vary only numeric inputs. For example, M30 L1 repeats the same binomial-tail operation with changed counts; M31 L3 repeats the same pairwise HL calculation; M33 L3 repeats the same rank-prediction/residual. This fails the separate **skill diversity** criterion. Count != mastery.
2. Example individual answer `M30/solutions/L1/M30-L1-1-01.md` simply gives `n=9`. Example M33 L1 solution provides only a mean. These are valid short arithmetic answers, **not** the required full reason, assumptions, calculations, interpretation and limitations when warranted.
3. Software-specific lesson pages exist, but the explicit standard “at least three distinct independent *answered tasks for each of five software packages per lesson*” is **not proven** from a file index and requires item-by-item crosswalk.
4. Existing `VALIDATION.md` reports cross-checks in R/Python, LibreOffice Calc and PSPP and documentation review of proprietary software, not execution in Microsoft Excel, IBM SPSS, or GraphPad Prism. The present session **did not re-execute those native programs**. A prior reported result must not be rebranded as newly verified.
5. The original M30 Runs lesson illustrates its test with the same generic figure/caption about sign changes in paired data; the figure is not a bespoke visualization of sequential clustering.
6. In M33, factorial inference from SRH, ART, and covariate-ranked residualization answer different statistical questions. Applying a single rank-based method to arbitrary unbalanced, clustered, repeated-measures or heteroscedastic designs is not justified.
7. Provenance of external videos and version-dependent menus must be checked against the actual publisher/page and installed version. Previously documented URLs are not proof that the full videos were played.

## Editorial decisions and publication gates
- Retain M30–M33 and L1–L3; no renumbering or modifications outside phase 05.
- Include explicit estimand, design, stochastic assumptions, null/reference distribution, one-/two-sided alternative, tie/zero handling, effect size and uncertainty, and clinical interpretation for every technique.
- Treat 30 general exercises **per lesson** + 3 independently answered software exercises **per software per lesson** as 45 tasks per lesson: 12 lessons means a minimum of **360 general and 180 software**, **540 answered tasks total**. Existing counts alone do not establish compliance.
- For each item: audit unique objective, solution detail, correctness, input data, numeric reference and assumption checks. Keep incomplete areas labelled incomplete.
- Build an automated, version-pinned cross-language numerical regression suite before claiming final correctness. Prefer exact enumeration or permutation tests where small-sample ties make textbook asymptotics misleading.
- Do not silently overwrite legacy content: add the substantive methodological supplement and track unresolved deficits in this audit.
- This is a **partial rewrite milestone**. Full acceptance is blocked pending exercise/solution diversification and independent full software testing.

## Acceptance checklist
| Requirement | Status (this milestone) |
|---|---|
| Branch isolation | Created; confirm with GitHub compare |
| Scientific conceptual corrections | Methodology supplement added |
| Full 12-lesson pedagogical rewrite | Not completed |
| 360 independent, fully worked general tasks | Not certified |
| 180 fully answered software-specific tasks | Not certified |
| R and Python fresh execution | Not performed on repository scripts in this milestone |
| Commercial Excel/SPSS/Prism execution | Not performed |
| All video URLs verified and watched | Not completed |
| Main branch unchanged by this work | Compare against main |
