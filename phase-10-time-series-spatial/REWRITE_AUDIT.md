# Phase 10 — Source audit and rewrite quality gate (2026-12-29)

## Scope and provenance
Branch: `rewrite/phase-10`, forked from `main`. All authored changes must remain below `phase-10-time-series-spatial/`. Existing source content is retained; supplementary material should not silently replace tested elementary examples.

GitHub tree inspection: 102 blobs in the Phase 10 folder (M70, M71, M72), including four primary lessons (M70: L1, L2; M71: L1; M72: L1), CSV datasets, per-platform instructions, exercises, solutions, R/Python scripts, and execution records. The review inspected the primary lessons, sample exercises and solutions, data files, reference metadata and RUNS documents; **it did not execute every original file or independently verify every previous reported run**. This document distinguishes observed evidence from remaining verification.

## Audited assets and critical findings

| Module | Original instructional dataset | Exercises already in primary lesson | Strength | Serious limitation |
|---|---|---:|---|---|
| M70 L1 | 12 monthly waiting-time values, mathematically exact segmented regression | 15 | Correct intervention-time encoding and counterfactual illustration | Perfect-fit series cannot support noise or autocorrelation inference; no applied ARIMA-error ITS demonstration |
| M70 L2 | 12 perfectly regular quarterly values | 15 | Transparent seasonal naive and drift arithmetic | Too few cycles for realistic ARIMA/SARIMA identification, valid uncertainty, or generalizable predictive accuracy |
| M71 L1 | 4 artificial areas on a one-dimensional line | 30 | Exact SIR and Moran I=0.4 illustration | No actual polygon geometry/CRS, empirical hyperparameter estimation for EB, validated local cluster significance or scan statistic implementation |
| M72 L1 | 4 observations: week and requests only | 30 | Correct 3-node algebraic illustration of spatial feedback, CAR/GWR overview | No spatial unit identifiers, geospatial coordinates, polygon topology or repeated regions for an estimated spatial or space-time model |

Additional findings:
- M71 fixed-shape/rate Gamma-Poisson shrinkage is a **Bayesian smoothing illustration**, not empirical Bayes until hyperparameters are learned from observations.
- Spatial lag `Wy` must not simply be inserted into OLS as though exogenous.
- Spatially correlated residuals after fitting a nonspatial model demand a deliberate diagnostic and model revision, not retrospective hotspot hunting.
- The existing software documentation provides import and basic graphics workflows. Direct execution of proprietary Excel, SPSS and GraphPad Prism was **not confirmed** by existing RUNS.md. R/Python RUNS claims were recorded in the source but not independently reproduced for every script in this audit.
- Original supplementary video JSON labels checks as `publisher_title_only`: availability/playback is not certified.
- A single fixed real-world map, geographic inference or outbreak alert should never be fabricated from the toy tables.

## Rewrite coverage and acceptance gates
1. Four existing lessons, each retaining its identity, require at least 30 **independent** general exercises with defensible, written answers (M70 needs at least 15 additional each; M71/M72 already have 30, but advanced response quality must be audited).
2. For **each** of the four lessons provide three exercises per program in Excel/R/SPSS/Prism/Python (minimum 60 software exercises total), including explicit substitutions where native geostatistics is unsupported.
3. M70: additive/multiplicative decomposition, ACF/PACF, stationarity, regular/seasonal differences, ARIMA/SARIMA, information criteria, residual checks, rolling-origin evaluation, intervention timing, autocorrelated errors and causal threats.
4. M71: geometry and appropriate CRS, age-standardized expected counts and SIR, uncertainty, gamma-Poisson smoothing with **estimated** priors, polygon contiguity, global/local Moran, Getis–Ord G/G*, SaTScan-type likelihood logic, multiplicity and confidentiality.
5. M72: lag and error SAR interpretation, proper CAR random effects and identifiability, GWR limits and local collinearity, spatial-temporal count models, Poisson offsets, spatiotemporal held-out validation, alert thresholds with false-alert auditing.
6. All new datasets marked synthetic or public with origin, codebook, temporal/spatial support, random seed, population denominator, missingness and limitations.
7. Record genuine computation, package versions and reproducibility logs. R, SPSS, Prism and Excel results must never be labelled executed merely because code or menu instructions were authored.
8. Verify URLs, avoid hypothetical menu paths, check cross-platform numerical agreement and protect main.

## Methods references (official/open)
- Forecasting: Principles and Practice, ARIMA: https://otexts.com/fpp3/arima.html
- Forecasting: Principles and Practice, residual diagnostics: https://otexts.com/fpp3/diagnostics.html
- statsmodels statespace: https://www.statsmodels.org/stable/statespace.html
- spdep Global Moran: https://r-spatial.github.io/spdep/reference/moran.html
- spdep Local Moran: https://r-spatial.github.io/spdep/reference/localmoran.html
- spdep Getis–Ord: https://r-spatial.github.io/spdep/reference/localG.html
- spatialreg ML spatial regression: https://r-spatial.github.io/spatialreg/reference/ML_models.html
- Spatial epidemiology and disease mapping reference: https://www.pymc.io/projects/examples/en/latest/
- Spatial data science: https://r-spatial.org/book/16-SpatialRegression.html

