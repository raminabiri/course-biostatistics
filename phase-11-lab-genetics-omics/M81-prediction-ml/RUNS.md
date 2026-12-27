<div dir="rtl">

# M81 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M81_L1.csv](data/M81_L1.csv) | 4 | `id`، `p`، `y` |
| [M81_L2.csv](data/M81_L2.csv) | 120 | `id`، `center`، `age`، `visits`، `event` |
| [M81_reference_predictions.csv](data/M81_reference_predictions.csv) | 60 | `id`، `event`، `predicted` |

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

### [M81_L1.R](r/M81_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M81_L1.R` را اجرا کنید.

```text
Brier   AUC
0.325 0.750
  I(p >= 0.5)    p   y
1       FALSE 0.15 0.5
2        TRUE 0.85 0.5
```

### [M81_L2.R](r/M81_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M81_L2.R` را اجرا کنید.

```text
train_rate      test_rate      predicted baseline_brier    model_brier
     0.2833333      0.4500000      0.2833333      0.2752778      0.2476454
```

### [M81_L1.py](python/M81_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M81_L1.py` را اجرا کنید.

```text
0.32500000000000007 0.75
2 0.15000000000000002 0.5
2 0.8500000000000001 0.5
```

### [M81_L2.py](python/M81_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M81_L2.py` را اجرا کنید.

```text
0.2833333333333333 0.45 0.28333333330802246 0.2752777777777778 0.24764537149631824
```

[احتمال‌های R](predictions_R.csv) · [احتمال‌های Python](predictions_Python.csv) · [مرجع](data/M81_reference_predictions.csv)

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M81_L1.csv 4 rows
 id   p  y
  1 0.1  0
~~~

## محاسبهٔ دستی با دادهٔ M81_L1.csv

~~~text
python3 python/hand_check.py
left 0.1
right 0
result 0.1
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/validation.R
  id   p y loss soft
1  1 0.1 0 0.01 0.30
2  2 0.2 1 0.64 0.35
3  3 0.8 0 0.64 0.65
4  4 0.9 1 0.01 0.70
          auc   brier expected observed
original 0.75 0.32500        2        2
soft     0.75 0.25625        2        2
constant 0.50 0.25000        2        2
cut  tp  fp  fn  tn
0.2 2.0 1.0 0.0 1.0
cut  tp  fp  fn  tn
0.5 1.0 1.0 1.0 1.0
cut  tp  fp  fn  tn
0.9 1.0 0.0 1.0 2.0
(Intercept)         age      visits
-7.06435239  0.08294326  0.30941633
    id center age visits event         lp         p
61 B01      B  58      1     0 -1.9442270 0.1251842
62 B02      B  71      2     0 -0.5565483 0.3643465
63 B03      B  49      3     0 -2.0718837 0.1118598
               auc     brier expected observed
reference 0.500000 0.2752778       17       27
model     0.694725 0.2476454       17       27
             Estimate Std. Error  z value    Pr(>|z|)
(Intercept) 0.8775128  0.2866903 3.060839 0.002207177
             Estimate Std. Error  z value    Pr(>|z|)
(Intercept) 0.6559617  0.4244030 1.545610 0.122198701
lp          0.7889933  0.3042738 2.593037 0.009513243
      delta          se
-0.02763241  0.02204703
             2.5%      97.5%
delta -0.07008265 0.01449275
auc    0.55997879 0.82014671
~~~
