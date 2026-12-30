# Phase 10 — Quality control, delivery status and remaining gates
**Date:** 2026-12-29  
**Repository:** `raminabiri/course-biostatistics`  
**Working branch:** `rewrite/phase-10`  
**Protected source:** `main` (not edited)

## 1. Scope and source inspection
The repository tree of main contains 102 Phase 10 file blobs across M70, M71 and M72. The audit inspected the original major lesson texts, the two M70 lesson files, M71/M72 consolidated lessons, exercise sets and solutions, CSV tables, software/video metadata and recorded execution reports. It did **not** re-read or execute all 102 source blobs in their entirety. Accordingly, the source-level audit is substantive but **not a complete independent verification of every original file**. See `REWRITE_AUDIT.md`.

Four pre-existing lesson identities were retained (M70 L1+L2, M71 L1, M72 L1). Existing data and teaching material were not discarded. New higher-level chapters supplement the originals, rather than implying all legacy explanations are rewritten line by line.

## 2. Content additions
- Three expanded scientific chapters: M70 (trend, seasonal decomposition, ARIMA/SARIMA, autocorrelation, interrupted time series, surveillance), M71 (CRS, disease mapping, SIR, fixed-prior vs estimated empirical Bayes, Moran/LISA/Getis–Ord/scan) and M72 (SAR lag/error, proper/intrinsic CAR, GWR, spatiotemporal models, residual diagnostics and outbreak alerts).
- Original M70 general exercise counts expanded from 15 to 30 **per lesson**, including corresponding written answers.
- Original M71 and M72 exercise sets retained at 30 **per lesson**, with the original solution files. Their short answers are not all sufficiently expansive to be certified as comprehensive research-level explanations.
- For each of four lessons, 15 new written, answered software exercises (3 each Excel, R, SPSS, GraphPad Prism and Python), for **60** total.
- Total general exercise count **120** with existing/new answers; software labs **60**, aggregate **180**. Counting headings verifies thresholds, not pedagogical perfection.
- Four simulated, documented datasets: M70 72-month time series, M71 16-area artificial grid, 24 rook adjacency edges, and M72 16-area × 36-month (576-row) simulated panel.
- Two generated SVG grid maps explicitly labeled **synthetic, unitless, not real geography**.
- A standard-library data generator, numerical checker, and Python spatial-demo code; authoritative source links and video metadata with honest playback-review status.

## 3. Numerical verification observed
An independent local Python verification run on matching synthetic data completed **21 assertions** with no failures. Recorded environment:
- Python 3.13.5
- numpy 2.3.5; pandas 2.2.3; scipy 1.17.0; statsmodels 0.14.6; matplotlib 3.10.8.

Key test outputs:
- M70: seasonal/segmented OLS-HAC level change ≈ **−3.59418**, slope-change ≈ **−0.0908623**; SARIMAX(1,0,0) with exogenous season/time/intervention converged; AIC ≈ **435.291**, Ljung–Box lag12 p≈**0.766**. These numbers refer to synthetic observations, not patient data.
- M71: binary rook Moran I≈**−0.0039438613**, one-sided permutation p≈**0.379** using 1999 permutations and seed 20261229. Gamma–Poisson marginal EB optimization converged; fitted shape≈**2980.96**, rate≈**2375.50**. Estimates of this magnitude in a 16-region toy sample signal weakly identified shrinkage; do not treat as stable epidemiologic parameters.
- M72: Poisson GLM with *oracle truth_outbreak* indicator: RR≈**1.81911**, Wald CI95%≈**1.66491–1.98760**. This **is not prospective outbreak detection** because it uses the true injected event label.
- Independent small-grid demonstrations of Gaussian SAR (estimated ρ≈**−0.2338**), proper-CAR Gaussian posterior conditional on fixed parameters and GWR weighted least squares completed. These are **teaching demonstrations**, not validated hierarchical spatial epidemiology fits.

