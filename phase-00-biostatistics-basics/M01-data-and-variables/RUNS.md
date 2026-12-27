<div dir="rtl">

# M01 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M01_bank_followup.csv](data/M01_bank_followup.csv) | 3000 | `patient_id`، `day`، `crp`، `status` |
| [M01_bank_laboratory.csv](data/M01_bank_laboratory.csv) | 200 | `sample_id`، `group`، `replicate`، `signal` |
| [M01_bank_patients.csv](data/M01_bank_patients.csv) | 1000 | `patient_id`، `age`، `sex`، `ward`، `severity`، `crp` |
| [M01_crp_wide.csv](data/M01_crp_wide.csv) | 8 | `id`، `crp_d0`، `crp_d3`، `crp_d7` |
| [M01_first_steps.csv](data/M01_first_steps.csv) | 3 | `patient_id`، `age`، `temperature` |
| [M01_module.csv](data/M01_module.csv) | 6 | `patient_id`، `day`، `age`، `ward`، `temperature` |
| [M01_uti.csv](data/M01_uti.csv) | 30 | `id`، `age`، `sex`، `ward`، `organism`، `temp`، `crp`، `wbc`، `pain`، `severity`، `los`، `cipro_res` |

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

## در اجرا چه دیدیم؟

در این نوبت کدهای زیر اجرا شدند. خروجی عددی هر برنامه زیر فرمان آن آمده است. عددها را با برچسب و ترتیب همان کد بخوانید. اجرای مستقیم Excel، SPSS و Prism تأیید نشده است.

### [M01_bank_check.R](r/M01_bank_check.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M01_bank_check.R` را اجرا کنید.

```text
PASS: 1000 patients; 3000 visits; 100 samples / 200 readings; 50 baseline gaps; 100 day-7 gaps; 150 visit gaps.
```

### [M01_module.R](r/M01_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M01_module.R` را اجرا کنید.

```text
rows valid     mean
0    3     3 37.36667
3    3     2 37.20000
paired_mean_change
             -0.25
```

### [M01_solutions.R](r/M01_solutions.R)

از پوشهٔ r فرمان `Rscript --vanilla M01_solutions.R` را اجرا کنید.

```text
[1] 30 12
[1] 30
[1] 12
       id       age       sex      ward  organism      temp       crp       wbc
"integer" "integer"  "factor"  "factor"  "factor" "numeric" "numeric" "numeric"
     pain  severity       los cipro_res
"integer" "ordered" "integer"  "factor"
[1] TRUE
[1] 35.1
[1] 28
[1] 44.68
[1] 1
[1] 1.8

Internal  Surgery      ICU
      12       12        6

   E. coli Klebsiella    Proteus
        17          9          4

         Susceptible Resistant
  Female          13         7
  Male             6         4
[1] 24
'data.frame':	30 obs. of  12 variables:
 $ id       : int  1 2 3 4 5 6 7 8 9 10 ...
 $ age      : int  83 33 81 77 83 72 54 59 32 42 ...
 $ sex      : Factor w/ 2 levels "Female","Male": 1 1 1 2 1 2 1 1 1 1 ...
 $ ward     : Factor w/ 3 levels "Internal","Surgery",..: 2 1 3 1 1 1 2 1 1 1 ...
 $ organism : Factor w/ 3 levels "E. coli","Klebsiella",..: 1 2 3 2 1 2 1 2 1 1 ...
 $ temp     : num  37.6 37.8 37.5 37.3 38 37.7 38.5 38.4 38.5 38.3 ...
 $ crp      : num  27.8 51.1 48.4 82.5 33.9 24 NA 14.7 52.2 31 ...
 $ wbc      : num  3.4 11.8 11.2 8.4 10.2 11.4 13.3 6.8 8.8 9.6 ...
 $ pain     : int  2 4 3 3 3 5 7 3 4 3 ...
 $ severity : Ord.factor w/ 3 levels "Mild"<"Moderate"<..: 1 2 2 1 1 2 3 1 2 1 ...
 $ los      : int  4 1 6 3 2 4 13 2 5 3 ...
 $ cipro_res: Factor w/ 2 levels "Susceptible",..: 1 2 1 2 1 2 1 2 2 2 ...
```

### [M01_walkthrough.R](r/M01_walkthrough.R)

از پوشهٔ r فرمان `Rscript --vanilla M01_walkthrough.R` را اجرا کنید.

