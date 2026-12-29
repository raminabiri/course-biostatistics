# Codebook and provenance

All records are **synthetic**, deterministic teaching data; no real patient records, no clinical interpretability.

- Generation: JavaScript deterministic formula documented in `GENERATION.md`; identifiers `P0001`–`P0240`.
- `clean_patients.csv`: 240 patients; development 160, external 80; 12 outcomes missing.
- `patient_id`: string; unique per patient.
- `cohort`: development / external.
- `arm`: 0 control, 1 intervention; deterministic alternation, **not randomized treatment allocation**.
- `age`: integer years; synthetic range 35–81.
- `score`: synthetic measurement on [0,1]; not validated clinical score.
- `outcome`: observed binary outcome 0/1; blank = unavailable, not zero.
- `visits.csv`: repeated measures at baseline and followup, with an intentionally duplicated followup visit for P0025 (481 data rows). A person-level join without reshaping will duplicate subjects.
- `corrupted_patients.csv`: invalid arm 2 for P0028 and deliberately flipped outcome at P0066.
- `teaching_publication.csv`: wholly invented instructional summary: 18/50 versus 12/50.
- `teaching_publication_claims.csv`: deliberately incorrect risk difference 0.14 (correct 0.12).

Missingness is mechanically set at indices divisible by 19, not necessarily MCAR in the statistical sense. The simulated data provide a code-audit exercise only; they do not justify efficacy claims.
