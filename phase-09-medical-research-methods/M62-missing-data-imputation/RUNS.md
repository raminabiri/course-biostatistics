<div dir="rtl">

# M62 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M62_missing.csv](data/M62_missing.csv) | 12 | `id`، `group`، `y` |
| [M62_pool.csv](data/M62_pool.csv) | 3 | `imputation`، `estimate`، `within_variance` |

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

### [M62_L1.R](r/M62_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M62_L1.R` را اجرا کنید.

```text
group FALSE TRUE
    A     5    1
    B     2    4
complete weighted
14.85714 17.00000
```

### [M62_L2.R](r/M62_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M62_L2.R` را اجرا کنید.

```text
estimate    within   between     total        SE        df
17.000000  4.000000  1.000000  5.333333  2.309401 32.000000
```

### [M62_L3.R](r/M62_L3.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M62_L3.R` را اجرا کنید.

```text
delta overall
1   0.0    17.0
2  -3.0    16.0
3  -6.0    15.0
4  -4.5    15.5
```

### [M62_L1.py](python/M62_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M62_L1.py` را اجرا کنید.

```text
Counter({'B': 4, 'A': 1}) 14.857142857142858 17.0
```

### [M62_L2.py](python/M62_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M62_L2.py` را اجرا کنید.

```text
17.0 4.0 1.0 5.333333333333333 2.309401076758503 32.0
```

### [M62_L3.py](python/M62_L3.py)

از پوشهٔ ماژول فرمان `python3 python/M62_L3.py` را اجرا کنید.

```text
0 17.0
-3 16.0
-6 15.0
-4.5 15.5
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M62_missing.csv 12 rows
 id group    y
  1     A 10.0
~~~

## محاسبهٔ دستی با دادهٔ M62_missing.csv

~~~text
python3 python/hand_check.py
left 5
right 12
result 0.4166666666666667
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/sensitivity.R

group FALSE TRUE
    A     5    1
    B     2    4
complete weighted
14.85714 17.00000
   id group  y        pr weight
1   1     A 10 0.8333333    1.2
2   2     A 11 0.8333333    1.2
3   3     A 12 0.8333333    1.2
4   4     A 13 0.8333333    1.2
5   5     A 14 0.8333333    1.2
6   6     A NA 0.8333333    0.0
7   7     B 20 0.3333333    3.0
8   8     B 24 0.3333333    3.0
9   9     B NA 0.3333333    0.0
10 10     B NA 0.3333333    0.0
11 11     B NA 0.3333333    0.0
12 12     B NA 0.3333333    0.0
[1] 17
 estimate    within   between     total        SE        df
17.000000  4.000000  1.000000  5.333333  2.309401 32.000000
[1] 12.2959 21.7041
  delta overall
1   0.0    17.0
2  -3.0    16.0
3  -6.0    15.0
4  -4.5    15.5
(Intercept)      groupB
         12          10
   sigma       df
1.897367 5.000000
           [,1]     [,2]     [,3]
 [1,] 10.000000 10.00000 10.00000
 [2,] 11.000000 11.00000 11.00000
 [3,] 12.000000 12.00000 12.00000
 [4,] 13.000000 13.00000 13.00000
 [5,] 14.000000 14.00000 14.00000
 [6,]  8.838887 10.63239 13.81120
 [7,] 20.000000 20.00000 20.00000
 [8,] 24.000000 24.00000 24.00000
 [9,] 18.967846 22.59260 23.38684
[10,] 20.353586 19.31161 25.50577
[11,] 19.549913 19.91910 24.97184
[12,] 19.984364 22.20467 20.03727
[1] 500
     delta estimate   within   between       se
[1,]   0.0  17.0452 2.751689 0.6014394 1.831483
[2,]  -3.0  16.0452 2.007737 0.6014394 1.615667
[3,]  -6.0  15.0452 1.627422 0.6014394 1.493340
[4,]  -4.5  15.5452 1.772125 0.6014394 1.541028
~~~