The Python source available on the branch is intended for reproducibility; not every GitHub-hosted file was fetched into the container and rerun byte-for-byte following upload. Numerical results correspond to the same declared simulated input tables and equivalent local analysis implementations.

## 4. Explicit software support limits

| Program | Valid use documented | What was actually executed in this session | What cannot be claimed |
|---|---|---|---|
| Excel | Import, dates, rate/SIR, LINEST for basic segmented OLS, small matrix calculations, graphs | workbook created/exported using artifact tooling, **not Microsoft Excel itself** | Native specialized spatial autoregression, CAR, GWR, LISA or SaTScan |
| R | Base time series/ARIMA, spdep Moran/LISA/Getis, spatialreg SAR | **R runtime not executed** | Cross-platform numerical equivalence or successful package installs |
| SPSS | Data/variable management, basic regression/GLM where available, descriptive summaries | **SPSS runtime not executed** | Native advanced spatial stack, exact features without version/license |
| GraphPad Prism | XY/Column visualization and imported externally calculated estimates | **Prism runtime not executed** | ARIMA-errors ITS, CAR, GWR, permutation LISA or spatial scan |
| Python | Reproducible simulations, OLS-HAC, SARIMAX, Poisson GLM, Moran and EB optimization; small-grid SAR/CAR/GWR demos | **Executed locally** | Full clinical outbreak validation, real geography, extensive multi-region Bayesian CAR posterior convergence |

## 5. Formal acceptance gates

| Gate | State | Notes |
|---|---|---|
| Separate branch and untouched main | **PASS** | GitHub compare found changed paths all under `phase-10-time-series-spatial/` |
| At least 30 general exercises per lesson | **COUNT PASS** | Four lessons × 30, answers present |
| Five programs × three labs per lesson | **COUNT PASS** | Four lessons × 15, written solutions/codes |
| Non-fabricated proprietary app capabilities | **PASS at documentation review** | Specialty modeling routed to R/Python and SaTScan |
| Synthetic data declarations / codebook / seed | **PASS** | `DATA_PROVENANCE.md`, generator and CSV |
| Generated map with no fake GIS attribution | **PASS** | Unitless synthetic grid SVG; not an actual map of disease burden |
| Numerical Python code and plots | **PARTIAL PASS** | 21 local assertions and numerical example runs; comprehensive independent CI and package-compatibility matrix not complete |
| Fully rerun and verify **all** GitHub original source files | **OPEN** | Source inspection selective rather than all 102 full text/source execution |
| Direct application validation in R, SPSS, Excel, Prism | **OPEN** | Not performed |
| Full professional Bayesian CAR/GWR/space-time scan benchmarking | **OPEN** | Concepts and simple demonstrations only |
| Every answer independently vetted for deep explanatory completeness | **OPEN** | Legacy M71/M72 concise solutions especially need expansion |
| Every linked video watched/teaching content checked | **OPEN** | Official source URLs and indexed metadata documented; playback review incomplete |

## 6. Publication readiness assessment
**This branch is a substantial working rewrite, but it does not yet satisfy a strict claim of 100% completed, independently verified university-level Phase 10.** Numeric exercise minima are met; scientific concepts and limitations are documented; still-open gates are clearly itemized above. An editor should finish independent application testing, strengthen all shorter legacy solutions, introduce larger georeferenced public training data if appropriate, compare fuller CAR/spatiotemporal/scan models, and review all media links before labeling it “final.”

Do not merge the branch into main until these gates are addressed and a reviewer accepts the evidence.


---

# گزارش کنترل کیفیت مرحله دوم — ۲۰۲۶-۱۲-۳۰

این الحاقیه وضعیت فعلی را در مواردی که گزارش تاریخی بالا هنوز باز اعلام کرده بود، به‌روز می‌کند. منابع، داده‌ها و مثال‌های مصنوعی اصلی محفوظ‌اند. فقط شاخه rewrite/phase-10 زیر پوشه فاز تغییر داده شد؛ ادغام صورت نگرفت.

