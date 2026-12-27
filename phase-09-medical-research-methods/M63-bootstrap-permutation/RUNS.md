<div dir="rtl">

# M63 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M63_allocations.csv](data/M63_allocations.csv) | 20 | `sum_a` |
| [M63_boot_means.csv](data/M63_boot_means.csv) | 27 | `bootstrap_mean` |
| [M63_mini.csv](data/M63_mini.csv) | 3 | `id`، `waiting_minutes` |
| [M63_perm_diffs.csv](data/M63_perm_diffs.csv) | 20 | `difference` |
| [M63_permutation.csv](data/M63_permutation.csv) | 6 | `id`، `group`، `score` |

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

### [M63_L1.R](r/M63_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M63_L1.R` را اجرا کنید.

```text
samples    center        SE
27.000000  4.000000  0.942809
```

### [M63_L2.R](r/M63_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M63_L2.R` را اجرا کنید.

```text
observed allocations           p
        4.0        20.0         0.1
```

### [M63_L1.py](python/M63_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M63_L1.py` را اجرا کنید.

```text
27 4.0 0.9428090415820634
```

### [M63_L2.py](python/M63_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M63_L2.py` را اجرا کنید.

```text
4 20 0.1
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M63_allocations.csv 20 rows
 sum_a
     6
~~~

## محاسبهٔ دستی با دادهٔ M63_allocations.csv

~~~text
python3 python/hand_check.py
left 1
right 20
result 0.05
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/enumeration.R
  samples    center        SE
27.000000  4.000000  0.942809

     2 2.6667 3.3333      4 4.6667 5.3333      6
     1      3      6      7      6      3      1
     pop   sample   normal
2.666667 4.000000 1.154701
 2.5% 97.5%
    2     6

 2  4  6
 7 13  7
     omit
0.2962963
   observed allocations           p
        4.0        20.0         0.1

     -4 -2.6667      -2 -1.3333 -0.6667       0  0.6667  1.3333       2  2.6667
      1       1       2       3       2       2       2       3       2       1
      4
      1
 upper strict
  0.05   0.00
           B           se         hits            p         mcse
999.00000000   0.95072911 110.00000000   0.11100000   0.00949158
~~~
