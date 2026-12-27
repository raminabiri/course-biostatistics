<div dir="rtl">

# M43 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M43_methods.csv](data/M43_methods.csv) | 24 | `id`، `method_a`، `method_b` |

## چگونه از همان داده در پنج برنامه شروع کنیم؟

**[Excel](../../phase-00-biostatistics-basics/M01-data-and-variables/excel/START.md)** — کارپوشهٔ خالی را باز کنید. از Data → From Text/CSV پیش‌نمایش ستون‌ها را ببینید. پیش از Load، نوع شناسه‌های دارای صفر آغازین را Text بگذارید. اگر میانگین با درس نمی‌خواند، با COUNT شمار عددها را بررسی کنید. سلول خالی و صفر اثر یکسان ندارند.

**[SPSS](../../phase-00-biostatistics-basics/M01-data-and-variables/spss/START.md)** — از File → Import Data → CSV نام ستون‌ها را از سطر اول بخوانید. در Variable View نوع عددها و کدهای گمشده را ببینید. پیش از تحلیل تازه، وضعیت Filter، Weight و Split File را بازبینی کنید. شمار موارد معتبر را در Output با گروه مورد بررسی بسنجید.

**[Prism](../../phase-00-biostatistics-basics/M01-data-and-variables/prism/START.md)** — از File → New Project چیدمان معرفی‌شده در راهنمای همان بخش را انتخاب کنید. اگر جدول Column است، عنوان گروه را بالای ستون بگذارید. برای XY ترتیب هر جفت را نگه دارید. اگر جدول شمارهاست، درصدها را جای شمار نگذارید. در Results نام روش و شمار داده‌های واردشده را بخوانید.

**[R](../../phase-00-biostatistics-basics/M01-data-and-variables/r/START.md)** — در RStudio از File → Open File کد را باز کنید. از Session → Set Working Directory پوشهٔ اجرای نوشته‌شده کنار کد را انتخاب کنید و Source را بزنید. خطای باز نشدن فایل را با دیدن مسیر جاری در getwd() پیگیری کنید.

**[Python](../../phase-00-biostatistics-basics/M01-data-and-variables/python/START.md)** — فایل py را در ویرایشگر باز کنید. در Terminal از پوشهٔ نوشته‌شده کنار کد فرمان را اجرا کنید. در خطای ModuleNotFoundError نام بسته و محیط اجرا را بررسی کنید. اگر فایل پیدا نشد، مسیر پوشهٔ data را نسبت به محل اجرا بسنجید.

| بخش | Excel | SPSS | Prism | R | Python |
|---|---|---|---|---|---|
| L01 | [Excel](excel/L01.md) | [SPSS](spss/L01.md) | [Prism](prism/L01.md) | [R](r/L01.md) | [Python](python/L01.md) |
| L02 | [Excel](excel/L02.md) | [SPSS](spss/L02.md) | [Prism](prism/L02.md) | [R](r/L02.md) | [Python](python/L02.md) |
| L03 | [Excel](excel/L03.md) | [SPSS](spss/L03.md) | [Prism](prism/L03.md) | [R](r/L03.md) | [Python](python/L03.md) |

## در اجرا چه دیدیم؟

در این نوبت کدهای زیر اجرا شدند. خروجی عددی هر برنامه زیر فرمان آن آمده است. عددها را با برچسب و ترتیب همان کد بخوانید. اجرای مستقیم Excel، SPSS و Prism تأیید نشده است.

### [M43_workshop.R](r/M43_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M43_workshop.R` را اجرا کنید.

```text
L1: 1703.124 835.3345 2.045246 36.76563 0.957738 0.9585648 0.9976011 0.9788441
L2: 8.343333 2.022497 4.37924 12.30743 0.956841
L3: 1.063734 2.862202 1.06 3.35
```

### [M43_workshop.py](python/M43_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M43_workshop.py` را اجرا کنید.

```text
L1: 1703.1235072463764 835.3345333333361 2.045246376811589 36.765633333333334 (np.float64(0.9577379587286997), np.float64(0.9585648191753182), np.float64(0.9976011214462314), np.float64(0.9788441105349127))
L2: 8.343333333333334 2.0224966634393193 4.379239872992268 12.307426793674399 0.9568410417151467
L3: 1.0637340867120753 2.862201876094872 1.06 3.349999999999998
```

</div>

## بازسازی شکل کارگاه

اجرای دوبارهٔ اسکریپت‌های R و Python از پوشهٔ ماژول انجام شد. خروجی شکل با `python3 figures/workshop.py` به دست آمد. هیچ نمونه‌گیری تصادفی در رسم انجام نمی‌شود.

~~~text
B-A 4.379239872992268
B-A 8.343333333333334
B-A 12.307426793674399
source rows 24
~~~

## محاسبهٔ دستی با دادهٔ M43_methods.csv

~~~text
python3 python/hand_check.py
left 44.2
right 40
result 4.200000000000003
~~~

## بازسازی فرمول‌ها از سطرهای کارگاه

~~~text
Rscript --vanilla r/agreement_check.R
L1: 1703.124 835.3345 2.045246 36.76563 0.957738 0.9585648 0.9976011 0.9788441
L2: 8.343333 2.022497 4.37924 12.30743 0.956841
L3: 1.063734 2.862202 1.06 3.35
Analysis of Variance Table

Response: value
          Df Sum Sq Mean Sq F value    Pr(>F)
person    23  39172 1703.12  832.72 < 2.2e-16 ***
method     1    835  835.33  408.43 3.852e-16 ***
Residuals 23     47    2.05
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
          n           k      person      method       error    absolute
 24.0000000   2.0000000 850.5391304  34.7203870   2.0452464   0.9585648
consistency
  0.9976011
         a          b        mid difference          r multiplier     margin
 40.000000  44.200000  42.100000   4.200000   0.999504   1.960000   3.964093
   outside
  1.000000
      r_after    bias_after      sd_after         trend
 9.995040e-01 -2.960956e-16  2.022497e+00  6.175051e-02
       a2        b2      rise       run     slope     count   minimum    change
 44.00000  50.24000   6.04000   4.00000   1.51000 276.00000   0.51000  10.63734
    ratio     slope intercept
 0.250000  1.064038  2.836034
    ratio     slope intercept
 1.000000  1.063734  2.862202
    ratio     slope intercept
 4.000000  1.063407  2.890374
~~~
