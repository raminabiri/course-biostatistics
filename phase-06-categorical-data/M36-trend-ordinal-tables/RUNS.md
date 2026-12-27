<div dir="rtl">

# M36 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M36_practice.csv](data/M36_practice.csv) | 120 | `id`، `dose`، `response`، `total_response` |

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

### [M36_workshop.R](r/M36_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M36_workshop.R` را اجرا کنید.

```text
L1: 3.174902 0.0007494367 0.001498873
L2: 0.3507073 14.63648 0.0001303665
L3: 2356 876 0.4579208
```

### [M36_workshop.py](python/M36_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M36_workshop.py` را اجرا کنید.

```text
L1: 3.1749015732775088 0.000749436668575838 0.001498873337151676
L2: 0.35070732359355905 14.636479591836723 0.00013036648785602265
L3: 2356 876 0.45792079207920794
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M36_practice.csv 120 rows
 id  dose  response  total_response
  1     0         0               0
~~~

## محاسبهٔ دستی با دادهٔ M36_practice.csv

~~~text
python3 python/hand_check.py
left 24
right 40
result 0.6
~~~

## بازسازی فرمول‌ها از سطرهای کارگاه

~~~text
Rscript --vanilla r/ordinal_check.R
    response
dose  0  1  2
   0 22  8 10
   1 14 10 16
   2  6 10 24
          n      events           p    weighted         num         den
120.0000000  50.0000000   0.4166667  80.0000000  14.0000000   4.4095855
          z
  3.1749016

	Chi-squared Test for Trend in Proportions

data:  a out of b ,
 using scores: 0 1 2
X-squared = 10.08, df = 1, p-value = 0.001499

                                                  r    statistic            p
0.000000e+00 1.000000e+00 2.000000e+00 3.507073e-01 1.463648e+01 1.303665e-04
       total        agree     disagree         ties       usable        gamma
7140.0000000 2356.0000000  876.0000000 3908.0000000 3232.0000000    0.4579208
                                                  r    statistic            p
0.000000e+00 1.000000e+00 5.000000e+00 3.358058e-01 1.341910e+01 2.490757e-04
       total        agree     disagree         ties       usable        gamma
7140.0000000 2356.0000000  876.0000000 3908.0000000 3232.0000000    0.4579208
~~~