## ۱. پوشش واقعی و ممیزی
- درخت main از ۱۰۲ blob: ۷۸ فایل غیرخالی UTF-8 به‌طور کامل با GitHub connector بازیابی، هر سه PNG اصلی دریافت/مشاهده، ۲۱ placeholder صفر بایتی بررسی درخت شد. [فهرست ممیزی کامل مسیرها](references/ORIGINAL_SOURCE_INVENTORY.tsv) و [ممیزی تفصیلی](REWRITE_AUDIT.md). این پوشش بازیابی است؛ ادعای peer review خط‌به‌خط همه ۷۸ متن یا اجرای همه کدهای محصور در Markdown نیست.
- ۱۰ اسکریپت Python قدیمی، شامل ۴ محاسبه اصلی، ۳ hand_check و ۳ نمودار، با داده اصلی دریافت‌شده از main موفق اجرا شدند. خروجی‌های M70 (1,−5,−2,−11؛ MAE=4,0)، M71 (SIRهای ۱،۲،۴،۵ و I=.4)، M72 (SAR=3,4,5 و EWMA=10,10.5,11.875,13.40625) کنترل شدند. هر سه شکل قدیمی درست و خوانا بودند؛ M71 نمودار شمار و نه نقشه واقعی است.
- ۶۰ پاسخ اصلی M71/M72 گسترش یافتند، شناسه و سؤال اولیه حفظ شد. چهار درس موجود همچنان هرکدام ۳۰ سؤال و ۳۰ پاسخ دارند؛ شمارش headings فایل‌های GitHub این را تأیید کرد. هر درس ۱۵ تمرین نرم‌افزاری (۳×۵)، مجموع ۶۰. در دو کارگاه جدید ۸+۱۰ تمرین پژوهشی اضافه با حل وجود دارد؛ مجموع ۱۳۸ تمرین عمومی (۱۲۰ اصلی +۱۸ تکمیلی) و ۶۰ تمرین نرم‌افزاری، جمع ۱۹۸. شمارش جای بررسی کیفیت فردی همه تمرین‌ها را نمی‌گیرد.
- تمرین‌های R-03 و PY-03 در M72 از الگوی oracle قبلی به آشکارسازی آینده‌نگر تغییر یافتند. نتیجه oracle تاریخی به عنوان نتیجه holdout استفاده نمی‌شود.

## ۲. اجرای مجدد کدهای ثبت‌شده
محیط فعلی Python 3.12.16، numpy 2.3.5، pandas 2.2.3، scipy 1.17.0، matplotlib 3.10.8؛ statsmodels در این محیط نصب نیست. چهار اسکریپت جدید Python پس از commit دوباره از GitHub خوانده و اجرا شدند. دو CSV خروجی دقیقاً با `cmp` (پس از حفظ newline پایانی) با خروجی ثبت‌شده برابر بودند. SVG ثبت‌شده و بازتولیدشده با XML parser معتبر و نقشه PNG محلی بصری کنترل شد. این تست، کد جدید و داده شاخه را تأیید می‌کند، نه همه فایل‌های جدید مرحله اول یا CI کل مخزن.

