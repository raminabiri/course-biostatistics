<div dir="rtl">

# M30 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [extended.csv](data/extended.csv) | 72 | `design`، `id`، `before`، `after` |
| [practice.csv](data/practice.csv) | 20 | `design`، `id`، `before`، `after` |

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

### [M30_workshop.R](r/M30_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M30_workshop.R` را اجرا کنید.

```text
data/practice.csv
L1: positive, negative, zero, left p, two-sided p: 3 5 0 0.3632813 0.7265625
L2: W+, two-sided p, exact: 8 0.1953125 TRUE
L3:     runs         p
8.0000000 0.7835498
data/extended.csv
L1: positive, negative, zero, left p, two-sided p: 8 14 2 0.1431394 0.2862787
L2: W+, two-sided p, exact: 84 0.1661928 FALSE
L3:        runs            p
14.000000000  0.001926775
```

### [M30_workshop.py](python/M30_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M30_workshop.py` را اجرا کنید.

```text
practice.csv
L1: positive, negative, zero, left p, two-sided p: 3 5 0 0.36328125 0.7265625
L2: W+, smaller rank sum, two-sided p, method: 8.0 8.0 0.1953125 exact
L3: (8, 0.7835497835497836)
extended.csv
L1: positive, negative, zero, left p, two-sided p: 8 14 2 0.14313936233520508 0.28627872467041016
L2: W+, smaller rank sum, two-sided p, method: 84.0 84.0 0.1661928277730217 asymptotic
L3: (14, 0.001926775076393118)
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
extended.csv 72 rows
design  id  before  after
paired   1      49   44.0
~~~

## محاسبهٔ دستی با دادهٔ extended.csv

~~~text
python3 python/hand_check.py
left 52.0
right 52
result 0.0
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/signs.R
data/practice.csv
L1: positive, negative, zero, left p, two-sided p: 3 5 0 0.3632813 0.7265625
L2: W+, two-sided p, exact: 8 0.1953125 TRUE
L3:     runs         p
8.0000000 0.7835498
data/extended.csv
L1: positive, negative, zero, left p, two-sided p: 8 14 2 0.1431394 0.2862787
L2: W+, two-sided p, exact: 84 0.1661928 FALSE
L3:        runs            p
14.000000000  0.001926775
  design id before after delta r positive
1 paired  1     51    44    -7 7        0
2 paired  2     52    55     3 3        3
3 paired  3     53    51    -2 2        0
4 paired  4     54    55     1 1        1
5 paired  5     55    50    -5 5        0
6 paired  6     56    50    -6 6        0
7 paired  7     57    61     4 4        4
8 paired  8     58    50    -8 8        0
  median marginal
    -3.5     -4.0
[1] 0.08523341 0.75513678
attr(,"conf.level")
[1] 0.95

 0  1  2  3  4  5  6  7  8
 1  8 28 56 70 56 28  8  1
  wminus   expect variance    lower    upper
      28       18       51       25       25
 count pseudo
 36.00  -2.25
Run Length Encoding
  lengths: int [1:8] 2 2 1 2 2 1 1 1
  values : int [1:8] 1 0 1 0 1 0 1 0
allr
  2   3   4   5   6   7   8   9  10  11  12
  2  10  50 100 200 200 200 100  50  10   2
   average        var      upper     sorted
  7.000000   2.727273 362.000000   2.000000
~~~
