<div dir="rtl">

# M32 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [blocked_wide.csv](data/blocked_wide.csv) | 8 | `block_id`، `t1`، `t2`، `t3` |
| [independent.csv](data/independent.csv) | 18 | `group_id`، `value` |
| [practice.csv](data/practice.csv) | 42 | `design`، `block`، `group`، `value` |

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

### [M32_workshop.R](r/M32_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M32_workshop.R` را اجرا کنید.

```text
L1: 4.526316 0.1040215
Dunn Holm: 0.3887318 0.1048652 0.4173042 Conover Holm: 0.3503245 0.1060572 0.3877984
L2: 81 0.01452451
L3: 6.25 0.04393693 0.390625 5.280702 0.01954897
L3 Nemenyi: 0.4237284 0.0332418 0.4237284 blocked Conover Holm: 0.3127483 0.02889845 0.3127483
Friedman exact: 78786 / 1679616 = 0.04690715
```

### [M32_workshop.py](python/M32_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M32_workshop.py` را اجرا کنید.

```text
L1: 4.526315789473678 0.10402147666803796 Dunn Holm: [0.38873182 0.10486522 0.41730417] Conover Holm: [0.3503245  0.1060572  0.38779844]
L2: 81.0 0.014524511080970285
L3: 6.25 0.04393693362340742 0.390625 5.280701754385965 0.01954897493193
L3 Nemenyi: [0.42372843 0.0332418  0.42372843] blocked Conover Holm: [0.31274835 0.02889845 0.31274835]
Friedman exact: 78786 / 1679616 = 0.04690715020576132
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
blocked_wide.csv 8 rows
 block_id  t1  t2  t3
        1  10  11  13
~~~

## محاسبهٔ دستی با دادهٔ blocked_wide.csv

~~~text
python3 python/hand_check.py
left 13
right 10
result 3
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/rank_checks.R
L1: 4.526316 0.1040215
Dunn Holm: 0.3887318 0.1048652 0.4173042 Conover Holm: 0.3503245 0.1060572 0.3877984
L2: 81 0.01452451
L3: 6.25 0.04393693 0.390625 5.280702 0.01954897
L3 Nemenyi: 0.4237284 0.0332418 0.4237284 blocked Conover Holm: 0.3127483 0.02889845 0.3127483
Friedman exact: 78786 / 1679616 = 0.04690715
   group_id value ranks
1         1     9     1
2         1    11     3
3         1    13     5
4         1    15     7
5         1    17     9
6         1    19    11
7         2    10     2
8         2    14     6
9         2    18    10
10        2    20    12
11        2    22    14
12        2    24    16
13        3    12     4
14        3    16     8
15        3    21    13
16        3    23    15
17        3    26    17
18        3    28    18
     n means
[1,] 6   6.0
[2,] 6  10.0
[3,] 6  12.5
totalvar  between   within
    28.5    129.0    355.5
              pdunn      pcon
[1,] 1 2 0.19436591 0.1751622
[2,] 1 3 0.03495507 0.0353524
[3,] 2 3 0.41730417 0.3877984
[1] 27 30 24
        mu          v          z    maximum
 54.000000 153.000000   2.182821 108.000000
     group
block 1 2 3
    1 1 2 3
    2 1 3 2
    3 2 1 3
    4 1 2 3
    5 1 2 3
    6 2 3 1
    7 1 2 3
    8 2 1 3
  ranges weight  1  2  3
1      3      3 -3  0  3
2      4      6 -6  6  0
3      7      8  0 -8  8
4      4      6 -6  0  6
5      3      3 -3  0  3
6      2      1  0  1 -1
7      4      6 -6  0  6
8      3      3  0 -3  3
 1  2  3
11 16 21
~~~
