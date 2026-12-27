# ممیزی عمق درس‌ها پس از افزودن کارگاه‌ها

82 ماژول و 292 صفحهٔ درس بررسی شد. 0 ماژول و 0 صفحه شکل ندارند. 0 ماژول کمتر از دو فیلم شناسایی‌شده دارند.

بازسازی با `python3 tools/depth_audit.py --current` از ریشهٔ مخزن. دامنه طبق PROGRESS از M01 تا M82 است. M83 تا M89 در نقشهٔ دوره بیرون این دامنه‌اند.

تمرین‌های تکمیلی با شناسه‌های IDEA، HAND، FIG و PUBLIC جداگانه با `python3 tools/check_answers.py` بررسی می‌شوند. شکل‌های مشترک در چند صفحه تکرار شده‌اند.

- اولویت با میانگین کمتر واژه در هر صفحه است. در تساوی، شناسه تعیین‌کننده است. شمارش با جداسازی روی فاصله‌های سفید، همراه نشانه‌های Markdown است. صفحهٔ یکپارچه و فایل‌های L جدا شمرده می‌شوند و همپوشانی متن دارند. این شاخص فقط طول متن را می‌سنجد.
- شکل شمار درج تصویر Markdown، برچسب img و بلوک Mermaid است. فرمول شمار عبارت‌های محصور در نشانه‌های ریاضی دلار یا پرانتز و کروشهٔ LaTeX است. «سطر احتمالی» سطر دارای نشانهٔ محاسبه بیرون این عبارت‌هاست. [نیاز به بازبینی: فرمول‌های متنی با محاسبه و عدد گزارش‌شده همپوشانی دارند.]
- هر ستون سطح، شمار صفحه‌هایی است که نام آن سطح در تیتر آمده است. در جدول صفحه‌ها ۱ نشانهٔ وجود تیتر است. کیفیت توضیح بررسی نشده است.
- تمرین و پاسخ بر پایهٔ شناسه‌های یکتای بانک اصلی طبق check_course.py است. تا M48 فایل module.md و پس از آن فایل‌های L ملاک‌اند. بی‌پاسخ یعنی شناسهٔ پرسش در پاسخ‌ها پیدا نشد.
- فیلم شمار شناسه‌های یکتای مستقیم YouTube و نشانی‌های PyVideo در Markdown و JSON کل ماژول است. فهرست پخش و نمایهٔ ناشر شمرده نشده‌اند. پیوندها در این مرحله بازبینی نشده‌اند.

## ترتیب پیشنهادی ماژول‌ها

