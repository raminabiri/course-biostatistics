<div dir="rtl">

# M09 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M09_individuals.csv](data/M09_individuals.csv) | 11000 | `id`، `population`، `reference`، `test`، `joint_code` |
| [M09_prism_baseline.csv](data/M09_prism_baseline.csv) | 1000 | `baseline` |
| [M09_prism_low.csv](data/M09_prism_low.csv) | 10000 | `low` |
| [M09_screening.csv](data/M09_screening.csv) | 4 | `reference`، `test`، `count` |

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

### [M09_module.R](r/M09_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M09_module.R` را اجرا کنید.

```text
1    2    3    4
  baseline   90   10   90  810
  low        90   10  990 8910
      union.4 sensitivity.1    ppv_base.1     ppv_low.1
   0.19000000    0.90000000    0.50000000    0.08333333
```

### [M09_practice.R](r/M09_practice.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M09_practice.R` را اجرا کنید.

```text
test
reference  negative positive
  negative      810       90
  positive       10       90
L1: P(D or T) = 0.19
L2: P(T|D) = 0.9 P(D|T) = 0.5
L3: baseline n = 1000 prevalence = 0.1 PPV = 0.5
L3: low n = 10000 prevalence = 0.01 PPV = 0.08333333
```

### [M09_module.py](python/M09_module.py)

از پوشهٔ ماژول فرمان `python3 python/M09_module.py` را اجرا کنید.

```text
[90, 10, 90, 810] [90, 10, 990, 8910] (0.18999999999999995, 0.9, 0.5, 0.08333333333333333)
```

### [M09_practice.py](python/M09_practice.py)

از پوشهٔ ماژول فرمان `python3 python/M09_practice.py` را اجرا کنید.

```text
L1: table {('negative', 'negative'): 810, ('negative', 'positive'): 90, ('positive', 'positive'): 90, ('positive', 'negative'): 10} P(D or T) = 0.19
L2: P(T|D) = 0.9 P(D|T) = 0.5
L3: baseline, n=1000, prevalence=10%, PPV=50.0000%
L3: low, n=10000, prevalence=1%, PPV=8.3333%
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M09_individuals.csv 11000 rows
 id population reference     test  joint_code
  1   baseline  negative negative           4
~~~

## محاسبهٔ دستی با دادهٔ M09_individuals.csv

~~~text
python3 python/hand_check.py
left 90
right 180
result 0.5
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/reasoning.R

              1    2    3    4
  baseline   90   10   90  810
  low        90   10  990 8910
      union.4 sensitivity.1    ppv_base.1     ppv_low.1
   0.19000000    0.90000000    0.50000000    0.08333333

               1     2     3     4
  baseline 0.090 0.010 0.090 0.810
  low      0.009 0.001 0.099 0.891
~~~
