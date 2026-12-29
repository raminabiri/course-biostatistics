# Phase 07 — 18-lesson audited rewrite index

این فهرست برای حفظ شناسه‌های تاریخی و جلوگیری از ادعای تکمیل زودهنگام ساخته شده است. درس‌های موجود در شاخه اصلی محفوظ مانده‌اند. هر فایل تکمیلی باید در مسیر ماژول خودش باشد.

| درس | عنوان | minimum general exercises | software exercises |
|---|---|---:|---:|
| M40.L1 | همبستگی خطی پیرسون و عدم‌قطعیت / Pearson linear correlation and uncertainty | 30 | 15 (3 × 5 software) |
| M40.L2 | همبستگی رتبه‌ای اسپیرمن و کندال / Spearman and Kendall rank correlation | 30 | 15 (3 × 5 software) |
| M40.L3 | مقایسه ضرایب همبستگی / Comparing correlation coefficients | 30 | 15 (3 × 5 software) |
| M41.L1 | همبستگی جزئی و نیمه‌جزئی / Partial and semipartial correlation | 30 | 15 (3 × 5 software) |
| M41.L2 | ارتباط متغیرهای دوسطحی و طبقه‌ای / Point-biserial, phi and Cramér V | 30 | 15 (3 × 5 software) |
| M41.L3 | همبستگی تتراکوریک و پلی‌کوریک / Tetrachoric and polychoric association | 30 | 15 (3 × 5 software) |
| M42.L1 | توافق مشاهده‌شده و کاپای کوهن / Observed agreement and Cohen kappa | 30 | 15 (3 × 5 software) |
| M42.L2 | کاپای وزنی / Weighted kappa | 30 | 15 (3 × 5 software) |
| M42.L3 | کاپای فلایس و ضریب AC1 گوئت / Fleiss kappa and Gwet AC1 | 30 | 15 (3 × 5 software) |
| M43.L1 | ضرایب همبستگی درون‌رده‌ای / Intraclass correlation coefficients | 30 | 15 (3 × 5 software) |
| M43.L2 | بلند–آلتمن و ضریب توافق لین / Bland Altman and concordance | 30 | 15 (3 × 5 software) |
| M43.L3 | رگرسیون دمینگ و Passing–Bablok / Deming and Passing Bablok | 30 | 15 (3 × 5 software) |
| M44.L1 | آلفای کرونباخ و تحلیل گویه / Cronbach alpha and item analysis | 30 | 15 (3 × 5 software) |
| M44.L2 | امگای مک‌دونالد و آزمون–بازآزمون / McDonald omega and test retest | 30 | 15 (3 × 5 software) |
| M44.L3 | نظریه پاسخ به گویه و مدل راش / IRT and Rasch modeling | 30 | 15 (3 × 5 software) |
| M45.L1 | بونفرونی و شیداک و خطای خانواده / Bonferroni and Sidak familywise error | 30 | 15 (3 × 5 software) |
| M45.L2 | روش‌های گام‌به‌گام هولم و هوخبرگ / Holm Hochberg stepwise adjustment | 30 | 15 (3 × 5 software) |
| M45.L3 | نرخ کشف کاذب و بنجامینی–هوخبرگ / FDR and Benjamini Hochberg | 30 | 15 (3 × 5 software) |

**حداقل فاز:** ۵۴۰ تمرین عمومی و ۲۷۰ تمرین نرم‌افزاری؛ ۸۱۰ تمرین با پاسخ تشریحی، بدون احتساب مثال‌های درون درس. شمارش نباید تمرین تکراری یا سؤال صرفاً چندگزینه‌ای بدون تحلیل را شامل شود.

## Engineering quality gates

1. Every exercise ID unique across the phase; all answers separately stored and linked.
2. All simulated datasets include source, seed, codebook and explicit simulated marking.
3. Independent numerical verification of scientific computations and package version recording.
4. Exercise-specific software methods explicitly state native, workaround or unsupported.
5. Never claim SPSS or Prism were executed unless their native environments really executed the analysis.
6. Existing research references and illustrations must be verified before removal.
7. Detect modifications outside `phase-07-correlation-agreement/` via `git diff main...rewrite/phase-07 --name-only`.
8. No PR merge before every individual lesson passes quantitative and scientific checks.
