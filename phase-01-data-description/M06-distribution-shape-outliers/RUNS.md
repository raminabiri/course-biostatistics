<div dir="rtl">

# M06 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M06_icu.csv](data/M06_icu.csv) | 60 | `id`، `age`، `sodium`، `lactate`، `los`، `plt` |
| [M06_module.csv](data/M06_module.csv) | 9 | `wait` |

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
| L04 | [Excel](excel/L04.md) | [SPSS](spss/L04.md) | [Prism](prism/L04.md) | [R](r/L04.md) | [Python](python/L04.md) |

## در اجرا چه دیدیم؟

در این نوبت کدهای زیر اجرا شدند. خروجی عددی هر برنامه زیر فرمان آن آمده است. عددها را با برچسب و ترتیب همان کد بخوانید. اجرای مستقیم Excel، SPSS و Prism تأیید نشده است.

### [M06_module.R](r/M06_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M06_module.R` را اجرا کنید.

```text
q1    median        q3       IQR     lower     upper  log_diff
 3.000000  5.000000  7.000000  4.000000 -3.000000 13.000000  2.321928
```

### [M06_solutions.R](r/M06_solutions.R)

از پوشهٔ r فرمان `Rscript --vanilla M06_solutions.R` را اجرا کنید.

```text
min   25%   50%   75%   max
0.500 1.025 1.600 2.700 6.500
  min   25%   50%   75%   max
0.500 1.075 1.600 2.700 6.500
min 25% 50% 75% max
124 136 139 142 168
       age sodium lactate   los
skew -0.02   2.11    1.43  3.04
kurt -0.32  12.06    2.10 10.98
  lower   upper
-1.4875  5.2125
[1] 5.5 6.5
lower upper
   -3    13
[1] 17 17 20 23 28 41
[1]  5.20 -2.72
[1] 1
[1] -3.57
  mean median  trim5
  6.55   4.00   5.52
 mean trim5
 2.00  1.88
skew_log mean_log   sd_log
  0.1603   0.2231   0.2610
geo_mean   geo_sd
    1.67     1.82
[1] 0.92 3.05
             n   mean   sd  skew
all         60 139.13 5.56  2.11
without_168 59 138.64 4.10 -0.53
```

### [M06_module.py](python/M06_module.py)

از پوشهٔ ماژول فرمان `python3 python/M06_module.py` را اجرا کنید.

```text
3.0 5.0 7.0 4.0 -3.0 13.0 [40] 2.321928094887362
```

### [M06_solutions.py](python/M06_solutions.py)

از پوشهٔ python فرمان `python3 M06_solutions.py` را اجرا کنید.

```text
lactate weibull (SPSS/Prism): [0.5   1.025 1.6   2.7   6.5  ]
lactate linear  (default)   : [0.5   1.075 1.6   2.7   6.5  ]
sodium weibull: [124. 136. 139. 142. 168.]
       age  sodium  lactate    los
skew -0.02    2.11     1.43   3.04
kurt -0.32   12.06     2.10  10.98
scipy default (g1): 1.393  bias=False (G1): 1.429
lactate fences -1.49 5.21 [5.5, 6.5]
los fences -3.0 13.0 [17, 17, 20, 23, 28, 41]
z168 5.2 z124 -2.72 n|z|>3 1
z124 without 168: -3.57
los mean 6.55 median 4.0 trim5 5.52
lactate trim5 1.88
skew log 0.16 mean log 0.2231 sd log 0.261
geo mean 1.67 geo sd 1.82 range 0.92 3.05
all 60 139.13 5.56 2.11
without_168 59 138.64 4.1 -0.53
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M06_icu.csv 60 rows
 id  age  sodium  lactate  los  plt
  1   48     145      3.5    6  256
~~~

## محاسبهٔ دستی با دادهٔ M06_icu.csv

~~~text
python3 python/hand_check.py
left 7.0
right 3.0
result 4.0
~~~
