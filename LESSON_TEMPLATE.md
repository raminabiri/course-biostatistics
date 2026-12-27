# Lesson rewrite rules

Model lesson: `phase-00-biostatistics-basics/M01-data-and-variables/lessons/L1-data-observation-variable.md`.
For lesson text these rules override WRITING_STYLE.md and the lesson format in SYLLABUS.md.

## Structure (Persian, inside `<div dir="rtl">`)
1. Title, time, prerequisite
2. «بعد از این درس می‌توانی»: 2–3 goals
3. ۱. یک مسئلهٔ واقعی (medical or biological)
4. ۲. مفهوم: plain language first, then the term; one table or figure
5. ۳. نمونهٔ حل‌شده با دست
6. ۴. حالا تو حل کن: 2 exercises, answers in `<details>`
7. ۵. same example in Excel, step by step, with expected output; links to other software
8. ۶. خلاصه: 3 bullets
9. Readings, videos and exercise link: keep every existing reference and URL unchanged
10. Previous / next links

Statistical test lessons also cover, in plain language: when to use it, hypotheses, assumptions and the alternative if they fail, effect size with CI, one sentence for reporting.

## Style
- Use «نمونه» (not «مثال»), «پرسش» (not «سؤال»), «پاسخ» (not «جواب»). For a statistical sample write «نمونهٔ آماری»; for a specimen name it («نمونهٔ خون»).
- No beginner/intermediate/advanced headings inside a lesson. Advanced material goes to `lessons/advanced/`.
- One idea at a time. Define every symbol and term at first use.
- About one to two pages.

## Module order
Lessons, then exercises and solutions, then software guides for four (Excel, SPSS, GraphPad Prism, R). Each guide runs from start to finish on its own. The author runs SPSS and Prism and checks references and URLs.

## Safety rules
- Keep file names and `<a id="...">` anchors.
- Numbers must match the module's data files. Recompute every number with code.
- Never edit `data/`. Edit exercises, solutions and software guides only in their own step.

## Token saving
- One whole module per request: lessons, exercises, answers, software guides. Read only this file, the model lesson, that module's `lessons/` and data codebook.
- After editing, run `python3 tools/check_course.py`, commit, and do not push.
