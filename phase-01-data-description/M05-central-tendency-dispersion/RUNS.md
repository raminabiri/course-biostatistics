<div dir="rtl">

# M05 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M05_lipid.csv](data/M05_lipid.csv) | 48 | `id`، `sex`، `age`، `sbp`، `ldl`، `hdl`، `hscrp`، `cigs` |
| [M05_module.csv](data/M05_module.csv) | 5 | `id`، `wait`، `replacement` |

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

### [M05_module.R](r/M05_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M05_module.R` را اجرا کنید.

```text
average        median average_after  median_after         range
    14.000000     14.000000     18.000000     14.000000      8.000000
     variance            sd            se
    10.000000      3.162278      1.414214
```

### [M05_solutions.R](r/M05_solutions.R)

از پوشهٔ r فرمان `Rscript --vanilla M05_solutions.R` را اجرا کنید.

```text
sbp       ldl     hscrp
130.18750 131.08333   3.10625
   sbp    ldl  hscrp
130.00 136.50   1.75

 0  5 10 15 20 30
33  1  6  1  5  2
[1] "0"
sbp : sd = 11.32  var = 128.11  min = 99  max = 155  range = 56
ldl : sd = 31.85  var = 1014.42  min = 57  max = 202  range = 145
  sbp   ldl hscrp
  8.7  24.3 143.9
[1] 4.6
[1] 1.63
[1]  67.4 194.8
[1] 121.9 140.3
  sex  sbp.n sbp.mean sbp.sd  ldl.n ldl.mean ldl.sd hdl.n hdl.mean hdl.sd
1   F  16.00   127.94   9.28  16.00   140.75  30.29 16.00    57.44  10.81
2   M  32.00   131.31  12.19  32.00   126.25  31.96 32.00    45.84   8.98
  mean median    geo
  3.11   1.75   1.85
  25%   75%
1.000 3.325
  25%   75%
1.000 3.375
n_smokers       pct
     15.0      31.2
median   mean
    15     16
```

### [M05_module.py](python/M05_module.py)

از پوشهٔ ماژول فرمان `python3 python/M05_module.py` را اجرا کنید.

```text
mean 14
median 14
mean_after 18
median_after 14
range 8
variance 10
sd 3.1622776601683795
se 1.4142135623730951
```

### [M05_solutions.py](python/M05_solutions.py)

از پوشهٔ python فرمان `python3 M05_solutions.py` را اجرا کنید.

```text
mean
 sbp      130.19
ldl      131.08
hscrp      3.11
dtype: float64
median
 sbp      130.00
ldl      136.50
hscrp      1.75
dtype: float64
mode cigs: [0]
sbp sd 11.32 var 128.11 min 99 max 155 range 56
ldl sd 31.85 var 1014.42 min 57 max 202 range 145
np.std (ddof=0!): 31.52  ddof=1: 31.85
CV%
 sbp        8.7
ldl       24.3
hscrp    143.9
dtype: float64
SEM ldl 4.6  SEM sbp 1.63
individuals: 67.4 194.8
mean: 121.9 140.3
      sbp                  ldl                  hdl
    count    mean    std count    mean    std count   mean    std
sex
F      16  127.94   9.28    16  140.75  30.29    16  57.44  10.81
M      32  131.31  12.19    32  126.25  31.96    32  45.84   8.98
mean 3.11 median 1.75 geo 1.85
Q1,Q3 default (linear = R type 7): [1.    3.325]
Q1,Q3 weibull (= SPSS/Prism): [1.    3.375]
smokers 15 31.25 %
median 15.0 mean 16.0
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M05_lipid.csv 48 rows
 id sex  age  sbp  ldl  hdl  hscrp  cigs
  1   M   74  139  151   44    2.3     0
~~~

## محاسبهٔ دستی با دادهٔ M05_lipid.csv

~~~text
python3 python/hand_check.py
left 6292
right 48
result 131.08333333333334
~~~