| آزمون/کنترل | نتیجه |
|---|---|
| M71 pooled SIR | 1.254777 |
| Garwood 95% CI برای O=12، E=8 | 0.775072–2.620198 |
| EB شکل/نرخ | 22026.465 / 17553.910؛ برخورد با کران shape، مدل همگن NLL اندکی بهتر (41.842634 vs 41.843435) |
| Moran خام rook دودویی | -0.003944؛ p=.3670، 1999 جایگشت |
| Moran خام queen دودویی | -0.133185؛ p=.7060 |
| LISA log-ratio | صفر q<.05 در BH آموزشی؛ Gi* max=1.311660 |
| SAR Gaussian ML | rho=-0.233814؛ AIC=10.016117؛ innovation Moran=.007692 |
| SEM Gaussian ML | lambda=-0.191320؛ AIC=10.157459؛ innovation Moran=-.001821 |
| اثرهای مستقیم/غیرمستقیم/کل SAR | .132521 / -.027129 / .105391 |
| CAR proper Gaussian | میانگین پسین شرطی از -.291187 تا .358552، پارامترها ثابت |
| ICAR/BYM2 | scaling=.471630؛ min eigen prior covariance=.064؛ نه posterior fit |
| GWR | h=4؛ LOO RMSE=.300958، نه spatial blocked CV |

## ۳. آشکارسازی طغیان آینده‌نگر
آموزش ماه‌های ۱–۱۲ و آزمون ماه‌های ۱۳–۳۶، ۳۸۴ منطقه-ماه، ۴۱ ناحیه کاندید و ۱۹۹۹ پنل شبیه‌سازی null در هر ماه. هیچ truth column قبل از تثبیت همه پیش‌بینی‌ها/هشدارها وارد مدل نشد؛ expected مصنوعی آینده به عنوان ورودی ازپیش‌معلوم فرض شده است. در کاربرد واقعی لازم است زمان دسترسی expected و داده‌های تأخیری مستقلاً کنترل شود.

| روش | TP | FP | FN | TN | حساسیت | FPR | تأخیر اولین هشدار |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Poisson تک‌ناحیه Bonferroni | 8 | 2 | 16 | 358 | .3333 | .00556 | ۱ ماه |
| Scan baseline ثابت | 24 | 20 | 0 | 340 | 1.0000 | .05556 | صفر ماه |

در ماه ۱۹، scan با p=.0005 چهار ناحیه تزریق‌شده را نشانه‌گذاری کرد؛ ۱۱ ماه از ۲۴ ماه هشدار داشت. روش B حساس‌تر ولی PPV کمتر (.5455 در برابر .8) است. تعریف FP بر مبنای منطقه-ماه جاری است و هشدار تداومی پس از پایان رخداد نیز FP محسوب می‌شود. هیچ ادعای اعتبار بالینی، کنترل نرخ کلی هشدار بلندمدت، مهار overdispersion یا معادل بودن کامل با SaTScan وجود ندارد. این آزمایش تنها یک مسیر مصنوعی و فرض baseline plug-in را پوشش می‌دهد.

## ۴. مسیر فایل‌ها
- [درس M71](M71-disease-mapping-spatial-clusters/lessons/RESEARCH-LAB.md)، [درس M72](M72-spatial-regression-spatiotemporal/lessons/RESEARCH-LAB.md).
- [کد M71](scripts/m71_mapping_lab.py)، [کد Python M72](scripts/phase10_advanced_lab.py)، [کد نقشه](scripts/plot_prospective_scan.py).
- [کد R](scripts/phase10_advanced_lab.R): base R و گزینه Poisson BYM2 با INLA؛ **نصب/اجرای R و INLA در محیط جاری ممکن نبود**. هیچ نتیجه posterior کامل ادعا نشده.
- [خروجی M71](M71-disease-mapping-spatial-clusters/data/m71_estimates.csv)، [خروجی آینده‌نگر](M72-spatial-regression-spatiotemporal/data/prospective_scores.csv)، [نقشه مصنوعی ماه ۱۹](M72-spatial-regression-spatiotemporal/figures/prospective_month19.svg).