## Current gate status
- GitHub branch: created.
- Original source content: inspected selectively, full 102-file content re-execution pending.
- Course rewrite: in progress, **not certified complete**.
- Native proprietary application testing: not executed.

## ممیزی تکمیلی ۲۰۲۶-۱۲-۳۰

[فهرست متنی ۱۰۲ blob اصلی در main](references/ORIGINAL_SOURCE_INVENTORY.tsv) با مسیر، SHA، اندازه و وضعیت بازرسی ثبت شد. ۷۸ فایل غیرخالی UTF-8 به‌طور کامل از GitHub خوانده شدند؛ ۳ فایل PNG اصلی (۱۰۵۰×۵۷۰) دریافت/رمزگشایی و بصری بررسی شدند؛ ۲۱ placeholder خالی با اندازه صفر در درخت احراز شدند. بازیابی کامل به معنی بازبینی مستقل تک‌تک ادعاهای علمی، اجرای هر نمونه نرم‌افزاری یا بررسی ویدئو نیست. هیچ فایل اصلی در main نوشته نشد.

تمام ۱۰ اسکریپت Python قدیمی (۴ اسکریپت محاسبه اصلی، ۳ hand_check و ۳ read_data برای نمودار) روی CSVهای بازیابی‌شده از main اجرا و با exit 0 پایان یافتند؛ ۳ PNG و ۳ SVG محلی بازتولید شدند. R در این محیط وجود ندارد؛ ۷ اسکریپت R قدیمی فقط خوانده شده‌اند. نتایج قدیمی M70/M71/M72 بازتولید شدند (تغییر سطح −۵، تغییر شیب −۲؛ MAE ۴ و صفر؛ Moran چهارناحیه ۰٫۴؛ حل SAR ۳،۴،۵ و هشدار EWMA هفته ۴). در نمودارهای اصلی محور و داده درست‌اند، اما نمودار M71 نمودار شمار است نه نقشه فضایی حقیقی و M72 صرفاً شمار چهار هفته را نمایش می‌دهد.

بازبینی M71/M72 نشان داد مجموعه ۳۰ تمرین اصلی در هر درس محفوظ اما پاسخ‌ها غالباً یک‌خطی و بر مثال کوچک متمرکز بودند. ۶۰ پاسخ با استدلال، فرمول، مثال، هشدار تفسیر و توضیح گسترش یافتند. دو کارگاه مستقل تکمیلی شامل ۱۸ تمرین پژوهشی اضافه‌اند؛ درس مستقل جدید به شمار چهار درس موجود اضافه نشده است. در کارگاه M72، R-03 و PY-03 از oracle benchmark به روش آینده‌نگر تغییر یافتند؛ نتیجه oracle در گزارش تاریخی حفظ شده ولی شاخص آشکارسازی نیست.

مهم‌ترین نقص عددی جدید: در EB داده ۱۶ناحیه‌ای، shape با بهینه‌سازی چندشروع به کران exp(10) رسید؛ حد همگن NLL اندکی بهتر است. این یافته در درس و QA با تصریح عدم‌قطعیت hyperparameter درج شد. مدل فضایی و scan جدید آموزش‌محورند؛ نتایج دقیق در گزارش QA و CSV خروجی موجود است. کار بازبینی متنی کامل محتوا، بازنویسی جامع تمام راهنماهای نرم‌افزار قدیمی و ارزیابی تجربی R/INLA و GUIs همچنان باز است.

آزمایش تکمیلی CAR–AR1 پواسون با MAP، ۲۴ برازش rolling و دو تمرین جدید نیز اضافه شد؛ مدل full Bayesian posterior همچنان دروازه باز است.

## مرحله سوم — بررسی مسئله‌های باز
- M70: اثر مطلق ITS و RR شمارشی، covariance OLS/HAC و GLS AR1 و rolling-origin دقیقاً با داده ۷۲ماهه. ۱۲ تمرین تکمیلی (۶ برای هر درس).
- M72: nested-block CV، MCMC واقعی Poisson BYM2 با hyperparameter sampled، و Scan calibration چندسناریویی با calibration و evaluation جدا. ۱۰ تمرین تکمیلی، بدون افزودن شناسه درس مستقل. نتیجه MCMC از MAP قبلی متمایز است؛ هنوز INLA اجرا نشده و حساسیت prior نیاز به بررسی دارد.
- ۴ CSV بازتولید byte-for-byte؛ یک نقشه posterior RR و interval width بررسی بصری شد. کد R همراه نوشته شده ولی runtime موجود نبود.
