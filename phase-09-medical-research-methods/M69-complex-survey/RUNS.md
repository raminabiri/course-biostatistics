<div dir="rtl">

# M69 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M69_L1.csv](data/M69_L1.csv) | 8 | `stratum`، `psu`، `weight`، `y` |

## چگونه از همان داده در پنج برنامه شروع کنیم؟

**[Excel](../../phase-00-biostatistics-basics/M01-data-and-variables/excel/START.md)** — کارپوشهٔ خالی را باز کنید. از Data → From Text/CSV پیش‌نمایش ستون‌ها را ببینید. پیش از Load، نوع شناسه‌های دارای صفر آغازین را Text بگذارید. اگر میانگین با درس نمی‌خواند، با COUNT شمار عددها را بررسی کنید. سلول خالی و صفر اثر یکسان ندارند.

**[SPSS](../../phase-00-biostatistics-basics/M01-data-and-variables/spss/START.md)** — از File → Import Data → CSV نام ستون‌ها را از سطر اول بخوانید. در Variable View نوع عددها و کدهای گمشده را ببینید. پیش از تحلیل تازه، وضعیت Filter، Weight و Split File را بازبینی کنید. شمار موارد معتبر را در Output با گروه مورد بررسی بسنجید.

**[Prism](../../phase-00-biostatistics-basics/M01-data-and-variables/prism/START.md)** — از File → New Project چیدمان معرفی‌شده در راهنمای همان بخش را انتخاب کنید. اگر جدول Column است، عنوان گروه را بالای ستون بگذارید. برای XY ترتیب هر جفت را نگه دارید. اگر جدول شمارهاست، درصدها را جای شمار نگذارید. در Results نام روش و شمار داده‌های واردشده را بخوانید.

**[R](../../phase-00-biostatistics-basics/M01-data-and-variables/r/START.md)** — در RStudio از File → Open File کد را باز کنید. از Session → Set Working Directory پوشهٔ اجرای نوشته‌شده کنار کد را انتخاب کنید و Source را بزنید. خطای باز نشدن فایل را با دیدن مسیر جاری در getwd() پیگیری کنید.

**[Python](../../phase-00-biostatistics-basics/M01-data-and-variables/python/START.md)** — فایل py را در ویرایشگر باز کنید. در Terminal از پوشهٔ نوشته‌شده کنار کد فرمان را اجرا کنید. در خطای ModuleNotFoundError نام بسته و محیط اجرا را بررسی کنید. اگر فایل پیدا نشد، مسیر پوشهٔ data را نسبت به محل اجرا بسنجید.

| بخش | Excel | SPSS | Prism | R | Python |
|---|---|---|---|---|---|
| L01 | [Excel](excel/L01.md) | [SPSS](spss/L01.md) | [Prism](prism/L01.md) | [R](r/L01.md) | [Python](python/L01.md) |

## در اجرا چه دیدیم؟

در این نوبت کدهای زیر اجرا شدند. خروجی عددی هر برنامه زیر فرمان آن آمده است. عددها را با برچسب و ترتیب همان کد بخوانید. اجرای مستقیم Excel، SPSS و Prism تأیید نشده است.

### [M69_L1.R](r/M69_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M69_L1.R` را اجرا کنید.

```text
prevalence           SE DEFF_example  (Intercept)     stratumB
   0.3750000    0.1976424    1.5625000    0.7500000   -0.5000000
```

### [M69_L1.py](python/M69_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M69_L1.py` را اجرا کنید.

```text
0.375 0.19764235376052372 1.5625 -0.5
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M69_L1.csv 8 rows
stratum  psu  weight  y
      A    1       1  1
~~~

## محاسبهٔ دستی با دادهٔ M69_L1.csv

~~~text
python3 python/hand_check.py
left 6
right 16
result 0.375
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/reasoning.R
  prevalence           SE DEFF_example  (Intercept)     stratumB
   0.3750000    0.1976424    1.5625000    0.7500000   -0.5000000
  stratum psu weight y linearized
1       A   1      1 1      0.625
2       A   1      1 1      0.625
3       A   2      1 0     -0.375
4       A   2      1 1      0.625
5       B   1      3 0     -1.125
6       B   1      3 0     -1.125
7       B   2      3 1      1.875
8       B   2      3 0     -1.125
  stratum psu linearized
1       A   1       1.25
2       B   1      -2.25
3       A   2       0.25
4       B   2       0.75
A B
1 9
   raw  total events
   0.5   16.0    6.0
~~~