## ۴-ب. آزمایش تکمیلی فضایی–زمانی CAR–AR1
[کد مستقل Python](scripts/spatiotemporal_map_lab.py) نیز از GitHub دوباره خوانده و اجرا شد. Poisson latent Gaussian با precision جداپذیر proper CAR × AR1، پارامترهای ثابت α=.7، ρ=.6، τ=2، مد شرطی (MAP) و پنجره آموزشی متحرک ۱۲ ماهه. هر ۲۴ بهینه‌سازی موفق و گرادیان کنترل شد. در ماه‌های ۱۳–۱۸ NLL plug-in متوسط 2.809320 در برابر 2.783907 baseline ثابت؛ در کل آزمون 3.052008 در برابر 3.133733. با cutoff تک‌ناحیه: TP=4، FP=1، FN=20، TN=359. حساسیت کمتر علیرغم NLL بهتر کل آزمون، نمونه آموزشی خطر سازگاری baseline با طغیان پایدار است. این یک MAP با hyperparameter ثابت و عدم‌قطعیت پیش‌بینی لحاظ‌نشده است، نه posterior کامل یا p-value کالیبره‌شده.

## ۵. دروازه‌های باز
**تکمیل و انتشار نهایی هنوز تأیید نشده است.** Excel، SPSS و Prism بومی اجرا نشده‌اند؛ R/INLA و بسته‌های spdep/spatialreg آزمون نشده‌اند. مدل Bayesian کامل CAR/BYM2 (posterior و predictive check)، GWR بلوکی، مدل فضایی–زمانی سلسله‌مراتبی کامل با AR1 و تعامل، scan کالیبره‌شده چندسناریویی با baseline برآوردی، و پیش‌بینی در داده خارجی نیاز به اعتبارسنجی دارند. بررسی ویدئوها در حد URL/metadata بوده و همه ویدئوها پخش/بازبینی نشده‌اند. نسخه فعلی همه موضوعات اصلی را پوشش می‌دهد اما ادعای بازنویسی خط‌به‌خط و آزمایش همه مسیرهای نرم‌افزاری صحیح نیست. شاخه main تا پذیرش مستقل و اجازه صریح ادغام محافظت شود.

---

# گزارش کنترل کیفیت مرحله سوم — ۲۰۲۶-۱۲-۳۰

این الحاقیه وضعیت فعلی دروازه‌های باز مرحله دوم را به‌روز می‌کند. هیچ تغییری در main یا فاز دیگری صورت نگرفته است. چهار درس اولیه محفوظ‌اند؛ ۱۲ تمرین حل‌شده M70 (۶+۶) و ۱۰ تمرین حل‌شده M72 اضافه شد. مجموع کنونی ۱۲۰ اصلی +۴۰ تکمیلی عمومی +۶۰ نرم‌افزاری = ۲۲۰. این شمارش ادعای peer review مستقل همه تمرین‌ها نیست.

## اجرای واقعی و بازتولید
- [M70 inference/forecast](scripts/m70_inference_forecast_lab.py)، [GWR nested CV](scripts/gwr_blocked_cv.py)، [BYM2 MCMC](scripts/bym2_mcmc_lab.py)، [Scan multi-scenario](scripts/scan_calibration_lab.py) پس از commit دوباره از GitHub خوانده و اجرا شدند؛ exit موفق. چهار CSV تازه با cmp دقیقاً برابر فایل‌های ثبت‌شده بودند.
- [نقشه posterior RR و interval width](M71-disease-mapping-spatial-clusters/figures/bym2_posterior_grid.svg) از جدول posterior تولید، PNG پیش‌نمایش بصری بررسی و SVG ثبت‌شده و بازتولیدشده با XML parser کنترل شدند. [کد نقشه](scripts/plot_bym2_posterior.py) نیز از GitHub خوانده و اجرا شد. شبکه مصنوعی است، نه نقشه جغرافیایی واقعی.
- [R companion](scripts/phase10_validation_companion.R) برای M70/HAC/Poisson/rolling و GWR nested نوشته شد؛ Rscript موجود نیست و اجرا نشده است. Excel/SPSS/Prism نیز اجرا نشده‌اند.

