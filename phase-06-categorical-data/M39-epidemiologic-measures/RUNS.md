<div dir="rtl">

# M39 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M39_followup.csv](data/M39_followup.csv) | 2 | `group`، `eligible`، `events`، `person_years`، `existing`، `census` |
| [M39_risk.csv](data/M39_risk.csv) | 2 | `group`، `events`، `total` |
| [M39_standard.csv](data/M39_standard.csv) | 4 | `group`، `age_band`، `population`، `events`، `standard_population`، `reference_risk` |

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

### [M39_workshop.R](r/M39_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M39_workshop.R` را اجرا کنید.

```text
L1: -0.1 0.6666667 0.5833333 10
  group incidence     rate prevalence
1     A       0.2 11.42857  0.2000000
2     B       0.3 20.00000  0.2307692
L3: 0.13 0.104 1 0.8
```

### [M39_workshop.py](python/M39_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M39_workshop.py` را اجرا کنید.

```text
L1: -0.1 0.6666666666666666 0.5833333333333334 10
L2: A 0.2 11.428571428571429 0.2
L2: B 0.3 20.0 0.23076923076923078
L3: A 0.13 30.0 1.0
L3: B 0.104 40.0 0.8
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M39_followup.csv 2 rows
group  eligible  events  person_years  existing  census
    A       100      20           175        25     125
~~~

## محاسبهٔ دستی با دادهٔ M39_followup.csv

~~~text
python3 python/hand_check.py
left 20
right 175
result 0.11428571428571428
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/measure_check.R
L1: -0.1 0.6666667 0.5833333 10
  group incidence     rate prevalence
1     A       0.2 11.42857  0.2000000
2     B       0.3 20.00000  0.2307692
L3: 0.13 0.104 1 0.8
  group events total none   r      odds
1     A     20   100   80 0.2 0.2500000
2     B     30   100   70 0.3 0.4285714
           rd        points            rr relative_drop            OR
   -0.1000000   -10.0000000     0.6666667    33.3333333     0.5833333
    odds_drop           arr           NNT    reverse_rr    reverse_or
   41.6666667     0.1000000    10.0000000     1.5000000     1.7142857
  group mean_time  per_year prevalence_pct
1     A      1.75 0.1142857       20.00000
2     B      1.50 0.2000000       23.07692
rate_ratio risk_ratio
 0.5714286  0.6666667
  group age_band population events standard_population reference_risk   w risk
1     A    young        100      5                 600           0.05 0.6 0.05
2     A    older        100     25                 400           0.25 0.4 0.25
  std expected
1  30        5
2 100       25
             total           observed              older              crude
            200.00              30.00               0.50               0.15
          standard standardized_count             direct           expected
           1000.00             130.00               0.13              30.00
             ratio
              1.00
  group age_band population events standard_population reference_risk   w risk
3     B    young         50      2                 600           0.05 0.6 0.04
4     B    older        150     30                 400           0.25 0.4 0.20
  std expected
3  24      2.5
4  80     37.5
             total           observed              older              crude
           200.000             32.000              0.750              0.160
          standard standardized_count             direct           expected
          1000.000            104.000              0.104             40.000
             ratio
             0.800
 crude_diff direct_diff
     -0.010       0.026
~~~

~~~text
python3 figures/standard.py
A 0.05 0.25 0.15 0.13
B 0.04 0.2 0.16 0.104
~~~