```text
[1] 30 12
  id age sex ward   organism temp  crp  wbc pain severity los cipro_res
1  1  83   1    2    E. coli 37.6 27.8  3.4    2        1   4         0
2  2  33   1    1 Klebsiella 37.8 51.1 11.8    4        2   1         1
3  3  81   1    3    Proteus 37.5 48.4 11.2    3        2   6         0
4  4  77   2    1 Klebsiella 37.3 82.5  8.4    3        1   3         1
5  5  83   1    1    E. coli 38.0 33.9 10.2    3        1   2         0
'data.frame':	30 obs. of  12 variables:
 $ id       : int  1 2 3 4 5 6 7 8 9 10 ...
 $ age      : int  83 33 81 77 83 72 54 59 32 42 ...
 $ sex      : int  1 1 1 2 1 2 1 1 1 1 ...
 $ ward     : int  2 1 3 1 1 1 2 1 1 1 ...
 $ organism : chr  "E. coli" "Klebsiella" "Proteus" "Klebsiella" ...
 $ temp     : num  37.6 37.8 37.5 37.3 38 37.7 38.5 38.4 38.5 38.3 ...
 $ crp      : num  27.8 51.1 48.4 82.5 33.9 24 -99 14.7 52.2 31 ...
 $ wbc      : num  3.4 11.8 11.2 8.4 10.2 11.4 13.3 6.8 8.8 9.6 ...
 $ pain     : int  2 4 3 3 3 5 7 3 4 3 ...
 $ severity : int  1 2 2 1 1 2 3 1 2 1 ...
 $ los      : int  4 1 6 3 2 4 13 2 5 3 ...
 $ cipro_res: int  0 1 0 1 0 1 0 1 1 1 ...
'data.frame':	30 obs. of  12 variables:
 $ id       : int  1 2 3 4 5 6 7 8 9 10 ...
 $ age      : int  83 33 81 77 83 72 54 59 32 42 ...
 $ sex      : Factor w/ 2 levels "Female","Male": 1 1 1 2 1 2 1 1 1 1 ...
 $ ward     : Factor w/ 3 levels "Internal","Surgery",..: 2 1 3 1 1 1 2 1 1 1 ...
 $ organism : Factor w/ 3 levels "E. coli","Klebsiella",..: 1 2 3 2 1 2 1 2 1 1 ...
 $ temp     : num  37.6 37.8 37.5 37.3 38 37.7 38.5 38.4 38.5 38.3 ...
 $ crp      : num  27.8 51.1 48.4 82.5 33.9 24 -99 14.7 52.2 31 ...
 $ wbc      : num  3.4 11.8 11.2 8.4 10.2 11.4 13.3 6.8 8.8 9.6 ...
 $ pain     : int  2 4 3 3 3 5 7 3 4 3 ...
 $ severity : Ord.factor w/ 3 levels "Mild"<"Moderate"<..: 1 2 2 1 1 2 3 1 2 1 ...
 $ los      : int  4 1 6 3 2 4 13 2 5 3 ...
 $ cipro_res: Factor w/ 2 levels "Susceptible",..: 1 2 1 2 1 2 1 2 2 2 ...
   Min. 1st Qu.  Median    Mean 3rd Qu.    Max.
  -99.0    24.2    35.6    35.1    52.0   113.1
   Min. 1st Qu.  Median    Mean 3rd Qu.    Max.     NAs
  10.00   26.45   38.95   44.68   53.95  113.10       2
       id       age       sex      ward  organism      temp       crp       wbc
        0         0         0         0         0         0         2         1
     pain  severity       los cipro_res
        0         0         0         0
[1] 28
[1] 1.8

Internal  Surgery      ICU
      12       12        6

    Mild Moderate   Severe
      12       14        4
  id crp_d0 crp_d3 crp_d7
1  1   94.8   46.2   12.1
2  2   98.6   45.2   18.0
3  3   95.7   60.0   18.0
4  4  100.0   46.6   11.1
5  5   71.2   41.5   19.4
6  6  114.1   66.2   27.8
7  7  104.6   72.1   19.2
8  8   71.0   30.3    6.9
  id day  crp
1  1   0 94.8
2  1   3 46.2
3  1   7 12.1
4  2   0 98.6
5  2   3 45.2
6  2   7 18.0
[1] 24  3
```

