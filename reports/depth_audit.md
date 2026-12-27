# ممیزی عمق درس‌ها

82 ماژول و 292 صفحهٔ درس بررسی شد. 74 ماژول و 278 صفحه شکل ندارند. 44 ماژول کمتر از دو فیلم شناسایی‌شده دارند.

بازسازی با `python3 tools/depth_audit.py` از ریشهٔ مخزن. دامنه طبق PROGRESS از M01 تا M82 است. M83 تا M89 در نقشهٔ دوره بیرون این دامنه‌اند.

- اولویت با میانگین کمتر واژه در هر صفحه است. در تساوی، شناسه تعیین‌کننده است. شمارش با جداسازی روی فاصله‌های سفید، همراه نشانه‌های Markdown است. صفحهٔ یکپارچه و فایل‌های L جدا شمرده می‌شوند و همپوشانی متن دارند. این شاخص فقط طول متن را می‌سنجد.
- شکل شمار درج تصویر Markdown، برچسب img و بلوک Mermaid است. فرمول شمار عبارت‌های محصور در نشانه‌های ریاضی دلار یا پرانتز و کروشهٔ LaTeX است. «سطر احتمالی» سطر دارای نشانهٔ محاسبه بیرون این عبارت‌هاست. [نیاز به بازبینی: فرمول‌های متنی با محاسبه و عدد گزارش‌شده همپوشانی دارند.]
- هر ستون سطح، شمار صفحه‌هایی است که نام آن سطح در تیتر آمده است. در جدول صفحه‌ها ۱ نشانهٔ وجود تیتر است. کیفیت توضیح بررسی نشده است.
- تمرین و پاسخ بر پایهٔ شناسه‌های یکتای بانک اصلی طبق check_course.py است. تا M48 فایل module.md و پس از آن فایل‌های L ملاک‌اند. بی‌پاسخ یعنی شناسهٔ پرسش در پاسخ‌ها پیدا نشد.
- فیلم شمار شناسه‌های یکتای مستقیم YouTube و نشانی‌های PyVideo در Markdown و JSON کل ماژول است. فهرست پخش و نمایهٔ ناشر شمرده نشده‌اند. پیوندها در این مرحله بازبینی نشده‌اند.

## ترتیب پیشنهادی ماژول‌ها

