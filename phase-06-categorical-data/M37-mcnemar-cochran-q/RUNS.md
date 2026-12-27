<div dir="rtl">

# M37 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M37_repeated.csv](data/M37_repeated.csv) | 50 | `id`، `t0`، `t1`، `t2` |
| [M37_transition.csv](data/M37_transition.csv) | 80 | `id`، `before`، `after` |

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

### [M37_workshop.R](r/M37_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M37_workshop.R` را اجرا کنید.

```text
L1: 9 6 0.6072388
L2: 3.266667 0.352309 1.064516 0.5872774
L3: 23 29 32 4.666667 0.09697197
```

### [M37_workshop.py](python/M37_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M37_workshop.py` را اجرا کنید.

```text
L1: 9 6 0.6072387695312499
L2: 3.2666666666666666 0.3523090346268974 1.064516129032258 0.5872773611592584
L3: [23 29 32] 4.666666666666667 0.09697196786440507
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M37_repeated.csv 50 rows
 id  t0  t1  t2
  1   0   0   0
~~~

## محاسبهٔ دستی با دادهٔ M37_repeated.csv

~~~text
python3 python/hand_check.py
left 11
right 5
result 6
~~~

## بازسازی گذارها

~~~text
Rscript --vanilla r/transition_check.R
L1: 9 6 0.6072388
L2: 3.266667 0.352309 1.064516 0.5872774
L3: 23 29 32 4.666667 0.09697197
      after
before  0  1  2 Sum
   0   16  7  1  24
   1    3 18  8  29
   2    2  4 21  27
   Sum 21 29 30  80

        FALSE TRUE
  FALSE    44    9
  TRUE      6   21
    before      after     change discordant       tail     approx  corrected
 0.3375000  0.3750000  0.0375000 15.0000000  0.3036194  0.6000000  0.2666667
[1] 1.6000000 0.3333333 1.3333333
      after
before   0   1   2
     0  13 -10  -3
     1 -10  22 -12
     2  -3 -12  15
0 1
3 0
        0         1
0.3548387 0.1612903
r
 0  1  2  3
 9 12 15 14

000 001 010 011 100 101 110 111
  9   7   3   8   2   3   4  14
     total     center        num        den          Q         df
 84.000000  28.000000 252.000000  54.000000   4.666667   2.000000
  t0   t1   t2
0.46 0.58 0.64
               up  down    Q2
 1.00  2.00 11.00  5.00  2.25
                           up      down        Q2
 1.000000  3.000000 15.000000  6.000000  3.857143
                              up       down         Q2
 2.0000000  3.0000000 10.0000000  7.0000000  0.5294118
~~~
