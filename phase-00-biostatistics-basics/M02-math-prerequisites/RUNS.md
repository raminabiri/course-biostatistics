<div dir="rtl">

# M02 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M02_clinic.csv](data/M02_clinic.csv) | 24 | `id`، `sex`، `age`، `weight_kg`، `height_cm`، `sbp_0`، `sbp_12`، `glucose_mgdl`، `tg_mgdl` |
| [M02_genes.csv](data/M02_genes.csv) | 12 | `gene`، `control`، `treated` |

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
| L04 | [Excel](excel/L04.md) | [SPSS](spss/L04.md) | [Prism](prism/L04.md) | [R](r/L04.md) | [Python](python/L04.md) |
| L05 | [Excel](excel/L05.md) | [SPSS](spss/L05.md) | [Prism](prism/L05.md) | [R](r/L05.md) | [Python](python/L05.md) |

## در اجرا چه دیدیم؟

در این نوبت کدهای زیر اجرا شدند. خروجی عددی هر برنامه زیر فرمان آن آمده است. عددها را با برچسب و ترتیب همان کد بخوانید. اجرای مستقیم Excel، SPSS و Prism تأیید نشده است.

### [M02_module.R](r/M02_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M02_module.R` را اجرا کنید.

```text
absolute_points  relative_percent incidence_per_100              mean
          4.00000          33.33333           5.00000           6.00000
   sum_of_squares     square_of_sum        second_row      first_column
        134.00000         324.00000         300.00000          21.00000
     final_linear final_exponential         log_ratio
         20.00000          10.00000          -3.00000
```

### [M02_solutions.R](r/M02_solutions.R)

از پوشهٔ r فرمان `Rscript --vanilla M02_solutions.R` را اجرا کنید.

```text
[1] 26.6 29.7 29.9 22.0 34.2 33.7
[1] 29.44
[1] 10
[1] -14.96
[1] -10.01
[1] 17
[1] 151.42
[1] 8.41
[1] 207.71
[1] 208.5
[1] 2.2717
[1] 186.93
[1] 186.93
[1] 24
[1] 1401
[1] 58.375
[1] 84759
[1] 2975.625
[1] 0
     gene control treated   fc log2fc
1     IL6   229.5  1939.0 8.45   3.08
2     TNF   223.9  1115.9 4.98   2.32
3   CXCL8   110.6   481.9 4.36   2.12
4    IL1B   145.9   394.8 2.71   1.44
5    CCL2   257.3   576.5 2.24   1.16
6   SOCS3   199.5   328.9 1.65   0.72
7   GAPDH   653.3   645.7 0.99  -0.02
8    ACTB   115.4   101.5 0.88  -0.19
9     MYC  1424.3  1048.2 0.74  -0.44
10    FOS   128.6    61.3 0.48  -1.07
11  HMOX1    93.3   272.4 2.92   1.55
12 NFKBIA   142.7   258.6 1.81   0.86
[1] 7
[1] 6
[1] 1
    t   conc
1   0 100.00
2   2  70.71
3   4  50.00
4   6  35.36
5   8  25.00
6  10  17.68
7  12  12.50
8  14   8.84
9  16   6.25
10 18   4.42
11 20   3.12
12 22   2.21
13 24   1.56
[1] 14
[1] 13.29
```

### [M02_module.py](python/M02_module.py)

از پوشهٔ ماژول فرمان `python3 python/M02_module.py` را اجرا کنید.

```text
{'absolute_points': 3.9999999999999996, 'relative_percent': 33.33333333333333, 'incidence_per_100': 5.0, 'mean': 6, 'sum_of_squares': 134, 'square_of_sum': 324, 'second_row': 300, 'first_column': 21, 'final_linear': 20, 'final_exponential': 10.0, 'log_ratio': -3.0}
```

### [M02_solutions.py](python/M02_solutions.py)

از پوشهٔ python فرمان `python3 M02_solutions.py` را اجرا کنید.

```text
ع۱: 29.44 | BMI>=30: 10
ع۲: -14.96 mmHg | -10.01 % | reduced >=10: 17
ع۳: 151.42 mg/dL = 8.41 mmol/L
ع۴: mean 207.71 | median 208.5 | mean log10 2.2717 | geometric mean 186.93
ع۵: n 24 | Σx 1401 | x̄ 58.375 | Σx² 84759 | SS 2975.625
      gene  control  treated    fc  log2fc
0      IL6    229.5   1939.0  8.45    3.08
1      TNF    223.9   1115.9  4.98    2.32
2    CXCL8    110.6    481.9  4.36    2.12
3     IL1B    145.9    394.8  2.71    1.44
4     CCL2    257.3    576.5  2.24    1.16
5    SOCS3    199.5    328.9  1.65    0.72
6    GAPDH    653.3    645.7  0.99   -0.02
7     ACTB    115.4    101.5  0.88   -0.19
8      MYC   1424.3   1048.2  0.74   -0.44
9      FOS    128.6     61.3  0.48   -1.07
10   HMOX1     93.3    272.4  2.92    1.55
11  NFKBIA    142.7    258.6  1.81    0.86
ع۶: |log2FC|>=1: 7 | up: 6 | down: 1
     t    conc
0    0  100.00
1    2   70.71
2    4   50.00
3    6   35.36
4    8   25.00
5   10   17.68
6   12   12.50
7   14    8.84
8   16    6.25
9   18    4.42
10  20    3.12
11  22    2.21
12  24    1.56
ع۷: first t < 10: 14 | exact: 13.29
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M02_clinic.csv 24 rows
 id  sex  age  weight_kg  height_cm  sbp_0  sbp_12  glucose_mgdl  tg_mgdl
  1    2   57       72.3        165    152     125           135       64
~~~
## بازسازی گام‌های جبر و احتمال
~~~text
python3 python/from_algebra.py
ages, sum, mean [57, 42, 40] 139 46.333333333333336
at least 40 3 3
above 40 2 3
squares, square of sum 6613 19321
centered [10.666666666666664, -4.333333333333336, -6.333333333333336]
{'gene': 'IL6', 'control': '229.5', 'treated': '1939.0'} 8.44880174291939 3.0787467446929844 8.44880174291939 -3.0787467446929844
doublings [(-1, 0.5), (0, 1), (1, 2), (2, 4), (3, 8), (4, 16)]
f(x)=x/10 [(57, 5.7), (42, 4.2), (40, 4.0)]
~~~

## محاسبهٔ دستی با دادهٔ M02_clinic.csv

~~~text
python3 python/hand_check.py
left 22
right 24
result 0.9166666666666666
~~~