## یافته‌های M70
OLS اثر فوری −3.594، CI95% تقریبی −8.165 تا .976؛ HAC4 همان ضریب و CI −7.027 تا −.161؛ GLS AR1 rho=.029739 و CI −8.094 تا .887. این اختلاف نشان‌دهنده حساسیت استنباط به covariance است، نه گزینش روش طبق p. Poisson offset RR=.873986 (CI .728320–1.048785) و Pearson dispersion .912984. Rolling یک‌گام ۳۶ ماه: naive MAE=5.388889، seasonal naive MAE=5.416667، ARIMA110 شرطی RMSE=6.824004 و MAE=5.434882. پیش‌بینی conditional LS و بدون interval؛ به‌عنوان Kalman exact ML ادعا نشده. [درس](M70-time-series/lessons/RESEARCH-LAB.md)، [جدول forecast](M70-time-series/data/rolling_forecasts.csv).

## یافته‌های M72/M71
- Nested 4-quadrant CV: GWR RMSE=.321803 و MAE=.253267؛ global RMSE=.258652 و MAE=.208946. فقط ۱۶ ناحیه، بدون buffer و بدون داده خارجی.
- BYM2 Poisson با sigma و phi نمونه‌گیری‌شده: 4×20000 retained draws، 4×5000 warmup؛ rank/folded Rhat max=1.004599، classical max=1.004645، approximate ESS min=1638.54. sigma median=.1019 (CrI .0050–.3293) و phi median=.5026 (CrI .0252–.9756). PPC total observed 197، predictive 95% [160,237]، tail fraction .49836؛ discrepancy Pearson .54494. phi ضعیف شناسایی شده؛ prior ساده و نه PC؛ MC diagnostics مستقل با ArviZ/INLA، trace و rank-based tail ESS و prior sensitivity هنوز لازم.
- Scan: ۳۰۰۰ trajectory calibration و ۸۰۰۰ evaluation مستقل، ۴۱ ناحیه کاندید و ۲۴ ماه. نرخ any false alarm در null Poisson: pointwise 55.4% و horizon 5.1% (Wilson 3.90–6.64%). در null NB cutoff Poisson horizon: 99.3%؛ با NB-calibration: 5.0%. در سناریوی reporting shift: 100% هشدار. تشخیص در بازه رخداد focal RR1.4 با horizon 83.4% و delay شرطی 1.2722 ماه؛ این تشخیص زمانی است و localization را تأیید نمی‌کند. مدل null NB k=10 معلوم، وابستگی سلولی لحاظ نشده، baseline برآوردی از آموزش است.
- [درس پژوهشی](M72-spatial-regression-spatiotemporal/lessons/VALIDATION-LAB.md) · [جدول Scan](M72-spatial-regression-spatiotemporal/data/scan_scenario_results.csv) · [BYM2 posterior](M71-disease-mapping-spatial-clusters/data/bym2_posterior_summary.csv) · [جدول GWR](M71-disease-mapping-spatial-clusters/data/gwr_blocked_cv.csv).

## دروازه‌های باقی‌مانده (جایگزین وضعیت مرحله دوم)
در سطح مثال آموزشی مصنوعی: posterior BYM2 شامل hyperparameter و PPC، GWR بلوکی و scan چندسناریویی اکنون **اجرا شده‌اند**. اما برای تکمیل نهایی: R/INLA، Excel، SPSS و Prism بومی در دسترس نبودند؛ مدل کامل بیزی فضایی–زمانی (AR1/hyperparameter sampled)، حساسیت prior و اعتبارسنجی مستقل posterior، داده مکانی خارجی معتبر، مدل پیچیده‌تر تأخیر/وابستگی/overdispersion برآوردشده، localization scan و پوشش interval forecast، بازبینی ویدئوها و peer review کل محتوا همچنان بازند. نتیجه فعلی برای آموزش معتبرتر شده است، نه برای سامانه عملیاتی بالینی یا ادعای تکمیل ۱۰۰٪.