| رتبه | ماژول | میانگین | کل واژه | صفحه | شکل | فرمول | سطر احتمالی | مقدماتی | متوسط | پیشرفته | تمرین | پاسخ | بی‌پاسخ | فیلم |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [M19](../phase-04-mean-comparisons/M19-paired-t-test/lessons/README.md) | 383.2 | 1533 | 4 | 0 | 0 | 6 | 4 | 4 | 4 | 30 | 30 | 0 | 3 |
| 2 | [M18](../phase-04-mean-comparisons/M18-independent-t-test/lessons/README.md) | 395.8 | 1583 | 4 | 0 | 0 | 8 | 4 | 4 | 4 | 30 | 30 | 0 | 4 |
| 3 | [M25](../phase-04-mean-comparisons/M25-hotelling-t2/lessons/README.md) | 453.2 | 1813 | 4 | 0 | 0 | 22 | 3 | 3 | 3 | 30 | 30 | 0 | 4 |
| 4 | [M51](../phase-08-regression-modeling/M51-multinomial-ordinal-logistic/lessons/README.md) | 455.7 | 1367 | 3 | 0 | 0 | 9 | 3 | 3 | 3 | 30 | 30 | 0 | 0 |
| 5 | [M45](../phase-07-correlation-agreement/M45-multiple-testing/lessons/README.md) | 465.0 | 1860 | 4 | 0 | 0 | 12 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 6 | [M59](../phase-09-medical-research-methods/M59-competing-risks/lessons/README.md) | 467.3 | 1402 | 3 | 0 | 0 | 5 | 3 | 3 | 3 | 30 | 30 | 0 | 0 |
| 7 | [M31](../phase-05-nonparametric-tests/M31-mann-whitney-two-groups/lessons/README.md) | 467.5 | 1870 | 4 | 1 | 0 | 15 | 3 | 3 | 3 | 30 | 30 | 0 | 4 |
| 8 | [M42](../phase-07-correlation-agreement/M42-kappa-agreement/lessons/README.md) | 467.8 | 1871 | 4 | 0 | 0 | 12 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 9 | [M54](../phase-08-regression-modeling/M54-model-selection-validation/lessons/README.md) | 471.8 | 1887 | 4 | 0 | 0 | 10 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 10 | [M27](../phase-04-mean-comparisons/M27-mancova/lessons/README.md) | 475.0 | 1900 | 4 | 0 | 0 | 17 | 3 | 3 | 3 | 30 | 30 | 0 | 5 |
| 11 | [M38](../phase-06-categorical-data/M38-cochran-mantel-haenszel/lessons/README.md) | 479.2 | 1917 | 4 | 0 | 0 | 8 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 12 | [M36](../phase-06-categorical-data/M36-trend-ordinal-tables/lessons/README.md) | 483.0 | 1932 | 4 | 0 | 0 | 15 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 13 | [M43](../phase-07-correlation-agreement/M43-icc-bland-altman-method-comparison/lessons/README.md) | 486.0 | 1944 | 4 | 0 | 0 | 17 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 14 | [M29](../phase-04-mean-comparisons/M29-equivalence-noninferiority/lessons/README.md) | 489.5 | 1958 | 4 | 1 | 0 | 9 | 3 | 3 | 3 | 30 | 30 | 0 | 5 |
| 15 | [M44](../phase-07-correlation-agreement/M44-reliability-irt/lessons/README.md) | 491.8 | 1967 | 4 | 0 | 0 | 13 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 16 | [M20](../phase-04-mean-comparisons/M20-one-way-anova/lessons/README.md) | 498.0 | 1992 | 4 | 0 | 0 | 18 | 3 | 3 | 3 | 30 | 30 | 0 | 4 |
| 17 | [M50](../phase-08-regression-modeling/M50-conditional-logistic/lessons/README.md) | 499.3 | 1498 | 3 | 0 | 0 | 10 | 3 | 3 | 3 | 30 | 30 | 0 | 0 |
| 18 | [M52](../phase-08-regression-modeling/M52-glm-count-loglinear/lessons/README.md) | 500.2 | 2001 | 4 | 0 | 0 | 13 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 19 | [M40](../phase-07-correlation-agreement/M40-correlation/lessons/README.md) | 503.8 | 2015 | 4 | 0 | 0 | 11 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 20 | [M14](../phase-03-statistical-inference/M14-hypothesis-testing/lessons/README.md) | 505.0 | 2020 | 4 | 0 | 0 | 3 | 4 | 4 | 4 | 30 | 30 | 0 | 6 |
| 21 | [M53](../phase-08-regression-modeling/M53-nonlinear-dose-response-growth/lessons/README.md) | 511.8 | 2047 | 4 | 0 | 0 | 14 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 22 | [M60](../phase-09-medical-research-methods/M60-diagnostic-accuracy-roc/lessons/README.md) | 517.2 | 2069 | 4 | 0 | 0 | 13 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 23 | [M37](../phase-06-categorical-data/M37-mcnemar-cochran-q/lessons/README.md) | 519.2 | 2077 | 4 | 0 | 0 | 13 | 4 | 4 | 4 | 30 | 30 | 0 | 1 |
| 24 | [M61](../phase-09-medical-research-methods/M61-sample-size-power/lessons/README.md) | 527.8 | 2111 | 4 | 0 | 0 | 12 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 25 | [M39](../phase-06-categorical-data/M39-epidemiologic-measures/lessons/README.md) | 529.8 | 2119 | 4 | 0 | 0 | 17 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 26 | [M35](../phase-06-categorical-data/M35-chi-square-fisher/lessons/README.md) | 536.5 | 2146 | 4 | 0 | 0 | 19 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 27 | [M26](../phase-04-mean-comparisons/M26-manova/lessons/README.md) | 537.2 | 2149 | 4 | 0 | 0 | 13 | 3 | 3 | 3 | 30 | 30 | 0 | 4 |
| 28 | [M13](../phase-03-statistical-inference/M13-estimation-confidence-intervals/lessons/README.md) | 543.2 | 2173 | 4 | 0 | 0 | 26 | 4 | 4 | 4 | 30 | 30 | 0 | 4 |
| 29 | [M15](../phase-03-statistical-inference/M15-effect-size-power/lessons/README.md) | 547.2 | 2189 | 4 | 0 | 0 | 17 | 4 | 4 | 4 | 30 | 30 | 0 | 3 |
| 30 | [M28](../phase-04-mean-comparisons/M28-experimental-designs/lessons/README.md) | 549.5 | 2198 | 4 | 0 | 0 | 9 | 3 | 3 | 3 | 30 | 30 | 0 | 4 |
| 31 | [M48](../phase-08-regression-modeling/M48-splines-robust-quantile/lessons/README.md) | 553.8 | 2215 | 4 | 0 | 0 | 28 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 32 | [M76](../phase-11-lab-genetics-omics/M76-cfa-sem/lessons/README.md) | 554.3 | 1663 | 3 | 0 | 0 | 8 | 0 | 0 | 0 | 30 | 30 | 0 | 1 |
| 33 | [M16](../phase-03-statistical-inference/M16-assumptions-test-selection/lessons/README.md) | 557.2 | 2786 | 5 | 2 | 0 | 16 | 5 | 5 | 5 | 30 | 30 | 0 | 6 |
| 34 | [M57](../phase-09-medical-research-methods/M57-survival-km-logrank/lessons/README.md) | 563.0 | 2252 | 4 | 0 | 0 | 14 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 35 | [M56](../phase-09-medical-research-methods/M56-glmm-gee/lessons/README.md) | 571.0 | 2284 | 4 | 0 | 0 | 5 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 36 | [M41](../phase-07-correlation-agreement/M41-partial-other-coefficients/lessons/README.md) | 574.5 | 2298 | 4 | 0 | 0 | 17 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 37 | [M46](../phase-08-regression-modeling/M46-simple-linear-regression/lessons/README.md) | 576.5 | 2306 | 4 | 0 | 0 | 25 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 38 | [M47](../phase-08-regression-modeling/M47-multiple-linear-regression/lessons/README.md) | 578.5 | 2314 | 4 | 0 | 0 | 20 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 39 | [M64](../phase-09-medical-research-methods/M64-bayesian/lessons/README.md) | 582.0 | 1746 | 3 | 0 | 0 | 9 | 0 | 0 | 0 | 30 | 30 | 0 | 2 |
| 40 | [M23](../phase-04-mean-comparisons/M23-two-way-rm-mixed-anova/lessons/README.md) | 586.5 | 2346 | 4 | 0 | 0 | 16 | 3 | 3 | 3 | 30 | 30 | 0 | 5 |
| 41 | [M63](../phase-09-medical-research-methods/M63-bootstrap-permutation/lessons/README.md) | 590.3 | 1771 | 3 | 0 | 0 | 6 | 0 | 0 | 0 | 30 | 30 | 0 | 1 |
| 42 | [M75](../phase-11-lab-genetics-omics/M75-pca-efa/lessons/README.md) | 594.3 | 1783 | 3 | 0 | 0 | 6 | 0 | 0 | 0 | 30 | 30 | 0 | 2 |
| 43 | [M24](../phase-04-mean-comparisons/M24-ancova/lessons/README.md) | 603.8 | 2415 | 4 | 0 | 0 | 21 | 3 | 3 | 3 | 30 | 30 | 0 | 4 |
| 44 | [M58](../phase-09-medical-research-methods/M58-survival-cox-multistate/lessons/README.md) | 606.0 | 3030 | 5 | 0 | 0 | 15 | 5 | 5 | 5 | 30 | 30 | 0 | 0 |
| 45 | [M77](../phase-11-lab-genetics-omics/M77-cluster-heatmap/lessons/README.md) | 608.0 | 608 | 1 | 0 | 0 | 3 | 0 | 0 | 0 | 30 | 30 | 0 | 1 |
| 46 | [M80](../phase-11-lab-genetics-omics/M80-microbiome/lessons/README.md) | 613.0 | 1839 | 3 | 0 | 0 | 4 | 0 | 0 | 0 | 30 | 30 | 0 | 0 |
| 47 | [M55](../phase-09-medical-research-methods/M55-linear-mixed-models/lessons/README.md) | 623.8 | 2495 | 4 | 0 | 0 | 7 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 48 | [M73](../phase-11-lab-genetics-omics/M73-laboratory-methods/lessons/README.md) | 627.5 | 2510 | 4 | 0 | 0 | 9 | 0 | 0 | 0 | 30 | 30 | 0 | 3 |
| 49 | [M81](../phase-11-lab-genetics-omics/M81-prediction-ml/lessons/README.md) | 632.0 | 1896 | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 30 | 30 | 0 | 1 |
| 50 | [M49](../phase-08-regression-modeling/M49-binary-logistic/lessons/README.md) | 656.5 | 2626 | 4 | 0 | 0 | 22 | 4 | 4 | 4 | 30 | 30 | 0 | 0 |
| 51 | [M62](../phase-09-medical-research-methods/M62-missing-data-imputation/lessons/README.md) | 672.0 | 2688 | 4 | 0 | 0 | 8 | 2 | 2 | 2 | 30 | 30 | 0 | 0 |
| 52 | [M70](../phase-10-time-series-spatial/M70-time-series/lessons/README.md) | 672.0 | 2016 | 3 | 0 | 0 | 6 | 0 | 0 | 0 | 30 | 30 | 0 | 0 |
| 53 | [M34](../phase-06-categorical-data/M34-one-proportion-goodness-of-fit/lessons/README.md) | 681.5 | 2726 | 4 | 0 | 0 | 13 | 3 | 3 | 3 | 30 | 30 | 0 | 5 |
| 54 | [M30](../phase-05-nonparametric-tests/M30-sign-wilcoxon-runs/lessons/README.md) | 687.2 | 2749 | 4 | 0 | 0 | 10 | 3 | 3 | 3 | 30 | 30 | 0 | 4 |
| 55 | [M33](../phase-05-nonparametric-tests/M33-factorial-nonparametric/lessons/README.md) | 690.2 | 2761 | 4 | 1 | 0 | 27 | 3 | 3 | 3 | 30 | 30 | 0 | 6 |
| 56 | [M78](../phase-11-lab-genetics-omics/M78-discriminant-multivariate/lessons/README.md) | 703.0 | 703 | 1 | 0 | 0 | 2 | 0 | 0 | 0 | 30 | 30 | 0 | 1 |
| 57 | [M22](../phase-04-mean-comparisons/M22-repeated-measures-anova/lessons/README.md) | 709.5 | 2838 | 4 | 1 | 0 | 13 | 3 | 3 | 3 | 30 | 30 | 0 | 5 |
| 58 | [M68](../phase-09-medical-research-methods/M68-meta-analysis/lessons/README.md) | 756.0 | 756 | 1 | 0 | 0 | 6 | 0 | 0 | 0 | 30 | 30 | 0 | 1 |
| 59 | [M32](../phase-05-nonparametric-tests/M32-kruskal-friedman-k-groups/lessons/README.md) | 761.5 | 3046 | 4 | 0 | 0 | 15 | 3 | 3 | 3 | 30 | 30 | 0 | 6 |
| 60 | [M79](../phase-11-lab-genetics-omics/M79-gene-expression-genetics/lessons/README.md) | 776.0 | 776 | 1 | 0 | 0 | 2 | 0 | 0 | 0 | 30 | 30 | 0 | 0 |
| 61 | [M12](../phase-02-probability-distributions/M12-sampling-distribution-clt/lessons/README.md) | 780.8 | 3123 | 4 | 2 | 0 | 8 | 4 | 4 | 4 | 30 | 30 | 0 | 4 |
| 62 | [M65](../phase-09-medical-research-methods/M65-mediation-moderation/lessons/README.md) | 782.0 | 782 | 1 | 0 | 0 | 3 | 0 | 0 | 0 | 30 | 30 | 0 | 1 |
| 63 | [M10](../phase-02-probability-distributions/M10-discrete-distributions/lessons/README.md) | 792.2 | 3169 | 4 | 0 | 0 | 30 | 4 | 4 | 4 | 30 | 30 | 0 | 7 |
| 64 | [M74](../phase-11-lab-genetics-omics/M74-censored-dilution-lab-data/lessons/README.md) | 798.0 | 798 | 1 | 0 | 0 | 3 | 0 | 0 | 0 | 30 | 30 | 0 | 1 |
| 65 | [M67](../phase-09-medical-research-methods/M67-clinical-trials/lessons/README.md) | 801.0 | 801 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 30 | 30 | 0 | 1 |
| 66 | [M72](../phase-10-time-series-spatial/M72-spatial-regression-spatiotemporal/lessons/README.md) | 822.0 | 822 | 1 | 0 | 0 | 4 | 0 | 0 | 0 | 30 | 30 | 0 | 1 |
| 67 | [M71](../phase-10-time-series-spatial/M71-disease-mapping-spatial-clusters/lessons/README.md) | 828.0 | 828 | 1 | 0 | 0 | 2 | 0 | 0 | 0 | 30 | 30 | 0 | 0 |
| 68 | [M11](../phase-02-probability-distributions/M11-continuous-distributions-normality/lessons/README.md) | 831.2 | 3325 | 4 | 2 | 0 | 30 | 4 | 4 | 4 | 30 | 30 | 0 | 5 |
| 69 | [M21](../phase-04-mean-comparisons/M21-two-way-factorial-anova/lessons/README.md) | 855.2 | 3421 | 4 | 0 | 0 | 34 | 4 | 4 | 4 | 30 | 30 | 0 | 3 |
| 70 | [M69](../phase-09-medical-research-methods/M69-complex-survey/lessons/README.md) | 860.0 | 860 | 1 | 0 | 0 | 3 | 0 | 0 | 0 | 30 | 30 | 0 | 1 |
| 71 | [M66](../phase-09-medical-research-methods/M66-causal-inference/lessons/README.md) | 915.0 | 915 | 1 | 0 | 0 | 4 | 0 | 0 | 0 | 30 | 30 | 0 | 0 |
| 72 | [M17](../phase-04-mean-comparisons/M17-one-sample-t-z-test/lessons/README.md) | 1054.2 | 4217 | 4 | 0 | 0 | 14 | 0 | 4 | 4 | 30 | 30 | 0 | 5 |
| 73 | [M82](../phase-12-reporting-projects/M82-reporting-reproducibility/lessons/README.md) | 1087.0 | 1087 | 1 | 0 | 0 | 4 | 0 | 0 | 0 | 30 | 30 | 0 | 4 |
| 74 | [M09](../phase-02-probability-distributions/M09-probability-bayes/lessons/README.md) | 1145.0 | 4580 | 4 | 0 | 0 | 42 | 0 | 4 | 4 | 30 | 30 | 0 | 4 |
| 75 | [M08](../phase-01-data-description/M08-data-visualization/lessons/README.md) | 1424.0 | 5696 | 4 | 10 | 2 | 14 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 76 | [M07](../phase-01-data-description/M07-categorical-frequency-tables/lessons/README.md) | 1707.8 | 6831 | 4 | 0 | 0 | 66 | 0 | 3 | 3 | 30 | 30 | 0 | 2 |
| 77 | [M02](../phase-00-biostatistics-basics/M02-math-prerequisites/lessons/README.md) | 1953.3 | 11720 | 6 | 0 | 0 | 238 | 1 | 5 | 5 | 30 | 30 | 0 | 6 |
| 78 | [M01](../phase-00-biostatistics-basics/M01-data-and-variables/lessons/README.md) | 1958.2 | 9791 | 5 | 0 | 0 | 11 | 4 | 4 | 4 | 30 | 30 | 0 | 21 |
| 79 | [M05](../phase-01-data-description/M05-central-tendency-dispersion/lessons/README.md) | 2022.8 | 10114 | 5 | 0 | 0 | 98 | 0 | 4 | 4 | 30 | 30 | 0 | 3 |
| 80 | [M06](../phase-01-data-description/M06-distribution-shape-outliers/lessons/README.md) | 2068.2 | 10341 | 5 | 0 | 0 | 69 | 0 | 4 | 4 | 30 | 30 | 0 | 6 |
| 81 | [M03](../phase-00-biostatistics-basics/M03-population-sampling-study-design/lessons/README.md) | 2205.8 | 13235 | 6 | 0 | 0 | 30 | 0 | 5 | 5 | 30 | 30 | 0 | 6 |
| 82 | [M04](../phase-00-biostatistics-basics/M04-data-preparation-cleaning/lessons/README.md) | 2478.6 | 12393 | 5 | 0 | 0 | 53 | 0 | 4 | 4 | 30 | 30 | 0 | 5 |