### [M01_bank_check.py](python/M01_bank_check.py)

از پوشهٔ ماژول فرمان `python3 python/M01_bank_check.py` را اجرا کنید.

```text
PASS: 1000 patients; 3000 visits; 100 samples / 200 readings; 50 baseline gaps; 100 day-7 gaps; 150 visit gaps; Excel = CSV.
```

### [M01_module.py](python/M01_module.py)

از پوشهٔ ماژول فرمان `python3 python/M01_module.py` را اجرا کنید.

```text
Day 0: rows=3, valid=3, mean=37.3667
Day 3: rows=3, valid=2, mean=37.2000
Paired mean change: -0.25
```

### [M01_solutions.py](python/M01_solutions.py)

از پوشهٔ python فرمان `python3 M01_solutions.py` را اجرا کنید.

```text
ع۱: (30, 12)
ع۲:
 id              int64
age             int64
sex          category
ward         category
organism     category
temp          float64
crp           float64
wbc           float64
pain            int64
severity     category
los             int64
cipro_res    category
dtype: object
severity ordered? True
ع۳: mean with -99 = 35.1
valid CRP = 28
mean CRP = 44.68
missing WBC = 1
ع۴: mean ward code = 1.8
ward
Internal    12
Surgery     12
ICU          6
Name: count, dtype: int64
organism
E. coli       17
Klebsiella     9
Proteus        4
Name: count, dtype: int64
ع۵:
 cipro_res  Resistant  Susceptible
sex
Female             7           13
Male               4            6
ع۶: (24, 3)
ع۷:
 id              int64
age             int64
sex          category
ward         category
organism     category
temp          float64
crp           Float64
wbc           float64
pain            int64
severity     category
los             int64
cipro_res    category
dtype: object
```

### [M01_walkthrough.py](python/M01_walkthrough.py)

از پوشهٔ python فرمان `python3 M01_walkthrough.py` را اجرا کنید.

```text
(30, 12)
   id  age  sex  ward    organism  ...   wbc  pain  severity  los  cipro_res
0   1   83    1     2     E. coli  ...   3.4     2         1    4          0
1   2   33    1     1  Klebsiella  ...  11.8     4         2    1          1
2   3   81    1     3     Proteus  ...  11.2     3         2    6          0
3   4   77    2     1  Klebsiella  ...   8.4     3         1    3          1
4   5   83    1     1     E. coli  ...  10.2     3         1    2          0

[5 rows x 12 columns]
id             int64
age            int64
sex            int64
ward           int64
organism         str
temp         float64
crp          float64
wbc          float64
pain           int64
severity       int64
los            int64
cipro_res      int64
dtype: object
id              int64
age             int64
sex          category
ward         category
organism     category
temp          float64
crp           float64
wbc           float64
pain            int64
severity     category
los             int64
cipro_res    category
dtype: object
count     30.000000
mean      35.100000
std       44.645415
min      -99.000000
25%       24.200000
50%       35.600000
75%       52.000000
max      113.100000
Name: crp, dtype: float64
count         28.0
mean     44.678571
std      26.714254
min           10.0
25%          26.45
50%          38.95
75%          53.95
max          113.1
Name: crp, dtype: Float64
id           0
age          0
sex          0
ward         0
organism     0
temp         0
crp          2
wbc          1
pain         0
severity     0
los          0
cipro_res    0
dtype: int64
28
1.8
ward
Internal    12
Surgery     12
ICU          6
Name: count, dtype: int64
severity
Mild        12
Moderate    14
Severe       4
Name: count, dtype: int64
   id  crp_d0  crp_d3  crp_d7
0   1    94.8    46.2    12.1
1   2    98.6    45.2    18.0
2   3    95.7    60.0    18.0
3   4   100.0    46.6    11.1
4   5    71.2    41.5    19.4
5   6   114.1    66.2    27.8
6   7   104.6    72.1    19.2
7   8    71.0    30.3     6.9
   id  day   crp
0   1    0  94.8
1   1    3  46.2
2   1    7  12.1
3   2    0  98.6
4   2    3  45.2
5   2    7  18.0
(24, 3)
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M01_first_steps.csv 3 rows
 patient_id  age  temperature
          1   24         36.8
~~~

## محاسبهٔ دستی با دادهٔ M01_first_steps.csv

~~~text
python3 python/hand_check.py
left 113
right 3
result 37.666666666666664
~~~
