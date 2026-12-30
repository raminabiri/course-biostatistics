# Synthetic technical-replicate dataset

Designed for instruction, not a real experiment. Four independent hypothetical isolates (I1–I4), three technical readings per isolate. Each row is a technical measurement; `isolate` is the biological unit, `replicate` is a within-isolate index (1–3), `value` is an arbitrary continuous assay signal. No missing values. Generation rule: biological means 10, 14, 18, 22, each with offsets −1, 0, +1. Do not treat 12 rows as 12 independent isolates. The estimand is the mean isolate-level signal.