## صفحه‌ها از کوتاه به بلند

| صفحه | واژه | شکل | فرمول | سطر احتمالی | مقدماتی | متوسط | پیشرفته |
|---|---|---|---|---|---|---|---|
| [M40-L3](../phase-07-correlation-agreement/M40-correlation/lessons/L3.md) | 198 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M46-L2](../phase-08-regression-modeling/M46-simple-linear-regression/lessons/L2.md) | 202 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M54-L3](../phase-08-regression-modeling/M54-model-selection-validation/lessons/L3.md) | 204 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M47-L2](../phase-08-regression-modeling/M47-multiple-linear-regression/lessons/L2.md) | 208 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M53-L2](../phase-08-regression-modeling/M53-nonlinear-dose-response-growth/lessons/L2.md) | 209 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M45-L2](../phase-07-correlation-agreement/M45-multiple-testing/lessons/L2.md) | 210 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M42-L3](../phase-07-correlation-agreement/M42-kappa-agreement/lessons/L3.md) | 212 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M48-L3](../phase-08-regression-modeling/M48-splines-robust-quantile/lessons/L3.md) | 215 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M50-L2](../phase-08-regression-modeling/M50-conditional-logistic/lessons/L2.md) | 215 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M38-L3](../phase-06-categorical-data/M38-cochran-mantel-haenszel/lessons/L3.md) | 217 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M44-L2](../phase-07-correlation-agreement/M44-reliability-irt/lessons/L2.md) | 218 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M51-L2](../phase-08-regression-modeling/M51-multinomial-ordinal-logistic/lessons/L2.md) | 218 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M43-L2](../phase-07-correlation-agreement/M43-icc-bland-altman-method-comparison/lessons/L2.md) | 219 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M47-L3](../phase-08-regression-modeling/M47-multiple-linear-regression/lessons/L3.md) | 220 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M48-L2](../phase-08-regression-modeling/M48-splines-robust-quantile/lessons/L2.md) | 220 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M56-L2](../phase-09-medical-research-methods/M56-glmm-gee/lessons/L2.md) | 220 | 0 | 0 | 0 | 1 | 1 | 1 |
| [M46-L3](../phase-08-regression-modeling/M46-simple-linear-regression/lessons/L3.md) | 222 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M38-L2](../phase-06-categorical-data/M38-cochran-mantel-haenszel/lessons/L2.md) | 223 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M60-L1](../phase-09-medical-research-methods/M60-diagnostic-accuracy-roc/lessons/L1.md) | 225 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M42-L2](../phase-07-correlation-agreement/M42-kappa-agreement/lessons/L2.md) | 226 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M36-L2](../phase-06-categorical-data/M36-trend-ordinal-tables/lessons/L2.md) | 230 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M37-L3](../phase-06-categorical-data/M37-mcnemar-cochran-q/lessons/L3.md) | 231 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M59-L1](../phase-09-medical-research-methods/M59-competing-risks/lessons/L1.md) | 231 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M57-L2](../phase-09-medical-research-methods/M57-survival-km-logrank/lessons/L2.md) | 232 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M59-L2](../phase-09-medical-research-methods/M59-competing-risks/lessons/L2.md) | 233 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M42-L1](../phase-07-correlation-agreement/M42-kappa-agreement/lessons/L1.md) | 234 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M54-L1](../phase-08-regression-modeling/M54-model-selection-validation/lessons/L1.md) | 235 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M61-L2](../phase-09-medical-research-methods/M61-sample-size-power/lessons/L2.md) | 235 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M43-L3](../phase-07-correlation-agreement/M43-icc-bland-altman-method-comparison/lessons/L3.md) | 236 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M58-L2](../phase-09-medical-research-methods/M58-survival-cox-multistate/lessons/L2.md) | 236 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M45-L3](../phase-07-correlation-agreement/M45-multiple-testing/lessons/L3.md) | 237 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M45-L1](../phase-07-correlation-agreement/M45-multiple-testing/lessons/L1.md) | 238 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M44-L1](../phase-07-correlation-agreement/M44-reliability-irt/lessons/L1.md) | 240 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M38-L1](../phase-06-categorical-data/M38-cochran-mantel-haenszel/lessons/L1.md) | 241 | 0 | 0 | 0 | 1 | 1 | 1 |
| [M47-L1](../phase-08-regression-modeling/M47-multiple-linear-regression/lessons/L1.md) | 241 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M36-L1](../phase-06-categorical-data/M36-trend-ordinal-tables/lessons/L1.md) | 243 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M56-L3](../phase-09-medical-research-methods/M56-glmm-gee/lessons/L3.md) | 243 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M55-L3](../phase-09-medical-research-methods/M55-linear-mixed-models/lessons/L3.md) | 244 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M53-L1](../phase-08-regression-modeling/M53-nonlinear-dose-response-growth/lessons/L1.md) | 245 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M48-L1](../phase-08-regression-modeling/M48-splines-robust-quantile/lessons/L1.md) | 246 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M43-L1](../phase-07-correlation-agreement/M43-icc-bland-altman-method-comparison/lessons/L1.md) | 247 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M52-L3](../phase-08-regression-modeling/M52-glm-count-loglinear/lessons/L3.md) | 247 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M36-L3](../phase-06-categorical-data/M36-trend-ordinal-tables/lessons/L3.md) | 248 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M54-L2](../phase-08-regression-modeling/M54-model-selection-validation/lessons/L2.md) | 248 | 0 | 0 | 0 | 1 | 1 | 1 |
| [M35-L3](../phase-06-categorical-data/M35-chi-square-fisher/lessons/L3.md) | 249 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M39-L2](../phase-06-categorical-data/M39-epidemiologic-measures/lessons/L2.md) | 249 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M49-L3](../phase-08-regression-modeling/M49-binary-logistic/lessons/L3.md) | 249 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M39-L3](../phase-06-categorical-data/M39-epidemiologic-measures/lessons/L3.md) | 250 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M51-L1](../phase-08-regression-modeling/M51-multinomial-ordinal-logistic/lessons/L1.md) | 250 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M52-L1](../phase-08-regression-modeling/M52-glm-count-loglinear/lessons/L1.md) | 251 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M60-L2](../phase-09-medical-research-methods/M60-diagnostic-accuracy-roc/lessons/L2.md) | 253 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M19-L3](../phase-04-mean-comparisons/M19-paired-t-test/lessons/L3.md) | 254 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M31-L1](../phase-05-nonparametric-tests/M31-mann-whitney-two-groups/lessons/L1.md) | 255 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M40-L2](../phase-07-correlation-agreement/M40-correlation/lessons/L2.md) | 255 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M60-L3](../phase-09-medical-research-methods/M60-diagnostic-accuracy-roc/lessons/L3.md) | 255 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M27-L1](../phase-04-mean-comparisons/M27-mancova/lessons/L1.md) | 257 | 0 | 0 | 0 | 1 | 1 | 1 |
| [M53-L3](../phase-08-regression-modeling/M53-nonlinear-dose-response-growth/lessons/L3.md) | 258 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M27-L3](../phase-04-mean-comparisons/M27-mancova/lessons/L3.md) | 259 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M41-L3](../phase-07-correlation-agreement/M41-partial-other-coefficients/lessons/L3.md) | 260 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M34-L2](../phase-06-categorical-data/M34-one-proportion-goodness-of-fit/lessons/L2.md) | 261 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M18-L2](../phase-04-mean-comparisons/M18-independent-t-test/lessons/L2.md) | 263 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M37-L1](../phase-06-categorical-data/M37-mcnemar-cochran-q/lessons/L1.md) | 264 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M37-L2](../phase-06-categorical-data/M37-mcnemar-cochran-q/lessons/L2.md) | 265 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M49-L2](../phase-08-regression-modeling/M49-binary-logistic/lessons/L2.md) | 266 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M57-L1](../phase-09-medical-research-methods/M57-survival-km-logrank/lessons/L1.md) | 266 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M57-L3](../phase-09-medical-research-methods/M57-survival-km-logrank/lessons/L3.md) | 266 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M44-L3](../phase-07-correlation-agreement/M44-reliability-irt/lessons/L3.md) | 267 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M19-L2](../phase-04-mean-comparisons/M19-paired-t-test/lessons/L2.md) | 269 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M25-L3](../phase-04-mean-comparisons/M25-hotelling-t2/lessons/L3.md) | 271 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M52-L2](../phase-08-regression-modeling/M52-glm-count-loglinear/lessons/L2.md) | 271 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M62-L1](../phase-09-medical-research-methods/M62-missing-data-imputation/lessons/L1.md) | 271 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M18-L3](../phase-04-mean-comparisons/M18-independent-t-test/lessons/L3.md) | 273 | 0 | 0 | 0 | 1 | 1 | 1 |
| [M46-L1](../phase-08-regression-modeling/M46-simple-linear-regression/lessons/L1.md) | 274 | 0 | 0 | 4 | 1 | 1 | 1 |
| [M61-L3](../phase-09-medical-research-methods/M61-sample-size-power/lessons/L3.md) | 276 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M56-L1](../phase-09-medical-research-methods/M56-glmm-gee/lessons/L1.md) | 277 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M58-L4](../phase-09-medical-research-methods/M58-survival-cox-multistate/lessons/L4.md) | 277 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M39-L1](../phase-06-categorical-data/M39-epidemiologic-measures/lessons/L1.md) | 278 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M58-L3](../phase-09-medical-research-methods/M58-survival-cox-multistate/lessons/L3.md) | 278 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M61-L1](../phase-09-medical-research-methods/M61-sample-size-power/lessons/L1.md) | 279 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M26-L3](../phase-04-mean-comparisons/M26-manova/lessons/L3.md) | 280 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M32-L1](../phase-05-nonparametric-tests/M32-kruskal-friedman-k-groups/lessons/L1.md) | 280 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M26-L1](../phase-04-mean-comparisons/M26-manova/lessons/L1.md) | 281 | 0 | 0 | 0 | 1 | 1 | 1 |
| [M40-L1](../phase-07-correlation-agreement/M40-correlation/lessons/L1.md) | 284 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M58-L1](../phase-09-medical-research-methods/M58-survival-cox-multistate/lessons/L1.md) | 284 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M32-L3](../phase-05-nonparametric-tests/M32-kruskal-friedman-k-groups/lessons/L3.md) | 286 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M35-L1](../phase-06-categorical-data/M35-chi-square-fisher/lessons/L1.md) | 287 | 0 | 0 | 4 | 1 | 1 | 1 |
| [M20-L2](../phase-04-mean-comparisons/M20-one-way-anova/lessons/L2.md) | 288 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M31-L3](../phase-05-nonparametric-tests/M31-mann-whitney-two-groups/lessons/L3.md) | 290 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M20-L1](../phase-04-mean-comparisons/M20-one-way-anova/lessons/L1.md) | 291 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M41-L1](../phase-07-correlation-agreement/M41-partial-other-coefficients/lessons/L1.md) | 291 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M19-L1](../phase-04-mean-comparisons/M19-paired-t-test/lessons/L1.md) | 292 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M30-L3](../phase-05-nonparametric-tests/M30-sign-wilcoxon-runs/lessons/L3.md) | 292 | 0 | 0 | 0 | 1 | 1 | 1 |
| [M33-L3](../phase-05-nonparametric-tests/M33-factorial-nonparametric/lessons/L3.md) | 294 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M50-L1](../phase-08-regression-modeling/M50-conditional-logistic/lessons/L1.md) | 294 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M35-L2](../phase-06-categorical-data/M35-chi-square-fisher/lessons/L2.md) | 295 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M55-L1](../phase-09-medical-research-methods/M55-linear-mixed-models/lessons/L1.md) | 296 | 0 | 0 | 0 | 1 | 1 | 1 |
| [M28-L3](../phase-04-mean-comparisons/M28-experimental-designs/lessons/L3.md) | 298 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M34-L3](../phase-06-categorical-data/M34-one-proportion-goodness-of-fit/lessons/L3.md) | 300 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M18-L1](../phase-04-mean-comparisons/M18-independent-t-test/lessons/L1.md) | 304 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M41-L2](../phase-07-correlation-agreement/M41-partial-other-coefficients/lessons/L2.md) | 304 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M29-L3](../phase-04-mean-comparisons/M29-equivalence-noninferiority/lessons/L3.md) | 305 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M73-L2](../phase-11-lab-genetics-omics/M73-laboratory-methods/lessons/L2.md) | 305 | 0 | 0 | 1 | 0 | 0 | 0 |
| [M76-L1](../phase-11-lab-genetics-omics/M76-cfa-sem/lessons/L1.md) | 305 | 0 | 0 | 2 | 0 | 0 | 0 |
| [M20-L3](../phase-04-mean-comparisons/M20-one-way-anova/lessons/L3.md) | 306 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M25-L1](../phase-04-mean-comparisons/M25-hotelling-t2/lessons/L1.md) | 307 | 0 | 0 | 5 | 1 | 1 | 1 |
| [M29-L1](../phase-04-mean-comparisons/M29-equivalence-noninferiority/lessons/L1.md) | 313 | 0 | 0 | 0 | 1 | 1 | 1 |
| [M73-L3](../phase-11-lab-genetics-omics/M73-laboratory-methods/lessons/L3.md) | 318 | 0 | 0 | 1 | 0 | 0 | 0 |
| [M14-L3](../phase-03-statistical-inference/M14-hypothesis-testing/lessons/L3.md) | 319 | 0 | 0 | 0 | 1 | 1 | 1 |
| [M14-L1](../phase-03-statistical-inference/M14-hypothesis-testing/lessons/L1.md) | 320 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M28-L1](../phase-04-mean-comparisons/M28-experimental-designs/lessons/L1.md) | 320 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M16-L2](../phase-03-statistical-inference/M16-assumptions-test-selection/lessons/L2.md) | 323 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M34-L1](../phase-06-categorical-data/M34-one-proportion-goodness-of-fit/lessons/L1.md) | 323 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M55-L2](../phase-09-medical-research-methods/M55-linear-mixed-models/lessons/L2.md) | 325 | 0 | 0 | 0 | 1 | 1 | 1 |
| [M76-L2](../phase-11-lab-genetics-omics/M76-cfa-sem/lessons/L2.md) | 327 | 0 | 0 | 1 | 0 | 0 | 0 |
| [M14-L2](../phase-03-statistical-inference/M14-hypothesis-testing/lessons/L2.md) | 330 | 0 | 0 | 0 | 1 | 1 | 1 |
| [M25-L2](../phase-04-mean-comparisons/M25-hotelling-t2/lessons/L2.md) | 330 | 0 | 0 | 7 | 1 | 1 | 1 |
| [M31-L2](../phase-05-nonparametric-tests/M31-mann-whitney-two-groups/lessons/L2.md) | 331 | 0 | 0 | 5 | 1 | 1 | 1 |
| [M15-L2](../phase-03-statistical-inference/M15-effect-size-power/lessons/L2.md) | 335 | 0 | 0 | 4 | 1 | 1 | 1 |
| [M27-L2](../phase-04-mean-comparisons/M27-mancova/lessons/L2.md) | 339 | 0 | 0 | 5 | 1 | 1 | 1 |
| [M33-L1](../phase-05-nonparametric-tests/M33-factorial-nonparametric/lessons/L1.md) | 339 | 0 | 0 | 4 | 1 | 1 | 1 |
| [M75-L2](../phase-11-lab-genetics-omics/M75-pca-efa/lessons/L2.md) | 339 | 0 | 0 | 1 | 0 | 0 | 0 |
| [M29-L2](../phase-04-mean-comparisons/M29-equivalence-noninferiority/lessons/L2.md) | 346 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M64-L2](../phase-09-medical-research-methods/M64-bayesian/lessons/L2.md) | 346 | 0 | 0 | 1 | 0 | 0 | 0 |
| [M13-L3](../phase-03-statistical-inference/M13-estimation-confidence-intervals/lessons/L3.md) | 347 | 0 | 0 | 5 | 1 | 1 | 1 |
| [M32-L2](../phase-05-nonparametric-tests/M32-kruskal-friedman-k-groups/lessons/L2.md) | 348 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M80-L2](../phase-11-lab-genetics-omics/M80-microbiome/lessons/L2.md) | 348 | 0 | 0 | 1 | 0 | 0 | 0 |
| [M15-L1](../phase-03-statistical-inference/M15-effect-size-power/lessons/L1.md) | 351 | 0 | 0 | 4 | 1 | 1 | 1 |
| [M49-L1](../phase-08-regression-modeling/M49-binary-logistic/lessons/L1.md) | 354 | 0 | 0 | 4 | 1 | 1 | 1 |
| [M13-L1](../phase-03-statistical-inference/M13-estimation-confidence-intervals/lessons/L1.md) | 355 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M30-L2](../phase-05-nonparametric-tests/M30-sign-wilcoxon-runs/lessons/L2.md) | 355 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M81-L2](../phase-11-lab-genetics-omics/M81-prediction-ml/lessons/L2.md) | 359 | 0 | 0 | 0 | 0 | 0 | 0 |
| [M13-L2](../phase-03-statistical-inference/M13-estimation-confidence-intervals/lessons/L2.md) | 361 | 0 | 0 | 4 | 1 | 1 | 1 |
| [M64-L1](../phase-09-medical-research-methods/M64-bayesian/lessons/L1.md) | 362 | 0 | 0 | 3 | 0 | 0 | 0 |
| [M16-L3](../phase-03-statistical-inference/M16-assumptions-test-selection/lessons/L3.md) | 364 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M63-L2](../phase-09-medical-research-methods/M63-bootstrap-permutation/lessons/L2.md) | 364 | 0 | 0 | 2 | 0 | 0 | 0 |
| [M75-L1](../phase-11-lab-genetics-omics/M75-pca-efa/lessons/L1.md) | 368 | 0 | 0 | 2 | 0 | 0 | 0 |
| [M63-L1](../phase-09-medical-research-methods/M63-bootstrap-permutation/lessons/L1.md) | 370 | 0 | 0 | 0 | 0 | 0 | 0 |
| [M15-L3](../phase-03-statistical-inference/M15-effect-size-power/lessons/L3.md) | 375 | 0 | 0 | 0 | 1 | 1 | 1 |
| [M16-L4](../phase-03-statistical-inference/M16-assumptions-test-selection/lessons/L4.md) | 376 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M26-L2](../phase-04-mean-comparisons/M26-manova/lessons/L2.md) | 378 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M33-L2](../phase-05-nonparametric-tests/M33-factorial-nonparametric/lessons/L2.md) | 388 | 0 | 0 | 4 | 1 | 1 | 1 |
| [M81-L1](../phase-11-lab-genetics-omics/M81-prediction-ml/lessons/L1.md) | 388 | 0 | 0 | 1 | 0 | 0 | 0 |
| [M16-L1](../phase-03-statistical-inference/M16-assumptions-test-selection/lessons/L1.md) | 390 | 1 | 0 | 1 | 1 | 1 | 1 |
| [M73-L1](../phase-11-lab-genetics-omics/M73-laboratory-methods/lessons/L1.md) | 390 | 0 | 0 | 2 | 0 | 0 | 0 |
| [M62-L3](../phase-09-medical-research-methods/M62-missing-data-imputation/lessons/L3.md) | 391 | 0 | 0 | 0 | 0 | 0 | 0 |
| [M80-L1](../phase-11-lab-genetics-omics/M80-microbiome/lessons/L1.md) | 391 | 0 | 0 | 1 | 0 | 0 | 0 |
| [M28-L2](../phase-04-mean-comparisons/M28-experimental-designs/lessons/L2.md) | 399 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M70-L1](../phase-10-time-series-spatial/M70-time-series/lessons/L1.md) | 399 | 0 | 0 | 2 | 0 | 0 | 0 |
| [M70-L2](../phase-10-time-series-spatial/M70-time-series/lessons/L2.md) | 409 | 0 | 0 | 1 | 0 | 0 | 0 |
| [M23-L2](../phase-04-mean-comparisons/M23-two-way-rm-mixed-anova/lessons/L2.md) | 424 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M23-L1](../phase-04-mean-comparisons/M23-two-way-rm-mixed-anova/lessons/L1.md) | 434 | 0 | 0 | 4 | 1 | 1 | 1 |
| [M24-L2](../phase-04-mean-comparisons/M24-ancova/lessons/L2.md) | 436 | 0 | 0 | 8 | 1 | 1 | 1 |
| [M23-L3](../phase-04-mean-comparisons/M23-two-way-rm-mixed-anova/lessons/L3.md) | 451 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M24-L3](../phase-04-mean-comparisons/M24-ancova/lessons/L3.md) | 458 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M62-L2](../phase-09-medical-research-methods/M62-missing-data-imputation/lessons/L2.md) | 467 | 0 | 0 | 1 | 0 | 0 | 0 |
| [M24-L1](../phase-04-mean-comparisons/M24-ancova/lessons/L1.md) | 468 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M12-L1](../phase-02-probability-distributions/M12-sampling-distribution-clt/lessons/L1-sampling.md) | 472 | 0 | 0 | 1 | 1 | 1 | 1 |
| [M10-L3](../phase-02-probability-distributions/M10-discrete-distributions/lessons/L3-hypergeometric.md) | 473 | 0 | 0 | 6 | 1 | 1 | 1 |
| [M11-L2](../phase-02-probability-distributions/M11-continuous-distributions-normality/lessons/L2-positive.md) | 476 | 0 | 0 | 9 | 1 | 1 | 1 |
| [M12-L2](../phase-02-probability-distributions/M12-sampling-distribution-clt/lessons/L2-standard-error.md) | 479 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M21-L3](../phase-04-mean-comparisons/M21-two-way-factorial-anova/lessons/L3.md) | 497 | 0 | 0 | 8 | 1 | 1 | 1 |
| [M10-L1](../phase-02-probability-distributions/M10-discrete-distributions/lessons/L1-binomial.md) | 501 | 0 | 0 | 4 | 1 | 1 | 1 |
| [M11-L1](../phase-02-probability-distributions/M11-continuous-distributions-normality/lessons/L1-normal.md) | 505 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M22-L2](../phase-04-mean-comparisons/M22-repeated-measures-anova/lessons/L2.md) | 511 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M22-L3](../phase-04-mean-comparisons/M22-repeated-measures-anova/lessons/L3.md) | 527 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M21-L2](../phase-04-mean-comparisons/M21-two-way-factorial-anova/lessons/L2.md) | 540 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M12-L3](../phase-02-probability-distributions/M12-sampling-distribution-clt/lessons/L3-clt.md) | 544 | 1 | 0 | 0 | 1 | 1 | 1 |
| [M10-L2](../phase-02-probability-distributions/M10-discrete-distributions/lessons/L2-counts.md) | 555 | 0 | 0 | 5 | 1 | 1 | 1 |
| [M17-L2](../phase-04-mean-comparisons/M17-one-sample-t-z-test/lessons/L2.md) | 567 | 0 | 0 | 3 | 0 | 1 | 1 |
| [M17-L3](../phase-04-mean-comparisons/M17-one-sample-t-z-test/lessons/L3.md) | 567 | 0 | 0 | 0 | 0 | 1 | 1 |
| [M77-README](../phase-11-lab-genetics-omics/M77-cluster-heatmap/lessons/README.md) | 608 | 0 | 0 | 3 | 0 | 0 | 0 |
| [M11-L3](../phase-02-probability-distributions/M11-continuous-distributions-normality/lessons/L3-reference.md) | 624 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M21-L1](../phase-04-mean-comparisons/M21-two-way-factorial-anova/lessons/L1.md) | 662 | 0 | 0 | 6 | 1 | 1 | 1 |
| [M22-L1](../phase-04-mean-comparisons/M22-repeated-measures-anova/lessons/L1.md) | 675 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M09-L3](../phase-02-probability-distributions/M09-probability-bayes/lessons/L3-bayes.md) | 701 | 0 | 0 | 8 | 0 | 1 | 1 |
| [M78-README](../phase-11-lab-genetics-omics/M78-discriminant-multivariate/lessons/README.md) | 703 | 0 | 0 | 2 | 0 | 0 | 0 |
| [M09-L2](../phase-02-probability-distributions/M09-probability-bayes/lessons/L2-conditional.md) | 705 | 0 | 0 | 6 | 0 | 1 | 1 |
| [M19-README](../phase-04-mean-comparisons/M19-paired-t-test/lessons/README.md) | 718 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M18-README](../phase-04-mean-comparisons/M18-independent-t-test/lessons/README.md) | 743 | 0 | 0 | 4 | 1 | 1 | 1 |
| [M68-README](../phase-09-medical-research-methods/M68-meta-analysis/lessons/README.md) | 756 | 0 | 0 | 6 | 0 | 0 | 0 |
| [M79-README](../phase-11-lab-genetics-omics/M79-gene-expression-genetics/lessons/README.md) | 776 | 0 | 0 | 2 | 0 | 0 | 0 |
| [M65-README](../phase-09-medical-research-methods/M65-mediation-moderation/lessons/README.md) | 782 | 0 | 0 | 3 | 0 | 0 | 0 |
| [M74-README](../phase-11-lab-genetics-omics/M74-censored-dilution-lab-data/lessons/README.md) | 798 | 0 | 0 | 3 | 0 | 0 | 0 |
| [M67-README](../phase-09-medical-research-methods/M67-clinical-trials/lessons/README.md) | 801 | 0 | 0 | 1 | 0 | 0 | 0 |
| [M09-L1](../phase-02-probability-distributions/M09-probability-bayes/lessons/L1-events.md) | 819 | 0 | 0 | 7 | 0 | 1 | 1 |
| [M72-README](../phase-10-time-series-spatial/M72-spatial-regression-spatiotemporal/lessons/README.md) | 822 | 0 | 0 | 4 | 0 | 0 | 0 |
| [M71-README](../phase-10-time-series-spatial/M71-disease-mapping-spatial-clusters/lessons/README.md) | 828 | 0 | 0 | 2 | 0 | 0 | 0 |
| [M69-README](../phase-09-medical-research-methods/M69-complex-survey/lessons/README.md) | 860 | 0 | 0 | 3 | 0 | 0 | 0 |
| [M08-L2](../phase-01-data-description/M08-data-visualization/lessons/L2-groups-and-relationships.md) | 875 | 2 | 1 | 3 | 1 | 1 | 1 |
| [M08-L3](../phase-01-data-description/M08-data-visualization/lessons/L3-followup-and-table-one.md) | 886 | 1 | 0 | 1 | 1 | 1 | 1 |
| [M51-README](../phase-08-regression-modeling/M51-multinomial-ordinal-logistic/lessons/README.md) | 899 | 0 | 0 | 5 | 1 | 1 | 1 |
| [M25-README](../phase-04-mean-comparisons/M25-hotelling-t2/lessons/README.md) | 905 | 0 | 0 | 9 | 0 | 0 | 0 |
| [M17-L1](../phase-04-mean-comparisons/M17-one-sample-t-z-test/lessons/L1.md) | 908 | 0 | 0 | 4 | 0 | 1 | 1 |
| [M66-README](../phase-09-medical-research-methods/M66-causal-inference/lessons/README.md) | 915 | 0 | 0 | 4 | 0 | 0 | 0 |
| [M59-README](../phase-09-medical-research-methods/M59-competing-risks/lessons/README.md) | 938 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M08-L1](../phase-01-data-description/M08-data-visualization/lessons/L1-distributions.md) | 965 | 2 | 0 | 3 | 1 | 1 | 1 |
| [M50-README](../phase-08-regression-modeling/M50-conditional-logistic/lessons/README.md) | 989 | 0 | 0 | 6 | 1 | 1 | 1 |
| [M29-README](../phase-04-mean-comparisons/M29-equivalence-noninferiority/lessons/README.md) | 994 | 1 | 0 | 5 | 0 | 0 | 0 |
| [M31-README](../phase-05-nonparametric-tests/M31-mann-whitney-two-groups/lessons/README.md) | 994 | 1 | 0 | 6 | 0 | 0 | 0 |
| [M30-README](../phase-05-nonparametric-tests/M30-sign-wilcoxon-runs/lessons/README.md) | 1015 | 0 | 0 | 6 | 0 | 0 | 0 |
| [M76-README](../phase-11-lab-genetics-omics/M76-cfa-sem/lessons/README.md) | 1031 | 0 | 0 | 5 | 0 | 0 | 0 |
| [M23-README](../phase-04-mean-comparisons/M23-two-way-rm-mixed-anova/lessons/README.md) | 1037 | 0 | 0 | 6 | 0 | 0 | 0 |
| [M63-README](../phase-09-medical-research-methods/M63-bootstrap-permutation/lessons/README.md) | 1037 | 0 | 0 | 4 | 0 | 0 | 0 |
| [M64-README](../phase-09-medical-research-methods/M64-bayesian/lessons/README.md) | 1038 | 0 | 0 | 5 | 0 | 0 | 0 |
| [M27-README](../phase-04-mean-comparisons/M27-mancova/lessons/README.md) | 1045 | 0 | 0 | 9 | 0 | 0 | 0 |
| [M14-README](../phase-03-statistical-inference/M14-hypothesis-testing/lessons/README.md) | 1051 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M24-README](../phase-04-mean-comparisons/M24-ancova/lessons/README.md) | 1053 | 0 | 0 | 9 | 0 | 0 | 0 |
| [M75-README](../phase-11-lab-genetics-omics/M75-pca-efa/lessons/README.md) | 1076 | 0 | 0 | 3 | 0 | 0 | 0 |
| [M30-L1](../phase-05-nonparametric-tests/M30-sign-wilcoxon-runs/lessons/L1.md) | 1087 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M82-README](../phase-12-reporting-projects/M82-reporting-reproducibility/lessons/README.md) | 1087 | 0 | 0 | 4 | 0 | 0 | 0 |
| [M80-README](../phase-11-lab-genetics-omics/M80-microbiome/lessons/README.md) | 1100 | 0 | 0 | 2 | 0 | 0 | 0 |
| [M20-README](../phase-04-mean-comparisons/M20-one-way-anova/lessons/README.md) | 1107 | 0 | 0 | 11 | 0 | 0 | 0 |
| [M13-README](../phase-03-statistical-inference/M13-estimation-confidence-intervals/lessons/README.md) | 1110 | 0 | 0 | 14 | 1 | 1 | 1 |
| [M22-README](../phase-04-mean-comparisons/M22-repeated-measures-anova/lessons/README.md) | 1125 | 1 | 0 | 4 | 0 | 0 | 0 |
| [M15-README](../phase-03-statistical-inference/M15-effect-size-power/lessons/README.md) | 1128 | 0 | 0 | 9 | 1 | 1 | 1 |
| [M81-README](../phase-11-lab-genetics-omics/M81-prediction-ml/lessons/README.md) | 1149 | 0 | 0 | 2 | 0 | 0 | 0 |
| [M45-README](../phase-07-correlation-agreement/M45-multiple-testing/lessons/README.md) | 1175 | 0 | 0 | 6 | 1 | 1 | 1 |
| [M28-README](../phase-04-mean-comparisons/M28-experimental-designs/lessons/README.md) | 1181 | 0 | 0 | 5 | 0 | 0 | 0 |
| [M03-README](../phase-00-biostatistics-basics/M03-population-sampling-study-design/lessons/README.md) | 1187 | 0 | 0 | 1 | 0 | 0 | 0 |
| [M42-README](../phase-07-correlation-agreement/M42-kappa-agreement/lessons/README.md) | 1199 | 0 | 0 | 7 | 1 | 1 | 1 |
| [M54-README](../phase-08-regression-modeling/M54-model-selection-validation/lessons/README.md) | 1200 | 0 | 0 | 6 | 1 | 1 | 1 |
| [M70-README](../phase-10-time-series-spatial/M70-time-series/lessons/README.md) | 1208 | 0 | 0 | 3 | 0 | 0 | 0 |
| [M26-README](../phase-04-mean-comparisons/M26-manova/lessons/README.md) | 1210 | 0 | 0 | 9 | 0 | 0 | 0 |
| [M36-README](../phase-06-categorical-data/M36-trend-ordinal-tables/lessons/README.md) | 1211 | 0 | 0 | 9 | 1 | 1 | 1 |
| [M52-README](../phase-08-regression-modeling/M52-glm-count-loglinear/lessons/README.md) | 1232 | 0 | 0 | 8 | 1 | 1 | 1 |
| [M38-README](../phase-06-categorical-data/M38-cochran-mantel-haenszel/lessons/README.md) | 1236 | 0 | 0 | 5 | 1 | 1 | 1 |
| [M43-README](../phase-07-correlation-agreement/M43-icc-bland-altman-method-comparison/lessons/README.md) | 1242 | 0 | 0 | 9 | 1 | 1 | 1 |
| [M44-README](../phase-07-correlation-agreement/M44-reliability-irt/lessons/README.md) | 1242 | 0 | 0 | 7 | 1 | 1 | 1 |
| [M02-L5](../phase-00-biostatistics-basics/M02-math-prerequisites/lessons/L5-tables-as-matrices.md) | 1248 | 0 | 0 | 21 | 1 | 1 | 1 |
| [M40-README](../phase-07-correlation-agreement/M40-correlation/lessons/README.md) | 1278 | 0 | 0 | 6 | 1 | 1 | 1 |
| [M01-README](../phase-00-biostatistics-basics/M01-data-and-variables/lessons/README.md) | 1292 | 0 | 0 | 3 | 0 | 0 | 0 |
| [M07-L3](../phase-01-data-description/M07-categorical-frequency-tables/lessons/L3-comparing-reporting.md) | 1313 | 0 | 0 | 14 | 0 | 1 | 1 |
| [M35-README](../phase-06-categorical-data/M35-chi-square-fisher/lessons/README.md) | 1315 | 0 | 0 | 11 | 1 | 1 | 1 |
| [M37-README](../phase-06-categorical-data/M37-mcnemar-cochran-q/lessons/README.md) | 1317 | 0 | 0 | 7 | 1 | 1 | 1 |
| [M61-README](../phase-09-medical-research-methods/M61-sample-size-power/lessons/README.md) | 1321 | 0 | 0 | 6 | 1 | 1 | 1 |
| [M16-README](../phase-03-statistical-inference/M16-assumptions-test-selection/lessons/README.md) | 1333 | 1 | 0 | 8 | 1 | 1 | 1 |
| [M53-README](../phase-08-regression-modeling/M53-nonlinear-dose-response-growth/lessons/README.md) | 1335 | 0 | 0 | 7 | 1 | 1 | 1 |
| [M60-README](../phase-09-medical-research-methods/M60-diagnostic-accuracy-roc/lessons/README.md) | 1336 | 0 | 0 | 7 | 1 | 1 | 1 |
| [M39-README](../phase-06-categorical-data/M39-epidemiologic-measures/lessons/README.md) | 1342 | 0 | 0 | 10 | 1 | 1 | 1 |
| [M05-L3](../phase-01-data-description/M05-central-tendency-dispersion/lessons/L3-sd-vs-sem.md) | 1343 | 0 | 0 | 20 | 0 | 1 | 1 |
| [M41-README](../phase-07-correlation-agreement/M41-partial-other-coefficients/lessons/README.md) | 1443 | 0 | 0 | 9 | 1 | 1 | 1 |
| [M05-L4](../phase-01-data-description/M05-central-tendency-dispersion/lessons/L4-choosing-and-reporting.md) | 1454 | 0 | 0 | 3 | 0 | 1 | 1 |
| [M57-README](../phase-09-medical-research-methods/M57-survival-km-logrank/lessons/README.md) | 1488 | 0 | 0 | 8 | 1 | 1 | 1 |
| [M73-README](../phase-11-lab-genetics-omics/M73-laboratory-methods/lessons/README.md) | 1497 | 0 | 0 | 5 | 0 | 0 | 0 |
| [M06-L4](../phase-01-data-description/M06-distribution-shape-outliers/lessons/L4-transformations.md) | 1512 | 0 | 0 | 13 | 0 | 1 | 1 |
| [M07-L1](../phase-01-data-description/M07-categorical-frequency-tables/lessons/L1-frequency-tables.md) | 1513 | 0 | 0 | 9 | 0 | 1 | 1 |
| [M06-L2](../phase-01-data-description/M06-distribution-shape-outliers/lessons/L2-skewness-kurtosis.md) | 1533 | 0 | 0 | 9 | 0 | 1 | 1 |
| [M48-README](../phase-08-regression-modeling/M48-splines-robust-quantile/lessons/README.md) | 1534 | 0 | 0 | 22 | 1 | 1 | 1 |
| [M56-README](../phase-09-medical-research-methods/M56-glmm-gee/lessons/README.md) | 1544 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M62-README](../phase-09-medical-research-methods/M62-missing-data-imputation/lessons/README.md) | 1559 | 0 | 0 | 5 | 1 | 1 | 1 |
| [M46-README](../phase-08-regression-modeling/M46-simple-linear-regression/lessons/README.md) | 1608 | 0 | 0 | 17 | 1 | 1 | 1 |
| [M02-README](../phase-00-biostatistics-basics/M02-math-prerequisites/lessons/README.md) | 1616 | 0 | 0 | 15 | 0 | 0 | 0 |
| [M12-README](../phase-02-probability-distributions/M12-sampling-distribution-clt/lessons/README.md) | 1628 | 1 | 0 | 4 | 1 | 1 | 1 |
| [M55-README](../phase-09-medical-research-methods/M55-linear-mixed-models/lessons/README.md) | 1630 | 0 | 0 | 5 | 1 | 1 | 1 |
| [M10-README](../phase-02-probability-distributions/M10-discrete-distributions/lessons/README.md) | 1640 | 0 | 0 | 15 | 1 | 1 | 1 |
| [M47-README](../phase-08-regression-modeling/M47-multiple-linear-regression/lessons/README.md) | 1645 | 0 | 0 | 14 | 1 | 1 | 1 |
| [M06-L1](../phase-01-data-description/M06-distribution-shape-outliers/lessons/L1-percentiles-quartiles.md) | 1648 | 0 | 0 | 12 | 0 | 1 | 1 |
| [M07-L2](../phase-01-data-description/M07-categorical-frequency-tables/lessons/L2-contingency-tables.md) | 1670 | 0 | 0 | 22 | 0 | 1 | 1 |
| [M11-README](../phase-02-probability-distributions/M11-continuous-distributions-normality/lessons/README.md) | 1720 | 1 | 0 | 15 | 1 | 1 | 1 |
| [M21-README](../phase-04-mean-comparisons/M21-two-way-factorial-anova/lessons/README.md) | 1722 | 0 | 0 | 17 | 1 | 1 | 1 |
| [M05-L1](../phase-01-data-description/M05-central-tendency-dispersion/lessons/L1-central-tendency.md) | 1739 | 0 | 0 | 16 | 0 | 1 | 1 |
| [M33-README](../phase-05-nonparametric-tests/M33-factorial-nonparametric/lessons/README.md) | 1740 | 1 | 0 | 18 | 0 | 0 | 0 |
| [M49-README](../phase-08-regression-modeling/M49-binary-logistic/lessons/README.md) | 1757 | 0 | 0 | 15 | 1 | 1 | 1 |
| [M34-README](../phase-06-categorical-data/M34-one-proportion-goodness-of-fit/lessons/README.md) | 1842 | 0 | 0 | 8 | 0 | 0 | 0 |
| [M04-L4](../phase-00-biostatistics-basics/M04-data-preparation-cleaning/lessons/L4-merge-append-aggregate.md) | 1864 | 0 | 0 | 3 | 0 | 1 | 1 |
| [M04-L1](../phase-00-biostatistics-basics/M04-data-preparation-cleaning/lessons/L1-workflow.md) | 1906 | 0 | 0 | 2 | 0 | 1 | 1 |
| [M03-L1](../phase-00-biostatistics-basics/M03-population-sampling-study-design/lessons/L1-population-sample.md) | 1928 | 0 | 0 | 2 | 0 | 1 | 1 |
| [M05-L2](../phase-01-data-description/M05-central-tendency-dispersion/lessons/L2-dispersion.md) | 1934 | 0 | 0 | 25 | 0 | 1 | 1 |
| [M58-README](../phase-09-medical-research-methods/M58-survival-cox-multistate/lessons/README.md) | 1955 | 0 | 0 | 8 | 1 | 1 | 1 |
| [M01-L2](../phase-00-biostatistics-basics/M01-data-and-variables/lessons/L2-variable-types-and-scales.md) | 1993 | 0 | 0 | 2 | 1 | 1 | 1 |
| [M06-L3](../phase-01-data-description/M06-distribution-shape-outliers/lessons/L3-outliers.md) | 2028 | 0 | 0 | 13 | 0 | 1 | 1 |
| [M02-L2](../phase-00-biostatistics-basics/M02-math-prerequisites/lessons/L2-notation-sigma.md) | 2063 | 0 | 0 | 55 | 0 | 1 | 1 |
| [M02-L4](../phase-00-biostatistics-basics/M02-math-prerequisites/lessons/L4-functions-lines-growth.md) | 2095 | 0 | 0 | 36 | 0 | 1 | 1 |
| [M01-L1](../phase-00-biostatistics-basics/M01-data-and-variables/lessons/L1-data-observation-variable.md) | 2113 | 0 | 0 | 0 | 1 | 1 | 1 |
| [M32-README](../phase-05-nonparametric-tests/M32-kruskal-friedman-k-groups/lessons/README.md) | 2132 | 0 | 0 | 9 | 0 | 0 | 0 |
| [M01-L4](../phase-00-biostatistics-basics/M01-data-and-variables/lessons/L4-missing-data-and-measurement-error.md) | 2167 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M17-README](../phase-04-mean-comparisons/M17-one-sample-t-z-test/lessons/README.md) | 2175 | 0 | 0 | 7 | 0 | 1 | 1 |
| [M01-L3](../phase-00-biostatistics-basics/M01-data-and-variables/lessons/L3-dataset-structure.md) | 2226 | 0 | 0 | 3 | 1 | 1 | 1 |
| [M04-L3](../phase-00-biostatistics-basics/M04-data-preparation-cleaning/lessons/L3-recode-compute.md) | 2235 | 0 | 0 | 22 | 0 | 1 | 1 |
| [M03-L3](../phase-00-biostatistics-basics/M03-population-sampling-study-design/lessons/L3-error-and-bias.md) | 2249 | 0 | 0 | 5 | 0 | 1 | 1 |
| [M04-L2](../phase-00-biostatistics-basics/M04-data-preparation-cleaning/lessons/L2-detecting-errors.md) | 2252 | 0 | 0 | 10 | 0 | 1 | 1 |
| [M02-L3](../phase-00-biostatistics-basics/M02-math-prerequisites/lessons/L3-powers-roots-logs.md) | 2331 | 0 | 0 | 47 | 0 | 1 | 1 |
| [M07-README](../phase-01-data-description/M07-categorical-frequency-tables/lessons/README.md) | 2335 | 0 | 0 | 21 | 0 | 0 | 0 |
| [M09-README](../phase-02-probability-distributions/M09-probability-bayes/lessons/README.md) | 2355 | 0 | 0 | 21 | 0 | 1 | 1 |
| [M02-L1](../phase-00-biostatistics-basics/M02-math-prerequisites/lessons/L1-numbers-percent-ratio.md) | 2367 | 0 | 0 | 64 | 0 | 1 | 1 |
| [M03-L2](../phase-00-biostatistics-basics/M03-population-sampling-study-design/lessons/L2-sampling-methods.md) | 2451 | 0 | 0 | 10 | 0 | 1 | 1 |
| [M03-L5](../phase-00-biostatistics-basics/M03-population-sampling-study-design/lessons/L5-causation-randomization.md) | 2707 | 0 | 0 | 4 | 0 | 1 | 1 |
| [M03-L4](../phase-00-biostatistics-basics/M03-population-sampling-study-design/lessons/L4-study-designs.md) | 2713 | 0 | 0 | 8 | 0 | 1 | 1 |
| [M08-README](../phase-01-data-description/M08-data-visualization/lessons/README.md) | 2970 | 5 | 1 | 7 | 1 | 1 | 1 |
| [M06-README](../phase-01-data-description/M06-distribution-shape-outliers/lessons/README.md) | 3620 | 0 | 0 | 22 | 0 | 0 | 0 |
| [M05-README](../phase-01-data-description/M05-central-tendency-dispersion/lessons/README.md) | 3644 | 0 | 0 | 34 | 0 | 0 | 0 |
| [M04-README](../phase-00-biostatistics-basics/M04-data-preparation-cleaning/lessons/README.md) | 4136 | 0 | 0 | 16 | 0 | 0 | 0 |
