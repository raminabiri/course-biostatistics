<div dir="rtl">

# M70 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M70_L1.csv](data/M70_L1.csv) | 12 | `month`، `post`، `since`، `wait` |
| [M70_L2.csv](data/M70_L2.csv) | 12 | `quarter`، `requests` |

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

### [M70_L1.R](r/M70_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M70_L1.R` را اجرا کنید.

```text
(Intercept)       month        post       since
         20           1          -5          -2
 1
19
```

### [M70_L2.R](r/M70_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M70_L2.R` را اجرا کنید.

```text
base trend
    4     0
[1] 15.71429 16.42857 17.14286 17.85714
```

### [M70_L1.py](python/M70_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M70_L1.py` را اجرا کنید.

```text
1.0 -5.0 -2.0 -11.0
```

### [M70_L2.py](python/M70_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M70_L2.py` را اجرا کنید.

```text
4 0 [15.714285714285714, 16.428571428571427, 17.142857142857142, 17.857142857142858]
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M70_L1.csv 12 rows
 month  post  since  wait
     1     0      0    21
~~~

## محاسبهٔ دستی با دادهٔ M70_L1.csv

~~~text
python3 python/hand_check.py
left 22
right 26
result -4
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/origins.R
(Intercept)       month        post       since
         20           1          -5          -2
 1
19
   month post since wait old           gap
1      1    0     0   21  21 -1.421085e-14
2      2    0     0   22  22 -1.065814e-14
3      3    0     0   23  23 -1.065814e-14
4      4    0     0   24  24 -7.105427e-15
5      5    0     0   25  25 -3.552714e-15
6      6    0     0   26  26  0.000000e+00
7      7    1     0   22  27 -5.000000e+00
8      8    1     1   21  28 -7.000000e+00
9      9    1     2   20  29 -9.000000e+00
10    10    1     3   19  30 -1.100000e+01
11    11    1     4   18  31 -1.300000e+01
12    12    1     5   17  32 -1.500000e+01
  raw   pre  post   avg
 -4.0  23.5  19.5 -10.0
 (Intercept) I(month - 7)         post        since
          27            1           -5           -2
    (Intercept)           month            post I(since + post)
             20               1              -3              -2
 base trend
    4     0
[1] 15.71429 16.42857 17.14286 17.85714
     test baseline trend forecast
[1,]   18       14    18 15.71429
[2,]   21       17    21 16.42857
[3,]   20       16    20 17.14286
[4,]   19       15    19 17.85714
    drift       mae      rmse
0.7142857 2.7142857 2.9829447
     origin last season trend    drift actual
[1,]      8   15     14    18 15.71429     18
[2,]      9   18     17    21 19.00000     21
[3,]     10   21     16    20 22.22222     20
[4,]     11   20     15    19 21.00000     19
    last   season    trend    drift
2.000000 4.000000 0.000000 2.126984
~~~
