# Initial audit and scoped change log

GitHub default branch `main` was examined: full tree had 8,772 entries and **no phase-13 path**. The baseline `SYLLABUS.md` lists M83–M89 only, not complete lessons. `WRITING_STYLE.md`, `LESSON_TEMPLATE.md`, and M82 README/VALIDATION/exercise files were reviewed. Thus an audit of existing Phase 13 lesson text was impossible, and the change is addition of new phase files only.

## Delivered in this branch
- Seven topic-specific introductory lessons.
- A shared 30-question basic forensic-statistics exercise bank copied into each module with answer keys; it is **not** 210 unique module-specific exercises.
- Five software guides, each with three shared-case tasks; **not** three distinct tasks for each of the seven lessons.
- Synthetic patient, corrupted copy, visit and 2x2 publication-style datasets, Codebook, generation specification.
- Executable standard-library Python reference audit and unittest suite, base-R demonstration and SPSS syntax.

## Important unfulfilled acceptance criteria
Long mathematical derivations and all worked examples; 30 unique exercises for every lesson; 105 differentiated, detailed software exercises; fully reproducible sensitivity/MI and external-validation pipeline; XLSX and SAV native binaries and Prism native project; complete source-and-licence-reviewed external paper replication; verified video URLs; independent application QA. See `VALIDATION.md`.
