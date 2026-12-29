# Validation ledger

**Baseline:** only Phase 13 subtree is modified on `rewrite/phase-13`, based on current `main`; no merge requested or performed.

**Dataset checks:** synthetic patient N=240, development N=160, external N=80; 12 outcome cells blank. Visit rows N=481 (480 expected + one deliberate duplicate). Corrupted record P0028 arm=2; P0066 outcome flipped.

**Reference arithmetic:** intervention 18/50=.36; control 12/50=.24; RD=.12; RR=1.50; incorrect educational report RD=.14.

**Code:** Python `reproduce.py` and `test_reproduce.py` supplied. Python in a *locally generated equivalent case package* passed five unit tests, but these exact pushed files have not been independently executed after the GitHub write. R, SPSS, Microsoft Excel and GraphPad Prism not executed by the GitHub connector. GUI/native files not verified.

**Quality assessment:** incomplete against the user's academic requirement; current texts and 30-question shared bank are introductory scaffolding, **not** a final advanced workshop. No claim of completed external validation or multiple imputation.
