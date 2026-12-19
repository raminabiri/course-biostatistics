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

**[Excel](../../phase-00-foundations/M01-data-and-variables/excel/START.md)** — کارپوشهٔ خالی را باز کنید. از Data → From Text/CSV پیش‌نمایش ستون‌ها را ببینید. پیش از Load، نوع شناسه‌های دارای صفر آغازین را Text بگذارید. اگر میانگین با درس نمی‌خواند، با COUNT شمار عددها را بررسی کنید. سلول خالی و صفر اثر یکسان ندارند.

**[SPSS](../../phase-00-foundations/M01-data-and-variables/spss/START.md)** — از File → Import Data → CSV نام ستون‌ها را از سطر اول بخوانید. در Variable View نوع عددها و کدهای گمشده را ببینید. پیش از تحلیل تازه، وضعیت Filter، Weight و Split File را بازبینی کنید. شمار موارد معتبر را در Output با گروه مورد بررسی بسنجید.

**[Prism](../../phase-00-foundations/M01-data-and-variables/prism/START.md)** — از File → New Project چیدمان معرفی‌شده در راهنمای همان بخش را انتخاب کنید. اگر جدول Column است، عنوان گروه را بالای ستون بگذارید. برای XY ترتیب هر جفت را نگه دارید. اگر جدول شمارهاست، درصدها را جای شمار نگذارید. در Results نام روش و شمار داده‌های واردشده را بخوانید.

**[R](../../phase-00-foundations/M01-data-and-variables/r/START.md)** — در RStudio از File → Open File کد را باز کنید. از Session → Set Working Directory پوشهٔ اجرای نوشته‌شده کنار کد را انتخاب کنید و Source را بزنید. خطای باز نشدن فایل را با دیدن مسیر جاری در getwd() پیگیری کنید.

**[Python](../../phase-00-foundations/M01-data-and-variables/python/START.md)** — فایل py را در ویرایشگر باز کنید. در Terminal از پوشهٔ نوشته‌شده کنار کد فرمان را اجرا کنید. در خطای ModuleNotFoundError نام بسته و محیط اجرا را بررسی کنید. اگر فایل پیدا نشد، مسیر پوشهٔ data را نسبت به محل اجرا بسنجید.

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
