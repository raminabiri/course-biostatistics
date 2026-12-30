# Lesson 13.1 — incremental rewrite QA

Base commit: d3dc49764fdba6a157d7a855950d1ec348f5a3d0. Existing individual lesson, original exercise bank and software walkthroughs preserved, except replacement of the unnecessary Prism XY/TINV workaround by documented descriptive statistics. Added 30 distinct general questions and 30 explanatory solutions; 3 new solved practical tasks per route for Excel, R, SPSS, GraphPad Prism and Python (15 total). Four-isolate dataset is synthetic and documented. Added an independent SciPy verification script. Integrated lesson README is preserved; navigate via individual L1.md for the new work.

## Executed locally
```text
A 90%: (np.float64(46.578235840181144), np.float64(53.421764159818856))
A 95%: (np.float64(45.87220287674395), np.float64(54.12779712325605))
A 99%: (np.float64(44.406120990451086), np.float64(55.593879009548914))
Isolate-level: (np.float64(7.782958972957918), np.float64(24.217041027042082)) INVALID raw: (np.float64(12.983134217956694), np.float64(19.016865782043308))
PASS: numerical assertions; numpy 2.3.5 scipy 1.17.0
PASS: 30 questions, 30 solutions, 5 x 3 software exercises

```

This checks reference numerical outputs and exercise/solution counts, not the pedagogical quality of every answer automatically. Excel, R, SPSS and Prism were not executed here; the GUI paths and R code require verification in their installed software versions. No GUI projects or native Excel workbook are claimed. Other 12 lessons were inventoried/read but are not claimed rewritten in this increment.