| رتبه | ماژول | میانگین | کل واژه | صفحه | شکل | فرمول | سطر احتمالی | مقدماتی | متوسط | پیشرفته | تمرین | پاسخ | بی‌پاسخ | فیلم |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [M29](../phase-04-mean-comparisons/M29-equivalence-noninferiority/lessons/README.md) | 1368.5 | 5474 | 4 | 5 | 0 | 18 | 3 | 3 | 3 | 30 | 30 | 0 | 7 |
| 2 | [M27](../phase-04-mean-comparisons/M27-mancova/lessons/README.md) | 1428.5 | 5714 | 4 | 6 | 0 | 24 | 3 | 3 | 4 | 30 | 30 | 0 | 7 |
| 3 | [M38](../phase-06-categorical-data/M38-cochran-mantel-haenszel/lessons/README.md) | 1441.8 | 5767 | 4 | 4 | 0 | 15 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 4 | [M36](../phase-06-categorical-data/M36-trend-ordinal-tables/lessons/README.md) | 1467.5 | 5870 | 4 | 4 | 0 | 24 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 5 | [M31](../phase-05-nonparametric-tests/M31-mann-whitney-two-groups/lessons/README.md) | 1476.5 | 5906 | 4 | 9 | 0 | 20 | 3 | 3 | 3 | 30 | 30 | 0 | 6 |
| 6 | [M45](../phase-07-correlation-agreement/M45-multiple-testing/lessons/README.md) | 1495.8 | 5983 | 4 | 4 | 0 | 15 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 7 | [M08](../phase-01-data-description/M08-data-visualization/lessons/README.md) | 1544.8 | 6179 | 4 | 14 | 2 | 15 | 4 | 4 | 4 | 30 | 30 | 0 | 4 |
| 8 | [M44](../phase-07-correlation-agreement/M44-reliability-irt/lessons/README.md) | 1554.8 | 6219 | 4 | 4 | 0 | 18 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 9 | [M19](../phase-04-mean-comparisons/M19-paired-t-test/lessons/README.md) | 1570.2 | 6281 | 4 | 6 | 0 | 21 | 4 | 4 | 4 | 30 | 30 | 0 | 5 |
| 10 | [M43](../phase-07-correlation-agreement/M43-icc-bland-altman-method-comparison/lessons/README.md) | 1577.5 | 6310 | 4 | 4 | 0 | 26 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 11 | [M52](../phase-08-regression-modeling/M52-glm-count-loglinear/lessons/README.md) | 1627.2 | 6509 | 4 | 4 | 0 | 20 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 12 | [M59](../phase-09-medical-research-methods/M59-competing-risks/lessons/README.md) | 1632.7 | 4898 | 3 | 5 | 0 | 12 | 3 | 3 | 3 | 30 | 30 | 0 | 2 |
| 13 | [M79](../phase-11-lab-genetics-omics/M79-gene-expression-genetics/lessons/README.md) | 1641.0 | 1641 | 1 | 1 | 0 | 3 | 1 | 1 | 1 | 30 | 30 | 0 | 2 |
| 14 | [M74](../phase-11-lab-genetics-omics/M74-censored-dilution-lab-data/lessons/README.md) | 1645.0 | 1645 | 1 | 1 | 0 | 4 | 1 | 1 | 1 | 30 | 30 | 0 | 2 |
| 15 | [M17](../phase-04-mean-comparisons/M17-one-sample-t-z-test/lessons/README.md) | 1657.0 | 6628 | 4 | 4 | 0 | 15 | 0 | 4 | 4 | 30 | 30 | 0 | 7 |
| 16 | [M72](../phase-10-time-series-spatial/M72-spatial-regression-spatiotemporal/lessons/README.md) | 1659.0 | 1659 | 1 | 1 | 0 | 5 | 1 | 1 | 1 | 30 | 30 | 0 | 3 |
| 17 | [M67](../phase-09-medical-research-methods/M67-clinical-trials/lessons/README.md) | 1667.0 | 1667 | 1 | 1 | 0 | 2 | 1 | 1 | 1 | 30 | 30 | 0 | 3 |
| 18 | [M71](../phase-10-time-series-spatial/M71-disease-mapping-spatial-clusters/lessons/README.md) | 1672.0 | 1672 | 1 | 1 | 0 | 3 | 1 | 1 | 1 | 30 | 30 | 0 | 2 |
| 19 | [M69](../phase-09-medical-research-methods/M69-complex-survey/lessons/README.md) | 1688.0 | 1688 | 1 | 1 | 0 | 4 | 1 | 1 | 1 | 30 | 30 | 0 | 3 |
| 20 | [M54](../phase-08-regression-modeling/M54-model-selection-validation/lessons/README.md) | 1692.2 | 6769 | 4 | 4 | 0 | 17 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 21 | [M46](../phase-08-regression-modeling/M46-simple-linear-regression/lessons/README.md) | 1711.8 | 6847 | 4 | 6 | 14 | 26 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 22 | [M09](../phase-02-probability-distributions/M09-probability-bayes/lessons/README.md) | 1717.0 | 6868 | 4 | 4 | 0 | 43 | 0 | 4 | 4 | 30 | 30 | 0 | 6 |
| 23 | [M53](../phase-08-regression-modeling/M53-nonlinear-dose-response-growth/lessons/README.md) | 1717.0 | 6868 | 4 | 4 | 0 | 27 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 24 | [M40](../phase-07-correlation-agreement/M40-correlation/lessons/README.md) | 1727.8 | 6911 | 4 | 6 | 0 | 16 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 25 | [M68](../phase-09-medical-research-methods/M68-meta-analysis/lessons/README.md) | 1741.0 | 1741 | 1 | 1 | 0 | 9 | 1 | 1 | 1 | 30 | 30 | 0 | 3 |
| 26 | [M47](../phase-08-regression-modeling/M47-multiple-linear-regression/lessons/README.md) | 1745.0 | 6980 | 4 | 4 | 16 | 27 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 27 | [M20](../phase-04-mean-comparisons/M20-one-way-anova/lessons/README.md) | 1746.5 | 6986 | 4 | 4 | 0 | 35 | 3 | 3 | 3 | 30 | 30 | 0 | 6 |
| 28 | [M42](../phase-07-correlation-agreement/M42-kappa-agreement/lessons/README.md) | 1747.8 | 6991 | 4 | 4 | 0 | 15 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 29 | [M14](../phase-03-statistical-inference/M14-hypothesis-testing/lessons/README.md) | 1766.0 | 7064 | 4 | 6 | 0 | 8 | 4 | 4 | 4 | 30 | 30 | 0 | 8 |
| 30 | [M49](../phase-08-regression-modeling/M49-binary-logistic/lessons/README.md) | 1772.0 | 7088 | 4 | 4 | 0 | 25 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 31 | [M57](../phase-09-medical-research-methods/M57-survival-km-logrank/lessons/README.md) | 1777.5 | 7110 | 4 | 4 | 12 | 15 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 32 | [M66](../phase-09-medical-research-methods/M66-causal-inference/lessons/README.md) | 1779.0 | 1779 | 1 | 1 | 0 | 5 | 1 | 1 | 1 | 30 | 30 | 0 | 2 |
| 33 | [M24](../phase-04-mean-comparisons/M24-ancova/lessons/README.md) | 1808.2 | 7233 | 4 | 4 | 12 | 24 | 4 | 4 | 4 | 30 | 30 | 0 | 6 |
| 34 | [M23](../phase-04-mean-comparisons/M23-two-way-rm-mixed-anova/lessons/README.md) | 1813.8 | 7255 | 4 | 4 | 10 | 17 | 4 | 4 | 4 | 30 | 30 | 0 | 7 |
| 35 | [M37](../phase-06-categorical-data/M37-mcnemar-cochran-q/lessons/README.md) | 1815.0 | 7260 | 4 | 4 | 0 | 16 | 4 | 4 | 4 | 30 | 30 | 0 | 3 |
| 36 | [M15](../phase-03-statistical-inference/M15-effect-size-power/lessons/README.md) | 1828.2 | 7313 | 4 | 4 | 0 | 30 | 4 | 4 | 4 | 30 | 30 | 0 | 5 |
| 37 | [M25](../phase-04-mean-comparisons/M25-hotelling-t2/lessons/README.md) | 1829.8 | 7319 | 4 | 6 | 16 | 35 | 4 | 4 | 4 | 30 | 30 | 0 | 6 |
| 38 | [M07](../phase-01-data-description/M07-categorical-frequency-tables/lessons/README.md) | 1835.2 | 7341 | 4 | 4 | 0 | 67 | 0 | 3 | 3 | 30 | 30 | 0 | 4 |
| 39 | [M26](../phase-04-mean-comparisons/M26-manova/lessons/README.md) | 1838.5 | 7354 | 4 | 6 | 0 | 18 | 3 | 3 | 3 | 30 | 30 | 0 | 6 |
| 40 | [M48](../phase-08-regression-modeling/M48-splines-robust-quantile/lessons/README.md) | 1869.8 | 7479 | 4 | 6 | 0 | 31 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 41 | [M39](../phase-06-categorical-data/M39-epidemiologic-measures/lessons/README.md) | 1875.0 | 7500 | 4 | 6 | 0 | 24 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 42 | [M18](../phase-04-mean-comparisons/M18-independent-t-test/lessons/README.md) | 1880.2 | 7521 | 4 | 4 | 0 | 17 | 4 | 4 | 4 | 30 | 30 | 0 | 6 |
| 43 | [M22](../phase-04-mean-comparisons/M22-repeated-measures-anova/lessons/README.md) | 1883.0 | 7532 | 4 | 5 | 8 | 14 | 4 | 4 | 4 | 30 | 30 | 0 | 7 |
| 44 | [M34](../phase-06-categorical-data/M34-one-proportion-goodness-of-fit/lessons/README.md) | 1904.0 | 7616 | 4 | 4 | 12 | 16 | 4 | 4 | 4 | 30 | 30 | 0 | 7 |
| 45 | [M80](../phase-11-lab-genetics-omics/M80-microbiome/lessons/README.md) | 1908.7 | 5726 | 3 | 3 | 10 | 5 | 3 | 3 | 3 | 30 | 30 | 0 | 2 |
| 46 | [M62](../phase-09-medical-research-methods/M62-missing-data-imputation/lessons/README.md) | 1913.5 | 7654 | 4 | 4 | 10 | 9 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 47 | [M13](../phase-03-statistical-inference/M13-estimation-confidence-intervals/lessons/README.md) | 1916.5 | 7666 | 4 | 6 | 0 | 37 | 4 | 4 | 4 | 30 | 30 | 0 | 6 |
| 48 | [M63](../phase-09-medical-research-methods/M63-bootstrap-permutation/lessons/README.md) | 1917.0 | 5751 | 3 | 3 | 6 | 7 | 3 | 3 | 3 | 30 | 30 | 0 | 3 |
| 49 | [M30](../phase-05-nonparametric-tests/M30-sign-wilcoxon-runs/lessons/README.md) | 1922.8 | 7691 | 4 | 4 | 10 | 11 | 4 | 4 | 4 | 30 | 30 | 0 | 6 |
| 50 | [M55](../phase-09-medical-research-methods/M55-linear-mixed-models/lessons/README.md) | 1923.8 | 7695 | 4 | 4 | 16 | 8 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 51 | [M16](../phase-03-statistical-inference/M16-assumptions-test-selection/lessons/README.md) | 1925.0 | 9625 | 5 | 9 | 10 | 17 | 5 | 5 | 5 | 30 | 30 | 0 | 8 |
| 52 | [M81](../phase-11-lab-genetics-omics/M81-prediction-ml/lessons/README.md) | 1925.7 | 5777 | 3 | 3 | 4 | 4 | 3 | 3 | 3 | 30 | 30 | 0 | 3 |
| 53 | [M28](../phase-04-mean-comparisons/M28-experimental-designs/lessons/README.md) | 1933.0 | 7732 | 4 | 4 | 0 | 18 | 3 | 3 | 3 | 30 | 30 | 0 | 6 |
| 54 | [M35](../phase-06-categorical-data/M35-chi-square-fisher/lessons/README.md) | 1941.8 | 7767 | 4 | 6 | 0 | 30 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 55 | [M21](../phase-04-mean-comparisons/M21-two-way-factorial-anova/lessons/README.md) | 1949.8 | 7799 | 4 | 4 | 52 | 35 | 4 | 4 | 4 | 30 | 30 | 0 | 5 |
| 56 | [M33](../phase-05-nonparametric-tests/M33-factorial-nonparametric/lessons/README.md) | 1958.0 | 7832 | 4 | 5 | 10 | 28 | 4 | 4 | 4 | 30 | 30 | 0 | 7 |
| 57 | [M11](../phase-02-probability-distributions/M11-continuous-distributions-normality/lessons/README.md) | 1961.8 | 7847 | 4 | 8 | 14 | 31 | 4 | 4 | 4 | 30 | 30 | 0 | 7 |
| 58 | [M32](../phase-05-nonparametric-tests/M32-kruskal-friedman-k-groups/lessons/README.md) | 1964.5 | 7858 | 4 | 4 | 8 | 16 | 4 | 4 | 4 | 30 | 30 | 0 | 8 |
| 59 | [M73](../phase-11-lab-genetics-omics/M73-laboratory-methods/lessons/README.md) | 1964.8 | 7859 | 4 | 4 | 18 | 10 | 4 | 4 | 4 | 30 | 30 | 0 | 5 |
| 60 | [M75](../phase-11-lab-genetics-omics/M75-pca-efa/lessons/README.md) | 1968.3 | 5905 | 3 | 3 | 6 | 7 | 3 | 3 | 3 | 30 | 30 | 0 | 3 |
| 61 | [M82](../phase-12-reporting-projects/M82-reporting-reproducibility/lessons/README.md) | 1975.0 | 1975 | 1 | 1 | 0 | 5 | 1 | 1 | 1 | 30 | 30 | 0 | 6 |
| 62 | [M58](../phase-09-medical-research-methods/M58-survival-cox-multistate/lessons/README.md) | 1978.2 | 9891 | 5 | 5 | 18 | 16 | 5 | 5 | 5 | 30 | 30 | 0 | 2 |
| 63 | [M60](../phase-09-medical-research-methods/M60-diagnostic-accuracy-roc/lessons/README.md) | 1980.5 | 7922 | 4 | 6 | 0 | 18 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 64 | [M64](../phase-09-medical-research-methods/M64-bayesian/lessons/README.md) | 1999.3 | 5998 | 3 | 3 | 14 | 10 | 3 | 3 | 3 | 30 | 30 | 0 | 4 |
| 65 | [M51](../phase-08-regression-modeling/M51-multinomial-ordinal-logistic/lessons/README.md) | 2005.3 | 6016 | 3 | 3 | 8 | 10 | 3 | 3 | 3 | 30 | 30 | 0 | 2 |
| 66 | [M10](../phase-02-probability-distributions/M10-discrete-distributions/lessons/README.md) | 2006.5 | 8026 | 4 | 4 | 14 | 31 | 4 | 4 | 4 | 30 | 30 | 0 | 9 |
| 67 | [M61](../phase-09-medical-research-methods/M61-sample-size-power/lessons/README.md) | 2019.0 | 8076 | 4 | 4 | 0 | 31 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 68 | [M76](../phase-11-lab-genetics-omics/M76-cfa-sem/lessons/README.md) | 2019.7 | 6059 | 3 | 3 | 0 | 13 | 3 | 3 | 3 | 30 | 30 | 0 | 3 |
| 69 | [M77](../phase-11-lab-genetics-omics/M77-cluster-heatmap/lessons/README.md) | 2023.0 | 2023 | 1 | 2 | 2 | 4 | 1 | 1 | 1 | 30 | 30 | 0 | 3 |
| 70 | [M65](../phase-09-medical-research-methods/M65-mediation-moderation/lessons/README.md) | 2040.0 | 2040 | 1 | 1 | 4 | 4 | 1 | 1 | 1 | 30 | 30 | 0 | 3 |
| 71 | [M56](../phase-09-medical-research-methods/M56-glmm-gee/lessons/README.md) | 2040.2 | 8161 | 4 | 4 | 0 | 8 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 72 | [M50](../phase-08-regression-modeling/M50-conditional-logistic/lessons/README.md) | 2048.3 | 6145 | 3 | 5 | 0 | 13 | 3 | 3 | 3 | 30 | 30 | 0 | 2 |
| 73 | [M70](../phase-10-time-series-spatial/M70-time-series/lessons/README.md) | 2057.7 | 6173 | 3 | 3 | 8 | 7 | 3 | 3 | 3 | 30 | 30 | 0 | 2 |
| 74 | [M12](../phase-02-probability-distributions/M12-sampling-distribution-clt/lessons/README.md) | 2071.8 | 8287 | 4 | 6 | 10 | 9 | 4 | 4 | 4 | 30 | 30 | 0 | 6 |
| 75 | [M01](../phase-00-biostatistics-basics/M01-data-and-variables/lessons/README.md) | 2071.8 | 10359 | 5 | 5 | 0 | 12 | 4 | 4 | 4 | 30 | 30 | 0 | 23 |
| 76 | [M41](../phase-07-correlation-agreement/M41-partial-other-coefficients/lessons/README.md) | 2078.8 | 8315 | 4 | 6 | 0 | 22 | 4 | 4 | 4 | 30 | 30 | 0 | 2 |
| 77 | [M05](../phase-01-data-description/M05-central-tendency-dispersion/lessons/README.md) | 2138.8 | 10694 | 5 | 5 | 0 | 99 | 0 | 4 | 4 | 30 | 30 | 0 | 5 |
| 78 | [M06](../phase-01-data-description/M06-distribution-shape-outliers/lessons/README.md) | 2176.0 | 10880 | 5 | 5 | 0 | 70 | 0 | 4 | 4 | 30 | 30 | 0 | 8 |
| 79 | [M02](../phase-00-biostatistics-basics/M02-math-prerequisites/lessons/README.md) | 2246.5 | 13479 | 6 | 6 | 0 | 246 | 2 | 6 | 6 | 30 | 30 | 0 | 8 |
| 80 | [M03](../phase-00-biostatistics-basics/M03-population-sampling-study-design/lessons/README.md) | 2317.3 | 13904 | 6 | 6 | 0 | 31 | 0 | 5 | 5 | 30 | 30 | 0 | 8 |
| 81 | [M78](../phase-11-lab-genetics-omics/M78-discriminant-multivariate/lessons/README.md) | 2457.0 | 2457 | 1 | 1 | 4 | 3 | 1 | 1 | 1 | 30 | 30 | 0 | 2 |
| 82 | [M04](../phase-00-biostatistics-basics/M04-data-preparation-cleaning/lessons/README.md) | 2594.8 | 12974 | 5 | 5 | 0 | 54 | 0 | 4 | 4 | 30 | 30 | 0 | 7 |

