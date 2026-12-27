<div dir="rtl">

# M03 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M03_frame.csv](data/M03_frame.csv) | 600 | `id`، `district`، `block`، `sex`، `age`، `smoker`، `sbp`، `htn`، `visit_order`، `u` |
| [M03_sample_reference.csv](data/M03_sample_reference.csv) | 10 | `id`، `u`، `htn` |
| [M03_trial.csv](data/M03_trial.csv) | 24 | `id`، `u` |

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

### [M03_module.R](r/M03_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M03_module.R` را اجرا کنید.

```text
frame sampled  points
  0.275   0.400  12.500
  id        u     arm
3  3 0.008991 program
2  2 0.262602 program
1  1 0.505458 control
4  4 0.655602 control
```

### [M03_solutions.R](r/M03_solutions.R)

از پوشهٔ r فرمان `Rscript --vanilla M03_solutions.R` را اجرا کنید.

```text
n mean_sbp prev_htn
  600.00   129.88    27.50
    1     2     3     4
38.00 24.38 22.86 18.00
       n mean_sbp prev_htn
   60.00   133.12    33.33
[1] 552 542 273 104 361
       n mean_sbp prev_htn
   60.00   131.70    31.67

 1  2  3  4
20 16 14 10
       n mean_sbp prev_htn
   60.00   135.25    38.33

 1  2  3  4
20 16 14 10
       n mean_sbp prev_htn
   60.00   129.28    33.33

 1  2  4
20 20 20
   id        u block group
1   1 0.505458     1     B
2   2 0.262602     1     A
3   3 0.008991     1     A
4   4 0.655602     1     B
5   5 0.904442     2     B
6   6 0.828595     2     B
7   7 0.648674     2     A
8   8 0.731193     2     A
9   9 0.781935     3     B
10 10 0.314725     3     A
11 11 0.371193     3     A
12 12 0.798534     3     B
13 13 0.880139     4     B
14 14 0.504469     4     A
15 15 0.648859     4     A
16 16 0.685066     4     B
17 17 0.230353     5     A
18 18 0.758052     5     B
19 19 0.637940     5     B
20 20 0.045895     5     A
21 21 0.468977     6     B
22 22 0.885299     6     B
23 23 0.058515     6     A
24 24 0.227625     6     A

 A  B
12 12
 [1]  2  3  7  8 10 11 14 15 17 20 23 24
       n mean_sbp prev_htn
   60.00   148.67    95.00
[1] 67.5
mean_srs   sd_srs mean_str   sd_str
   27.48     5.30    27.75     5.26
```

### [M03_module.py](python/M03_module.py)

از پوشهٔ ماژول فرمان `python3 python/M03_module.py` را اجرا کنید.

```text
0.275 0.4 12.5
[('3', 'program'), ('2', 'program'), ('1', 'control'), ('4', 'control')]
```

### [M03_solutions.py](python/M03_solutions.py)

از پوشهٔ python فرمان `python3 M03_solutions.py` را اجرا کنید.

```text
population   n=600  mean_sbp=129.88  prev_htn=27.50%
district
1    38.00
2    24.38
3    22.86
4    18.00
Name: htn, dtype: float64
SRS          n= 60  mean_sbp=133.12  prev_htn=33.33%
[552, 542, 273, 104, 361]
systematic   n= 60  mean_sbp=131.70  prev_htn=31.67%
{1: 20, 2: 16, 3: 14, 4: 10}
stratified   n= 60  mean_sbp=135.25  prev_htn=38.33%
cluster      n= 60  mean_sbp=129.28  prev_htn=33.33%
{1: 20, 2: 20, 4: 20}
{'B': 12, 'A': 12}
[2, 3, 7, 8, 10, 11, 14, 15, 17, 20, 23, 24]
convenience  n= 60  mean_sbp=148.67  prev_htn=95.00%
bias: 67.5
SRS  mean=27.58 sd=5.64
STR  mean=27.40 sd=5.24
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M03_frame.csv 600 rows
 id  district  block  sex  age  smoker  sbp  htn  visit_order        u
  1         1      1    2   80       0  152    1           71 0.961643
~~~

## محاسبهٔ دستی با دادهٔ M03_frame.csv

~~~text
python3 python/hand_check.py
left 200
right 600
result 0.3333333333333333
~~~
