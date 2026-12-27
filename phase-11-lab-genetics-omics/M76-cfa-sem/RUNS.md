<div dir="rtl">

# M76 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M76_L1.csv](data/M76_L1.csv) | 3 | `i`، `j`، `loading_i`، `loading_j`، `observed` |
| [M76_L2.csv](data/M76_L2.csv) | 6 | `item`، `f1`، `f2`، `f3`، `a1`، `a2`، `a3` |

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

## در اجرا چه دیدیم؟

در این نوبت کدهای زیر اجرا شدند. خروجی عددی هر برنامه زیر فرمان آن آمده است. عددها را با برچسب و ترتیب همان کد بخوانید. اجرای مستقیم Excel، SPSS و Prism تأیید نشده است.

### [M76_L1.R](r/M76_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M76_L1.R` را اجرا کنید.

```text
pred   res
1 0.56  0.04
2 0.48  0.00
3 0.42 -0.02
```

### [M76_L2.R](r/M76_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M76_L2.R` را اجرا کنید.

```text
$f
[1] 0.8 0.7 0.6

$a
[1] 0.70 0.65 0.60

$phi
[1] 0.35

lavaan NOTE:
   The sample_cov argument appears to be a correlation matrix (all variances
   are 1), but the correlation= argument was not specified. If the intention
   is to analyze a correlation matrix, use correlation = TRUE. To analyze it
   as a covariance matrix (and to remove this note), set correlation = FALSE
   explicitly.
         fatigu actvty
fatigue    1.00
activity   0.35   1.00
```

### [M76_L1.py](python/M76_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M76_L1.py` را اجرا کنید.

```text
[0.5599999999999999, 0.48, 0.42] [0.040000000000000036, 0.0, -0.019999999999999962]
```

### [M76_L2.py](python/M76_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M76_L2.py` را اجرا کنید.

```text
(0.8, 0.7000000000000001, 0.6) (0.7, 0.65, 0.6) 0.35
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M76_L1.csv 3 rows
 i  j  loading_i  loading_j  observed
 1  2        0.8        0.7       0.6
~~~

## محاسبهٔ دستی با دادهٔ M76_L1.csv

~~~text
python3 python/hand_check.py
left 0.8
right 0.7
result 0.5599999999999999
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/factor_check.R
  pred   res
1 0.56  0.04
2 0.48  0.00
3 0.42 -0.02
  i j loading_i loading_j observed
1 1 2       0.8       0.7     0.60
2 1 3       0.8       0.6     0.48
3 2 3       0.7       0.6     0.40
unique_first       path_a       path_b     indirect
        0.36         0.50        -0.40        -0.20
$f
[1] 0.8 0.7 0.6

$a
[1] 0.70 0.65 0.60

$phi
[1] 0.35

         fatigu actvty
fatigue    1.00
activity   0.35   1.00
      f1      f2     f3     a1      a2    a3
f1 1.000 0.56000 0.4800 0.1960 0.18200 0.168
f2 0.560 1.00000 0.4200 0.1715 0.15925 0.147
f3 0.480 0.42000 1.0000 0.1470 0.13650 0.126
a1 0.196 0.17150 0.1470 1.0000 0.45500 0.420
a2 0.182 0.15925 0.1365 0.4550 1.00000 0.390
a3 0.168 0.14700 0.1260 0.4200 0.39000 1.000
     a1   a2   a3
f1 0.35 0.35 0.35
f2 0.35 0.35 0.35
f3 0.35 0.35 0.35
[1] 0.3600 0.5100 0.6400 0.5100 0.5775 0.6400
[1] ‘0.7.4’
[1] TRUE
  npar     df  chisq   srmr    cfi    tli  rmsea
13.000  8.000  0.000  0.000  1.000  1.064  0.000
   fatigu actvty
f1    0.8   0.00
f2    0.7   0.00
f3    0.6   0.00
a1    0.0   0.70
a2    0.0   0.65
a3    0.0   0.60
        nobs      entries max_residual
2.000000e+02 2.100000e+01 2.444922e-08
~~~