## صفحه‌ها از کوتاه به بلند

| صفحه | واژه | شکل | فرمول | سطر احتمالی | مقدماتی | متوسط | پیشرفته |
|---|---|---|---|---|---|---|---|
| [M49-L3](../phase-08-regression-modeling/M49-binary-logistic/lessons/L3.md) | 642 | 1 | 0 | 1 | 1 | 1 | 1 |
| [M49-L1](../phase-08-regression-modeling/M49-binary-logistic/lessons/L1.md) | 766 | 1 | 0 | 4 | 1 | 1 | 1 |
| [M36-L2](../phase-06-categorical-data/M36-trend-ordinal-tables/lessons/L2.md) | 816 | 1 | 0 | 4 | 1 | 1 | 1 |
| [M38-L3](../phase-06-categorical-data/M38-cochran-mantel-haenszel/lessons/L3.md) | 845 | 1 | 0 | 1 | 1 | 1 | 1 |
| [M27-L3](../phase-04-mean-comparisons/M27-mancova/lessons/L3.md) | 859 | 1 | 0 | 6 | 1 | 1 | 1 |
| [M38-L1](../phase-06-categorical-data/M38-cochran-mantel-haenszel/lessons/L1.md) | 860 | 1 | 0 | 0 | 1 | 1 | 1 |
| [M29-L3](../phase-04-mean-comparisons/M29-equivalence-noninferiority/lessons/L3.md) | 861 | 1 | 0 | 4 | 1 | 1 | 1 |
| [M38-L2](../phase-06-categorical-data/M38-cochran-mantel-haenszel/lessons/L2.md) | 870 | 1 | 0 | 5 | 1 | 1 | 1 |
| [M45-L2](../phase-07-correlation-agreement/M45-multiple-testing/lessons/L2.md) | 876 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M29-L1](../phase-04-mean-comparisons/M29-equivalence-noninferiority/lessons/L1.md) | 884 | 1 | 0 | 0 | 1 | 1 | 1 |
| [M36-L3](../phase-06-categorical-data/M36-trend-ordinal-tables/lessons/L3.md) | 890 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M44-L2](../phase-07-correlation-agreement/M44-reliability-irt/lessons/L2.md) | 892 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M45-L1](../phase-07-correlation-agreement/M45-multiple-testing/lessons/L1.md) | 901 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M27-L2](../phase-04-mean-comparisons/M27-mancova/lessons/L2.md) | 923 | 1 | 0 | 5 | 1 | 1 | 1 |
| [M46-L2](../phase-08-regression-modeling/M46-simple-linear-regression/lessons/L2.md) | 925 | 2 | 2 | 1 | 1 | 1 | 1 |
| [M43-L2](../phase-07-correlation-agreement/M43-icc-bland-altman-method-comparison/lessons/L2.md) | 933 | 1 | 0 | 4 | 1 | 1 | 1 |
| [M44-L1](../phase-07-correlation-agreement/M44-reliability-irt/lessons/L1.md) | 934 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M43-L3](../phase-07-correlation-agreement/M43-icc-bland-altman-method-comparison/lessons/L3.md) | 940 | 1 | 0 | 5 | 1 | 1 | 1 |
| [M45-L3](../phase-07-correlation-agreement/M45-multiple-testing/lessons/L3.md) | 940 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M17-L3](../phase-04-mean-comparisons/M17-one-sample-t-z-test/lessons/L3.md) | 941 | 1 | 0 | 0 | 0 | 1 | 1 |
| [M52-L2](../phase-08-regression-modeling/M52-glm-count-loglinear/lessons/L2.md) | 941 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M08-L2](../phase-01-data-description/M08-data-visualization/lessons/L2-groups-and-relationships.md) | 944 | 3 | 1 | 3 | 1 | 1 | 1 |
| [M17-L2](../phase-04-mean-comparisons/M17-one-sample-t-z-test/lessons/L2.md) | 945 | 1 | 0 | 3 | 0 | 1 | 1 |
| [M53-L2](../phase-08-regression-modeling/M53-nonlinear-dose-response-growth/lessons/L2.md) | 947 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M31-L3](../phase-05-nonparametric-tests/M31-mann-whitney-two-groups/lessons/L3.md) | 953 | 2 | 0 | 1 | 1 | 1 | 1 |
| [M36-L1](../phase-06-categorical-data/M36-trend-ordinal-tables/lessons/L1.md) | 954 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M08-L3](../phase-01-data-description/M08-data-visualization/lessons/L3-followup-and-table-one.md) | 955 | 2 | 0 | 1 | 1 | 1 | 1 |
| [M29-L2](../phase-04-mean-comparisons/M29-equivalence-noninferiority/lessons/L2.md) | 956 | 1 | 0 | 4 | 1 | 1 | 1 |
| [M47-L2](../phase-08-regression-modeling/M47-multiple-linear-regression/lessons/L2.md) | 959 | 1 | 2 | 3 | 1 | 1 | 1 |
| [M27-L1](../phase-04-mean-comparisons/M27-mancova/lessons/L1.md) | 968 | 2 | 0 | 0 | 1 | 1 | 1 |
| [M31-L2](../phase-05-nonparametric-tests/M31-mann-whitney-two-groups/lessons/L2.md) | 971 | 2 | 0 | 6 | 1 | 1 | 1 |
| [M57-L2](../phase-09-medical-research-methods/M57-survival-km-logrank/lessons/L2.md) | 972 | 1 | 2 | 2 | 1 | 1 | 1 |
| [M42-L2](../phase-07-correlation-agreement/M42-kappa-agreement/lessons/L2.md) | 979 | 1 | 0 | 1 | 1 | 1 | 1 |
| [M43-L1](../phase-07-correlation-agreement/M43-icc-bland-altman-method-comparison/lessons/L1.md) | 984 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M42-L3](../phase-07-correlation-agreement/M42-kappa-agreement/lessons/L3.md) | 991 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M31-L1](../phase-05-nonparametric-tests/M31-mann-whitney-two-groups/lessons/L1.md) | 992 | 2 | 0 | 4 | 1 | 1 | 1 |
| [M19-L2](../phase-04-mean-comparisons/M19-paired-t-test/lessons/L2.md) | 995 | 1 | 0 | 4 | 1 | 1 | 1 |
| [M52-L1](../phase-08-regression-modeling/M52-glm-count-loglinear/lessons/L1.md) | 996 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M44-L3](../phase-07-correlation-agreement/M44-reliability-irt/lessons/L3.md) | 998 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M46-L3](../phase-08-regression-modeling/M46-simple-linear-regression/lessons/L3.md) | 1000 | 1 | 2 | 3 | 1 | 1 | 1 |
| [M19-L1](../phase-04-mean-comparisons/M19-paired-t-test/lessons/L1.md) | 1004 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M54-L2](../phase-08-regression-modeling/M54-model-selection-validation/lessons/L2.md) | 1008 | 1 | 0 | 1 | 1 | 1 | 1 |
| [M47-L1](../phase-08-regression-modeling/M47-multiple-linear-regression/lessons/L1.md) | 1009 | 1 | 3 | 3 | 1 | 1 | 1 |
| [M40-L3](../phase-07-correlation-agreement/M40-correlation/lessons/L3.md) | 1013 | 1 | 0 | 4 | 1 | 1 | 1 |
| [M47-L3](../phase-08-regression-modeling/M47-multiple-linear-regression/lessons/L3.md) | 1013 | 1 | 3 | 3 | 1 | 1 | 1 |
| [M58-L1](../phase-09-medical-research-methods/M58-survival-cox-multistate/lessons/L1.md) | 1016 | 1 | 3 | 2 | 1 | 1 | 1 |
| [M46-L1](../phase-08-regression-modeling/M46-simple-linear-regression/lessons/L1.md) | 1023 | 1 | 3 | 4 | 1 | 1 | 1 |
| [M53-L1](../phase-08-regression-modeling/M53-nonlinear-dose-response-growth/lessons/L1.md) | 1024 | 1 | 0 | 4 | 1 | 1 | 1 |
| [M40-L2](../phase-07-correlation-agreement/M40-correlation/lessons/L2.md) | 1027 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M32-L1](../phase-05-nonparametric-tests/M32-kruskal-friedman-k-groups/lessons/L1.md) | 1028 | 1 | 1 | 1 | 1 | 1 | 1 |
| [M08-L1](../phase-01-data-description/M08-data-visualization/lessons/L1-distributions.md) | 1034 | 3 | 0 | 3 | 1 | 1 | 1 |
| [M34-L2](../phase-06-categorical-data/M34-one-proportion-goodness-of-fit/lessons/L2.md) | 1037 | 1 | 3 | 3 | 1 | 1 | 1 |
| [M54-L1](../phase-08-regression-modeling/M54-model-selection-validation/lessons/L1.md) | 1043 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M54-L3](../phase-08-regression-modeling/M54-model-selection-validation/lessons/L3.md) | 1043 | 1 | 0 | 4 | 1 | 1 | 1 |
| [M59-L2](../phase-09-medical-research-methods/M59-competing-risks/lessons/L2.md) | 1046 | 1 | 0 | 1 | 1 | 1 | 1 |
| [M37-L1](../phase-06-categorical-data/M37-mcnemar-cochran-q/lessons/L1.md) | 1048 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M57-L1](../phase-09-medical-research-methods/M57-survival-km-logrank/lessons/L1.md) | 1052 | 1 | 2 | 2 | 1 | 1 | 1 |
| [M25-L3](../phase-04-mean-comparisons/M25-hotelling-t2/lessons/L3.md) | 1059 | 2 | 3 | 2 | 1 | 1 | 1 |
| [M52-L3](../phase-08-regression-modeling/M52-glm-count-loglinear/lessons/L3.md) | 1059 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M48-L2](../phase-08-regression-modeling/M48-splines-robust-quantile/lessons/L2.md) | 1060 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M25-L1](../phase-04-mean-comparisons/M25-hotelling-t2/lessons/L1.md) | 1070 | 1 | 3 | 8 | 1 | 1 | 1 |
| [M20-L2](../phase-04-mean-comparisons/M20-one-way-anova/lessons/L2.md) | 1076 | 1 | 0 | 8 | 1 | 1 | 1 |
| [M09-L2](../phase-02-probability-distributions/M09-probability-bayes/lessons/L2-conditional.md) | 1077 | 1 | 0 | 6 | 0 | 1 | 1 |
| [M62-L1](../phase-09-medical-research-methods/M62-missing-data-imputation/lessons/L1.md) | 1079 | 1 | 1 | 2 | 1 | 1 | 1 |
| [M48-L1](../phase-08-regression-modeling/M48-splines-robust-quantile/lessons/L1.md) | 1080 | 2 | 0 | 2 | 1 | 1 | 1 |
| [M20-L1](../phase-04-mean-comparisons/M20-one-way-anova/lessons/L1.md) | 1082 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M58-L2](../phase-09-medical-research-methods/M58-survival-cox-multistate/lessons/L2.md) | 1082 | 1 | 2 | 3 | 1 | 1 | 1 |
| [M09-L3](../phase-02-probability-distributions/M09-probability-bayes/lessons/L3-bayes.md) | 1089 | 1 | 0 | 8 | 0 | 1 | 1 |
| [M55-L3](../phase-09-medical-research-methods/M55-linear-mixed-models/lessons/L3.md) | 1091 | 1 | 3 | 2 | 1 | 1 | 1 |
| [M59-L1](../phase-09-medical-research-methods/M59-competing-risks/lessons/L1.md) | 1095 | 2 | 0 | 4 | 1 | 1 | 1 |
| [M16-L2](../phase-03-statistical-inference/M16-assumptions-test-selection/lessons/L2.md) | 1103 | 1 | 2 | 2 | 1 | 1 | 1 |
| [M37-L2](../phase-06-categorical-data/M37-mcnemar-cochran-q/lessons/L2.md) | 1106 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M34-L1](../phase-06-categorical-data/M34-one-proportion-goodness-of-fit/lessons/L1.md) | 1107 | 1 | 1 | 2 | 1 | 1 | 1 |
| [M57-L3](../phase-09-medical-research-methods/M57-survival-km-logrank/lessons/L3.md) | 1109 | 1 | 2 | 2 | 1 | 1 | 1 |
| [M19-L3](../phase-04-mean-comparisons/M19-paired-t-test/lessons/L3.md) | 1110 | 1 | 0 | 4 | 1 | 1 | 1 |
| [M18-L2](../phase-04-mean-comparisons/M18-independent-t-test/lessons/L2.md) | 1111 | 1 | 0 | 6 | 1 | 1 | 1 |
| [M26-L3](../phase-04-mean-comparisons/M26-manova/lessons/L3.md) | 1113 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M40-L1](../phase-07-correlation-agreement/M40-correlation/lessons/L1.md) | 1115 | 2 | 0 | 1 | 1 | 1 | 1 |
| [M39-L2](../phase-06-categorical-data/M39-epidemiologic-measures/lessons/L2.md) | 1116 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M30-L3](../phase-05-nonparametric-tests/M30-sign-wilcoxon-runs/lessons/L3.md) | 1117 | 1 | 2 | 0 | 1 | 1 | 1 |
| [M32-L2](../phase-05-nonparametric-tests/M32-kruskal-friedman-k-groups/lessons/L2.md) | 1118 | 1 | 2 | 3 | 1 | 1 | 1 |
| [M55-L1](../phase-09-medical-research-methods/M55-linear-mixed-models/lessons/L1.md) | 1123 | 1 | 3 | 0 | 1 | 1 | 1 |
| [M60-L1](../phase-09-medical-research-methods/M60-diagnostic-accuracy-roc/lessons/L1.md) | 1124 | 1 | 0 | 4 | 1 | 1 | 1 |
| [M53-L3](../phase-08-regression-modeling/M53-nonlinear-dose-response-growth/lessons/L3.md) | 1125 | 1 | 0 | 6 | 1 | 1 | 1 |
| [M14-L1](../phase-03-statistical-inference/M14-hypothesis-testing/lessons/L1.md) | 1127 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M25-L2](../phase-04-mean-comparisons/M25-hotelling-t2/lessons/L2.md) | 1140 | 1 | 2 | 8 | 1 | 1 | 1 |
| [M51-L2](../phase-08-regression-modeling/M51-multinomial-ordinal-logistic/lessons/L2.md) | 1140 | 1 | 2 | 3 | 1 | 1 | 1 |
| [M32-L3](../phase-05-nonparametric-tests/M32-kruskal-friedman-k-groups/lessons/L3.md) | 1143 | 1 | 1 | 2 | 1 | 1 | 1 |
| [M16-L1](../phase-03-statistical-inference/M16-assumptions-test-selection/lessons/L1.md) | 1146 | 2 | 1 | 1 | 1 | 1 | 1 |
| [M39-L1](../phase-06-categorical-data/M39-epidemiologic-measures/lessons/L1.md) | 1146 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M33-L3](../phase-05-nonparametric-tests/M33-factorial-nonparametric/lessons/L3.md) | 1147 | 1 | 2 | 1 | 1 | 1 | 1 |
| [M56-L2](../phase-09-medical-research-methods/M56-glmm-gee/lessons/L2.md) | 1147 | 1 | 0 | 0 | 1 | 1 | 1 |
| [M20-L3](../phase-04-mean-comparisons/M20-one-way-anova/lessons/L3.md) | 1150 | 1 | 0 | 5 | 1 | 1 | 1 |
| [M34-L3](../phase-06-categorical-data/M34-one-proportion-goodness-of-fit/lessons/L3.md) | 1150 | 1 | 2 | 1 | 1 | 1 | 1 |
| [M14-L3](../phase-03-statistical-inference/M14-hypothesis-testing/lessons/L3.md) | 1152 | 2 | 0 | 1 | 1 | 1 | 1 |
| [M73-L2](../phase-11-lab-genetics-omics/M73-laboratory-methods/lessons/L2.md) | 1153 | 1 | 3 | 1 | 1 | 1 | 1 |
| [M14-L2](../phase-03-statistical-inference/M14-hypothesis-testing/lessons/L2.md) | 1154 | 1 | 0 | 0 | 1 | 1 | 1 |
| [M18-L3](../phase-04-mean-comparisons/M18-independent-t-test/lessons/L3.md) | 1155 | 1 | 0 | 0 | 1 | 1 | 1 |
| [M48-L3](../phase-08-regression-modeling/M48-splines-robust-quantile/lessons/L3.md) | 1156 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M33-L1](../phase-05-nonparametric-tests/M33-factorial-nonparametric/lessons/L1.md) | 1158 | 1 | 2 | 4 | 1 | 1 | 1 |
| [M30-L2](../phase-05-nonparametric-tests/M30-sign-wilcoxon-runs/lessons/L2.md) | 1167 | 1 | 2 | 1 | 1 | 1 | 1 |
| [M37-L3](../phase-06-categorical-data/M37-mcnemar-cochran-q/lessons/L3.md) | 1168 | 1 | 0 | 1 | 1 | 1 | 1 |
| [M39-L3](../phase-06-categorical-data/M39-epidemiologic-measures/lessons/L3.md) | 1172 | 2 | 0 | 4 | 1 | 1 | 1 |
| [M58-L3](../phase-09-medical-research-methods/M58-survival-cox-multistate/lessons/L3.md) | 1172 | 1 | 2 | 1 | 1 | 1 | 1 |
| [M15-L2](../phase-03-statistical-inference/M15-effect-size-power/lessons/L2.md) | 1175 | 1 | 0 | 5 | 1 | 1 | 1 |
| [M09-L1](../phase-02-probability-distributions/M09-probability-bayes/lessons/L1-events.md) | 1177 | 1 | 0 | 7 | 0 | 1 | 1 |
| [M15-L1](../phase-03-statistical-inference/M15-effect-size-power/lessons/L1.md) | 1178 | 1 | 0 | 8 | 1 | 1 | 1 |
| [M35-L2](../phase-06-categorical-data/M35-chi-square-fisher/lessons/L2.md) | 1180 | 2 | 0 | 3 | 1 | 1 | 1 |
| [M16-L3](../phase-03-statistical-inference/M16-assumptions-test-selection/lessons/L3.md) | 1181 | 1 | 1 | 3 | 1 | 1 | 1 |
| [M18-L1](../phase-04-mean-comparisons/M18-independent-t-test/lessons/L1.md) | 1185 | 1 | 0 | 1 | 1 | 1 | 1 |
| [M61-L1](../phase-09-medical-research-methods/M61-sample-size-power/lessons/L1.md) | 1189 | 1 | 0 | 5 | 1 | 1 | 1 |
| [M26-L1](../phase-04-mean-comparisons/M26-manova/lessons/L1.md) | 1194 | 1 | 0 | 0 | 1 | 1 | 1 |
| [M51-L1](../phase-08-regression-modeling/M51-multinomial-ordinal-logistic/lessons/L1.md) | 1196 | 1 | 2 | 1 | 1 | 1 | 1 |
| [M35-L3](../phase-06-categorical-data/M35-chi-square-fisher/lessons/L3.md) | 1198 | 1 | 0 | 4 | 1 | 1 | 1 |
| [M61-L2](../phase-09-medical-research-methods/M61-sample-size-power/lessons/L2.md) | 1205 | 1 | 0 | 5 | 1 | 1 | 1 |
| [M28-L3](../phase-04-mean-comparisons/M28-experimental-designs/lessons/L3.md) | 1206 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M23-L2](../phase-04-mean-comparisons/M23-two-way-rm-mixed-anova/lessons/L2.md) | 1213 | 1 | 2 | 3 | 1 | 1 | 1 |
| [M26-L2](../phase-04-mean-comparisons/M26-manova/lessons/L2.md) | 1213 | 2 | 0 | 3 | 1 | 1 | 1 |
| [M73-L3](../phase-11-lab-genetics-omics/M73-laboratory-methods/lessons/L3.md) | 1217 | 1 | 3 | 1 | 1 | 1 | 1 |
| [M33-L2](../phase-05-nonparametric-tests/M33-factorial-nonparametric/lessons/L2.md) | 1218 | 1 | 1 | 4 | 1 | 1 | 1 |
| [M13-L1](../phase-03-statistical-inference/M13-estimation-confidence-intervals/lessons/L1.md) | 1219 | 1 | 0 | 4 | 1 | 1 | 1 |
| [M62-L3](../phase-09-medical-research-methods/M62-missing-data-imputation/lessons/L3.md) | 1219 | 1 | 2 | 0 | 1 | 1 | 1 |
| [M55-L2](../phase-09-medical-research-methods/M55-linear-mixed-models/lessons/L2.md) | 1220 | 1 | 2 | 0 | 1 | 1 | 1 |
| [M58-L4](../phase-09-medical-research-methods/M58-survival-cox-multistate/lessons/L4.md) | 1222 | 1 | 2 | 1 | 1 | 1 | 1 |
| [M35-L1](../phase-06-categorical-data/M35-chi-square-fisher/lessons/L1.md) | 1231 | 1 | 0 | 6 | 1 | 1 | 1 |
| [M56-L1](../phase-09-medical-research-methods/M56-glmm-gee/lessons/L1.md) | 1231 | 1 | 0 | 1 | 1 | 1 | 1 |
| [M42-L1](../phase-07-correlation-agreement/M42-kappa-agreement/lessons/L1.md) | 1233 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M60-L2](../phase-09-medical-research-methods/M60-diagnostic-accuracy-roc/lessons/L2.md) | 1233 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M23-L1](../phase-04-mean-comparisons/M23-two-way-rm-mixed-anova/lessons/L1.md) | 1235 | 1 | 2 | 4 | 1 | 1 | 1 |
| [M21-L2](../phase-04-mean-comparisons/M21-two-way-factorial-anova/lessons/L2.md) | 1240 | 1 | 10 | 3 | 1 | 1 | 1 |
| [M21-L3](../phase-04-mean-comparisons/M21-two-way-factorial-anova/lessons/L3.md) | 1243 | 1 | 7 | 8 | 1 | 1 | 1 |
| [M11-L2](../phase-02-probability-distributions/M11-continuous-distributions-normality/lessons/L2-positive.md) | 1244 | 1 | 3 | 9 | 1 | 1 | 1 |
| [M15-L3](../phase-03-statistical-inference/M15-effect-size-power/lessons/L3.md) | 1244 | 1 | 0 | 1 | 1 | 1 | 1 |
| [M24-L1](../phase-04-mean-comparisons/M24-ancova/lessons/L1.md) | 1244 | 1 | 2 | 3 | 1 | 1 | 1 |
| [M24-L2](../phase-04-mean-comparisons/M24-ancova/lessons/L2.md) | 1246 | 1 | 2 | 8 | 1 | 1 | 1 |
| [M60-L3](../phase-09-medical-research-methods/M60-diagnostic-accuracy-roc/lessons/L3.md) | 1247 | 2 | 0 | 2 | 1 | 1 | 1 |
| [M24-L3](../phase-04-mean-comparisons/M24-ancova/lessons/L3.md) | 1253 | 1 | 2 | 2 | 1 | 1 | 1 |
| [M11-L1](../phase-02-probability-distributions/M11-continuous-distributions-normality/lessons/L1-normal.md) | 1254 | 2 | 2 | 3 | 1 | 1 | 1 |
| [M81-L1](../phase-11-lab-genetics-omics/M81-prediction-ml/lessons/L1.md) | 1255 | 1 | 1 | 1 | 1 | 1 | 1 |
| [M10-L3](../phase-02-probability-distributions/M10-discrete-distributions/lessons/L3-hypergeometric.md) | 1263 | 1 | 2 | 6 | 1 | 1 | 1 |
| [M41-L2](../phase-07-correlation-agreement/M41-partial-other-coefficients/lessons/L2.md) | 1265 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M56-L3](../phase-09-medical-research-methods/M56-glmm-gee/lessons/L3.md) | 1266 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M28-L1](../phase-04-mean-comparisons/M28-experimental-designs/lessons/L1.md) | 1267 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M62-L2](../phase-09-medical-research-methods/M62-missing-data-imputation/lessons/L2.md) | 1273 | 1 | 2 | 1 | 1 | 1 | 1 |
| [M13-L3](../phase-03-statistical-inference/M13-estimation-confidence-intervals/lessons/L3.md) | 1275 | 1 | 0 | 6 | 1 | 1 | 1 |
| [M10-L1](../phase-02-probability-distributions/M10-discrete-distributions/lessons/L1-binomial.md) | 1277 | 1 | 2 | 4 | 1 | 1 | 1 |
| [M22-L2](../phase-04-mean-comparisons/M22-repeated-measures-anova/lessons/L2.md) | 1277 | 1 | 1 | 3 | 1 | 1 | 1 |
| [M28-L2](../phase-04-mean-comparisons/M28-experimental-designs/lessons/L2.md) | 1278 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M12-L2](../phase-02-probability-distributions/M12-sampling-distribution-clt/lessons/L2-standard-error.md) | 1282 | 1 | 2 | 3 | 1 | 1 | 1 |
| [M41-L1](../phase-07-correlation-agreement/M41-partial-other-coefficients/lessons/L1.md) | 1283 | 2 | 0 | 4 | 1 | 1 | 1 |
| [M80-L1](../phase-11-lab-genetics-omics/M80-microbiome/lessons/L1.md) | 1284 | 1 | 3 | 1 | 1 | 1 | 1 |
| [M41-L3](../phase-07-correlation-agreement/M41-partial-other-coefficients/lessons/L3.md) | 1285 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M23-L3](../phase-04-mean-comparisons/M23-two-way-rm-mixed-anova/lessons/L3.md) | 1288 | 1 | 1 | 3 | 1 | 1 | 1 |
| [M73-L1](../phase-11-lab-genetics-omics/M73-laboratory-methods/lessons/L1.md) | 1288 | 1 | 3 | 2 | 1 | 1 | 1 |
| [M13-L2](../phase-03-statistical-inference/M13-estimation-confidence-intervals/lessons/L2.md) | 1291 | 2 | 0 | 7 | 1 | 1 | 1 |
| [M63-L1](../phase-09-medical-research-methods/M63-bootstrap-permutation/lessons/L1.md) | 1297 | 1 | 1 | 0 | 1 | 1 | 1 |
| [M64-L1](../phase-09-medical-research-methods/M64-bayesian/lessons/L1.md) | 1297 | 1 | 4 | 3 | 1 | 1 | 1 |
| [M02-L5](../phase-00-biostatistics-basics/M02-math-prerequisites/lessons/L5-tables-as-matrices.md) | 1318 | 1 | 0 | 21 | 1 | 1 | 1 |
| [M12-L1](../phase-02-probability-distributions/M12-sampling-distribution-clt/lessons/L1-sampling.md) | 1324 | 1 | 1 | 1 | 1 | 1 | 1 |
| [M80-L2](../phase-11-lab-genetics-omics/M80-microbiome/lessons/L2.md) | 1325 | 1 | 2 | 1 | 1 | 1 | 1 |
| [M50-L1](../phase-08-regression-modeling/M50-conditional-logistic/lessons/L1.md) | 1326 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M17-L1](../phase-04-mean-comparisons/M17-one-sample-t-z-test/lessons/L1.md) | 1332 | 1 | 0 | 4 | 0 | 1 | 1 |
| [M22-L3](../phase-04-mean-comparisons/M22-repeated-measures-anova/lessons/L3.md) | 1335 | 1 | 1 | 3 | 1 | 1 | 1 |
| [M76-L1](../phase-11-lab-genetics-omics/M76-cfa-sem/lessons/L1.md) | 1335 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M75-L2](../phase-11-lab-genetics-omics/M75-pca-efa/lessons/L2.md) | 1341 | 1 | 2 | 1 | 1 | 1 | 1 |
| [M11-L3](../phase-02-probability-distributions/M11-continuous-distributions-normality/lessons/L3-reference.md) | 1346 | 2 | 2 | 3 | 1 | 1 | 1 |
| [M63-L2](../phase-09-medical-research-methods/M63-bootstrap-permutation/lessons/L2.md) | 1352 | 1 | 2 | 2 | 1 | 1 | 1 |
| [M61-L3](../phase-09-medical-research-methods/M61-sample-size-power/lessons/L3.md) | 1354 | 1 | 0 | 5 | 1 | 1 | 1 |
| [M81-L2](../phase-11-lab-genetics-omics/M81-prediction-ml/lessons/L2.md) | 1356 | 1 | 1 | 0 | 1 | 1 | 1 |
| [M75-L1](../phase-11-lab-genetics-omics/M75-pca-efa/lessons/L1.md) | 1360 | 1 | 1 | 2 | 1 | 1 | 1 |
| [M21-L1](../phase-04-mean-comparisons/M21-two-way-factorial-anova/lessons/L1.md) | 1377 | 1 | 9 | 6 | 1 | 1 | 1 |
| [M07-L3](../phase-01-data-description/M07-categorical-frequency-tables/lessons/L3-comparing-reporting.md) | 1387 | 1 | 0 | 14 | 0 | 1 | 1 |
| [M10-L2](../phase-02-probability-distributions/M10-discrete-distributions/lessons/L2-counts.md) | 1396 | 1 | 3 | 5 | 1 | 1 | 1 |
| [M70-L2](../phase-10-time-series-spatial/M70-time-series/lessons/L2.md) | 1397 | 1 | 2 | 1 | 1 | 1 | 1 |
| [M70-L1](../phase-10-time-series-spatial/M70-time-series/lessons/L1.md) | 1413 | 1 | 2 | 2 | 1 | 1 | 1 |
| [M05-L3](../phase-01-data-description/M05-central-tendency-dispersion/lessons/L3-sd-vs-sem.md) | 1417 | 1 | 0 | 20 | 0 | 1 | 1 |
| [M76-L2](../phase-11-lab-genetics-omics/M76-cfa-sem/lessons/L2.md) | 1417 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M22-L1](../phase-04-mean-comparisons/M22-repeated-measures-anova/lessons/L1.md) | 1418 | 1 | 2 | 3 | 1 | 1 | 1 |
| [M16-L4](../phase-03-statistical-inference/M16-assumptions-test-selection/lessons/L4.md) | 1437 | 2 | 1 | 2 | 1 | 1 | 1 |
| [M50-L2](../phase-08-regression-modeling/M50-conditional-logistic/lessons/L2.md) | 1439 | 2 | 0 | 2 | 1 | 1 | 1 |
| [M12-L3](../phase-02-probability-distributions/M12-sampling-distribution-clt/lessons/L3-clt.md) | 1443 | 2 | 2 | 0 | 1 | 1 | 1 |
| [M64-L2](../phase-09-medical-research-methods/M64-bayesian/lessons/L2.md) | 1467 | 1 | 3 | 1 | 1 | 1 | 1 |
| [M03-README](../phase-00-biostatistics-basics/M03-population-sampling-study-design/lessons/README.md) | 1491 | 1 | 0 | 2 | 0 | 0 | 0 |
| [M05-L4](../phase-01-data-description/M05-central-tendency-dispersion/lessons/L4-choosing-and-reporting.md) | 1528 | 1 | 0 | 3 | 0 | 1 | 1 |
| [M01-README](../phase-00-biostatistics-basics/M01-data-and-variables/lessons/README.md) | 1568 | 1 | 0 | 4 | 0 | 0 | 0 |
| [M06-L4](../phase-01-data-description/M06-distribution-shape-outliers/lessons/L4-transformations.md) | 1580 | 1 | 0 | 13 | 0 | 1 | 1 |
| [M07-L1](../phase-01-data-description/M07-categorical-frequency-tables/lessons/L1-frequency-tables.md) | 1587 | 1 | 0 | 9 | 0 | 1 | 1 |
| [M06-L2](../phase-01-data-description/M06-distribution-shape-outliers/lessons/L2-skewness-kurtosis.md) | 1601 | 1 | 0 | 9 | 0 | 1 | 1 |
| [M79-README](../phase-11-lab-genetics-omics/M79-gene-expression-genetics/lessons/README.md) | 1641 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M74-README](../phase-11-lab-genetics-omics/M74-censored-dilution-lab-data/lessons/README.md) | 1645 | 1 | 0 | 4 | 1 | 1 | 1 |
| [M72-README](../phase-10-time-series-spatial/M72-spatial-regression-spatiotemporal/lessons/README.md) | 1659 | 1 | 0 | 5 | 1 | 1 | 1 |
| [M49-L2](../phase-08-regression-modeling/M49-binary-logistic/lessons/L2.md) | 1662 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M67-README](../phase-09-medical-research-methods/M67-clinical-trials/lessons/README.md) | 1667 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M71-README](../phase-10-time-series-spatial/M71-disease-mapping-spatial-clusters/lessons/README.md) | 1672 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M69-README](../phase-09-medical-research-methods/M69-complex-survey/lessons/README.md) | 1688 | 1 | 0 | 4 | 1 | 1 | 1 |
| [M06-L1](../phase-01-data-description/M06-distribution-shape-outliers/lessons/L1-percentiles-quartiles.md) | 1716 | 1 | 0 | 12 | 0 | 1 | 1 |
| [M68-README](../phase-09-medical-research-methods/M68-meta-analysis/lessons/README.md) | 1741 | 1 | 0 | 9 | 1 | 1 | 1 |
| [M07-L2](../phase-01-data-description/M07-categorical-frequency-tables/lessons/L2-contingency-tables.md) | 1744 | 1 | 0 | 22 | 0 | 1 | 1 |
| [M66-README](../phase-09-medical-research-methods/M66-causal-inference/lessons/README.md) | 1779 | 1 | 0 | 5 | 1 | 1 | 1 |
| [M05-L1](../phase-01-data-description/M05-central-tendency-dispersion/lessons/L1-central-tendency.md) | 1813 | 1 | 0 | 16 | 0 | 1 | 1 |
| [M30-L1](../phase-05-nonparametric-tests/M30-sign-wilcoxon-runs/lessons/L1.md) | 1893 | 1 | 1 | 3 | 1 | 1 | 1 |
| [M04-L4](../phase-00-biostatistics-basics/M04-data-preparation-cleaning/lessons/L4-merge-append-aggregate.md) | 1937 | 1 | 0 | 3 | 0 | 1 | 1 |
| [M82-README](../phase-12-reporting-projects/M82-reporting-reproducibility/lessons/README.md) | 1975 | 1 | 0 | 5 | 1 | 1 | 1 |
| [M04-L1](../phase-00-biostatistics-basics/M04-data-preparation-cleaning/lessons/L1-workflow.md) | 1979 | 1 | 0 | 2 | 0 | 1 | 1 |
| [M03-L1](../phase-00-biostatistics-basics/M03-population-sampling-study-design/lessons/L1-population-sample.md) | 2001 | 1 | 0 | 2 | 0 | 1 | 1 |
| [M05-L2](../phase-01-data-description/M05-central-tendency-dispersion/lessons/L2-dispersion.md) | 2008 | 1 | 0 | 25 | 0 | 1 | 1 |
| [M77-README](../phase-11-lab-genetics-omics/M77-cluster-heatmap/lessons/README.md) | 2023 | 2 | 2 | 4 | 1 | 1 | 1 |
| [M65-README](../phase-09-medical-research-methods/M65-mediation-moderation/lessons/README.md) | 2040 | 1 | 4 | 4 | 1 | 1 | 1 |
| [M01-L2](../phase-00-biostatistics-basics/M01-data-and-variables/lessons/L2-variable-types-and-scales.md) | 2066 | 1 | 0 | 2 | 1 | 1 | 1 |
| [M06-L3](../phase-01-data-description/M06-distribution-shape-outliers/lessons/L3-outliers.md) | 2096 | 1 | 0 | 13 | 0 | 1 | 1 |
| [M02-L2](../phase-00-biostatistics-basics/M02-math-prerequisites/lessons/L2-notation-sigma.md) | 2133 | 1 | 0 | 55 | 0 | 1 | 1 |
| [M02-L4](../phase-00-biostatistics-basics/M02-math-prerequisites/lessons/L4-functions-lines-growth.md) | 2165 | 1 | 0 | 36 | 0 | 1 | 1 |
| [M01-L1](../phase-00-biostatistics-basics/M01-data-and-variables/lessons/L1-data-observation-variable.md) | 2186 | 1 | 0 | 0 | 1 | 1 | 1 |
| [M01-L4](../phase-00-biostatistics-basics/M01-data-and-variables/lessons/L4-missing-data-and-measurement-error.md) | 2240 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M01-L3](../phase-00-biostatistics-basics/M01-data-and-variables/lessons/L3-dataset-structure.md) | 2299 | 1 | 0 | 3 | 1 | 1 | 1 |
| [M04-L3](../phase-00-biostatistics-basics/M04-data-preparation-cleaning/lessons/L3-recode-compute.md) | 2308 | 1 | 0 | 22 | 0 | 1 | 1 |
| [M03-L3](../phase-00-biostatistics-basics/M03-population-sampling-study-design/lessons/L3-error-and-bias.md) | 2322 | 1 | 0 | 5 | 0 | 1 | 1 |
| [M04-L2](../phase-00-biostatistics-basics/M04-data-preparation-cleaning/lessons/L2-detecting-errors.md) | 2325 | 1 | 0 | 10 | 0 | 1 | 1 |
| [M02-L3](../phase-00-biostatistics-basics/M02-math-prerequisites/lessons/L3-powers-roots-logs.md) | 2401 | 1 | 0 | 47 | 0 | 1 | 1 |
| [M02-L1](../phase-00-biostatistics-basics/M02-math-prerequisites/lessons/L1-numbers-percent-ratio.md) | 2437 | 1 | 0 | 64 | 0 | 1 | 1 |
| [M78-README](../phase-11-lab-genetics-omics/M78-discriminant-multivariate/lessons/README.md) | 2457 | 1 | 4 | 3 | 1 | 1 | 1 |
| [M03-L2](../phase-00-biostatistics-basics/M03-population-sampling-study-design/lessons/L2-sampling-methods.md) | 2524 | 1 | 0 | 10 | 0 | 1 | 1 |
| [M07-README](../phase-01-data-description/M07-categorical-frequency-tables/lessons/README.md) | 2623 | 1 | 0 | 22 | 0 | 0 | 0 |
| [M59-README](../phase-09-medical-research-methods/M59-competing-risks/lessons/README.md) | 2757 | 2 | 0 | 7 | 1 | 1 | 1 |
| [M29-README](../phase-04-mean-comparisons/M29-equivalence-noninferiority/lessons/README.md) | 2773 | 2 | 0 | 10 | 0 | 0 | 0 |
| [M03-L5](../phase-00-biostatistics-basics/M03-population-sampling-study-design/lessons/L5-causation-randomization.md) | 2780 | 1 | 0 | 4 | 0 | 1 | 1 |
| [M03-L4](../phase-00-biostatistics-basics/M03-population-sampling-study-design/lessons/L4-study-designs.md) | 2786 | 1 | 0 | 8 | 0 | 1 | 1 |
| [M27-README](../phase-04-mean-comparisons/M27-mancova/lessons/README.md) | 2964 | 2 | 0 | 13 | 0 | 0 | 1 |
| [M31-README](../phase-05-nonparametric-tests/M31-mann-whitney-two-groups/lessons/README.md) | 2990 | 3 | 0 | 9 | 0 | 0 | 0 |
| [M02-README](../phase-00-biostatistics-basics/M02-math-prerequisites/lessons/README.md) | 3025 | 1 | 0 | 23 | 1 | 1 | 1 |
| [M63-README](../phase-09-medical-research-methods/M63-bootstrap-permutation/lessons/README.md) | 3102 | 1 | 3 | 5 | 1 | 1 | 1 |
| [M80-README](../phase-11-lab-genetics-omics/M80-microbiome/lessons/README.md) | 3117 | 1 | 5 | 3 | 1 | 1 | 1 |
| [M81-README](../phase-11-lab-genetics-omics/M81-prediction-ml/lessons/README.md) | 3166 | 1 | 2 | 3 | 1 | 1 | 1 |
| [M19-README](../phase-04-mean-comparisons/M19-paired-t-test/lessons/README.md) | 3172 | 3 | 0 | 11 | 1 | 1 | 1 |
| [M38-README](../phase-06-categorical-data/M38-cochran-mantel-haenszel/lessons/README.md) | 3192 | 1 | 0 | 9 | 1 | 1 | 1 |
| [M75-README](../phase-11-lab-genetics-omics/M75-pca-efa/lessons/README.md) | 3204 | 1 | 3 | 4 | 1 | 1 | 1 |
| [M36-README](../phase-06-categorical-data/M36-trend-ordinal-tables/lessons/README.md) | 3210 | 1 | 0 | 14 | 1 | 1 | 1 |
| [M64-README](../phase-09-medical-research-methods/M64-bayesian/lessons/README.md) | 3234 | 1 | 7 | 6 | 1 | 1 | 1 |
| [M08-README](../phase-01-data-description/M08-data-visualization/lessons/README.md) | 3246 | 6 | 1 | 8 | 1 | 1 | 1 |
| [M45-README](../phase-07-correlation-agreement/M45-multiple-testing/lessons/README.md) | 3266 | 1 | 0 | 8 | 1 | 1 | 1 |
| [M76-README](../phase-11-lab-genetics-omics/M76-cfa-sem/lessons/README.md) | 3307 | 1 | 0 | 8 | 1 | 1 | 1 |
| [M70-README](../phase-10-time-series-spatial/M70-time-series/lessons/README.md) | 3363 | 1 | 4 | 4 | 1 | 1 | 1 |
| [M50-README](../phase-08-regression-modeling/M50-conditional-logistic/lessons/README.md) | 3380 | 2 | 0 | 8 | 1 | 1 | 1 |
| [M44-README](../phase-07-correlation-agreement/M44-reliability-irt/lessons/README.md) | 3395 | 1 | 0 | 10 | 1 | 1 | 1 |
| [M17-README](../phase-04-mean-comparisons/M17-one-sample-t-z-test/lessons/README.md) | 3410 | 1 | 0 | 8 | 0 | 1 | 1 |
| [M43-README](../phase-07-correlation-agreement/M43-icc-bland-altman-method-comparison/lessons/README.md) | 3453 | 1 | 0 | 14 | 1 | 1 | 1 |
| [M24-README](../phase-04-mean-comparisons/M24-ancova/lessons/README.md) | 3490 | 1 | 6 | 11 | 1 | 1 | 1 |
| [M22-README](../phase-04-mean-comparisons/M22-repeated-measures-anova/lessons/README.md) | 3502 | 2 | 4 | 5 | 1 | 1 | 1 |
| [M52-README](../phase-08-regression-modeling/M52-glm-count-loglinear/lessons/README.md) | 3513 | 1 | 0 | 12 | 1 | 1 | 1 |
| [M30-README](../phase-05-nonparametric-tests/M30-sign-wilcoxon-runs/lessons/README.md) | 3514 | 1 | 5 | 7 | 1 | 1 | 1 |
| [M23-README](../phase-04-mean-comparisons/M23-two-way-rm-mixed-anova/lessons/README.md) | 3519 | 1 | 5 | 7 | 1 | 1 | 1 |
| [M09-README](../phase-02-probability-distributions/M09-probability-bayes/lessons/README.md) | 3525 | 1 | 0 | 22 | 0 | 1 | 1 |
| [M14-README](../phase-03-statistical-inference/M14-hypothesis-testing/lessons/README.md) | 3631 | 2 | 0 | 5 | 1 | 1 | 1 |
| [M54-README](../phase-08-regression-modeling/M54-model-selection-validation/lessons/README.md) | 3675 | 1 | 0 | 10 | 1 | 1 | 1 |
| [M20-README](../phase-04-mean-comparisons/M20-one-way-anova/lessons/README.md) | 3678 | 1 | 0 | 20 | 0 | 0 | 0 |
| [M51-README](../phase-08-regression-modeling/M51-multinomial-ordinal-logistic/lessons/README.md) | 3680 | 1 | 4 | 6 | 1 | 1 | 1 |
| [M15-README](../phase-03-statistical-inference/M15-effect-size-power/lessons/README.md) | 3716 | 1 | 0 | 16 | 1 | 1 | 1 |
| [M40-README](../phase-07-correlation-agreement/M40-correlation/lessons/README.md) | 3756 | 2 | 0 | 9 | 1 | 1 | 1 |
| [M53-README](../phase-08-regression-modeling/M53-nonlinear-dose-response-growth/lessons/README.md) | 3772 | 1 | 0 | 14 | 1 | 1 | 1 |
| [M42-README](../phase-07-correlation-agreement/M42-kappa-agreement/lessons/README.md) | 3788 | 1 | 0 | 9 | 1 | 1 | 1 |
| [M26-README](../phase-04-mean-comparisons/M26-manova/lessons/README.md) | 3834 | 2 | 0 | 12 | 0 | 0 | 0 |
| [M13-README](../phase-03-statistical-inference/M13-estimation-confidence-intervals/lessons/README.md) | 3881 | 2 | 0 | 20 | 1 | 1 | 1 |
| [M06-README](../phase-01-data-description/M06-distribution-shape-outliers/lessons/README.md) | 3887 | 1 | 0 | 23 | 0 | 0 | 0 |
| [M46-README](../phase-08-regression-modeling/M46-simple-linear-regression/lessons/README.md) | 3899 | 2 | 7 | 18 | 1 | 1 | 1 |
| [M05-README](../phase-01-data-description/M05-central-tendency-dispersion/lessons/README.md) | 3928 | 1 | 0 | 35 | 0 | 0 | 0 |
| [M37-README](../phase-06-categorical-data/M37-mcnemar-cochran-q/lessons/README.md) | 3938 | 1 | 0 | 9 | 1 | 1 | 1 |
| [M21-README](../phase-04-mean-comparisons/M21-two-way-factorial-anova/lessons/README.md) | 3939 | 1 | 26 | 18 | 1 | 1 | 1 |
| [M57-README](../phase-09-medical-research-methods/M57-survival-km-logrank/lessons/README.md) | 3977 | 1 | 6 | 9 | 1 | 1 | 1 |
| [M28-README](../phase-04-mean-comparisons/M28-experimental-designs/lessons/README.md) | 3981 | 1 | 0 | 10 | 0 | 0 | 0 |
| [M47-README](../phase-08-regression-modeling/M47-multiple-linear-regression/lessons/README.md) | 3999 | 1 | 8 | 18 | 1 | 1 | 1 |
| [M11-README](../phase-02-probability-distributions/M11-continuous-distributions-normality/lessons/README.md) | 4003 | 3 | 7 | 16 | 1 | 1 | 1 |
| [M49-README](../phase-08-regression-modeling/M49-binary-logistic/lessons/README.md) | 4018 | 1 | 0 | 17 | 1 | 1 | 1 |
| [M25-README](../phase-04-mean-comparisons/M25-hotelling-t2/lessons/README.md) | 4050 | 2 | 8 | 17 | 1 | 1 | 1 |
| [M39-README](../phase-06-categorical-data/M39-epidemiologic-measures/lessons/README.md) | 4066 | 2 | 0 | 14 | 1 | 1 | 1 |
| [M18-README](../phase-04-mean-comparisons/M18-independent-t-test/lessons/README.md) | 4070 | 1 | 0 | 10 | 1 | 1 | 1 |
| [M62-README](../phase-09-medical-research-methods/M62-missing-data-imputation/lessons/README.md) | 4083 | 1 | 5 | 6 | 1 | 1 | 1 |
| [M10-README](../phase-02-probability-distributions/M10-discrete-distributions/lessons/README.md) | 4090 | 1 | 7 | 16 | 1 | 1 | 1 |
| [M35-README](../phase-06-categorical-data/M35-chi-square-fisher/lessons/README.md) | 4158 | 2 | 0 | 17 | 1 | 1 | 1 |
| [M48-README](../phase-08-regression-modeling/M48-splines-robust-quantile/lessons/README.md) | 4183 | 2 | 0 | 24 | 1 | 1 | 1 |
| [M73-README](../phase-11-lab-genetics-omics/M73-laboratory-methods/lessons/README.md) | 4201 | 1 | 9 | 6 | 1 | 1 | 1 |
| [M12-README](../phase-02-probability-distributions/M12-sampling-distribution-clt/lessons/README.md) | 4238 | 2 | 5 | 5 | 1 | 1 | 1 |
| [M55-README](../phase-09-medical-research-methods/M55-linear-mixed-models/lessons/README.md) | 4261 | 1 | 8 | 6 | 1 | 1 | 1 |
| [M33-README](../phase-05-nonparametric-tests/M33-factorial-nonparametric/lessons/README.md) | 4309 | 2 | 5 | 19 | 1 | 1 | 1 |
| [M60-README](../phase-09-medical-research-methods/M60-diagnostic-accuracy-roc/lessons/README.md) | 4318 | 2 | 0 | 10 | 1 | 1 | 1 |
| [M34-README](../phase-06-categorical-data/M34-one-proportion-goodness-of-fit/lessons/README.md) | 4322 | 1 | 6 | 10 | 1 | 1 | 1 |
| [M61-README](../phase-09-medical-research-methods/M61-sample-size-power/lessons/README.md) | 4328 | 1 | 0 | 16 | 1 | 1 | 1 |
| [M04-README](../phase-00-biostatistics-basics/M04-data-preparation-cleaning/lessons/README.md) | 4425 | 1 | 0 | 17 | 0 | 0 | 0 |
| [M41-README](../phase-07-correlation-agreement/M41-partial-other-coefficients/lessons/README.md) | 4482 | 2 | 0 | 12 | 1 | 1 | 1 |
| [M56-README](../phase-09-medical-research-methods/M56-glmm-gee/lessons/README.md) | 4517 | 1 | 0 | 5 | 1 | 1 | 1 |
| [M32-README](../phase-05-nonparametric-tests/M32-kruskal-friedman-k-groups/lessons/README.md) | 4569 | 1 | 4 | 10 | 1 | 1 | 1 |
| [M16-README](../phase-03-statistical-inference/M16-assumptions-test-selection/lessons/README.md) | 4758 | 3 | 5 | 9 | 1 | 1 | 1 |
| [M58-README](../phase-09-medical-research-methods/M58-survival-cox-multistate/lessons/README.md) | 5399 | 1 | 9 | 9 | 1 | 1 | 1 |
