<div dir="rtl">

# M73 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M73_L1.csv](data/M73_L1.csv) | 6 | `x`، `signal` |
| [M73_L2.csv](data/M73_L2.csv) | 5 | `hour`، `conc` |
| [M73_L3.csv](data/M73_L3.csv) | 6 | `sample`، `group`، `target`، `reference` |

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

### [M73_L1.R](r/M73_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M73_L1.R` را اجرا کنید.

```text
slope unknown     LOD     LOQ
   3.00    3.50    0.33    1.00
```

### [M73_L2.R](r/M73_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M73_L2.R` را اجرا کنید.

```text
AUC      Cmax      Tmax half_life
     14.5       8.0       1.0       1.0
```

### [M73_L3.R](r/M73_L3.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M73_L3.R` را اجرا کنید.

```text
comparison    control
         3          5
delta_delta       ratio
         -2           4
```

### [M73_L1.py](python/M73_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M73_L1.py` را اجرا کنید.

```text
3.0 3.5 0.32999999999999996 1.0
```

### [M73_L2.py](python/M73_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M73_L2.py` را اجرا کنید.

```text
14.5 8.0 1.0 1.0
```

### [M73_L3.py](python/M73_L3.py)

از پوشهٔ ماژول فرمان `python3 python/M73_L3.py` را اجرا کنید.

```text
-2.0 4.0
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M73_L1.csv 6 rows
 x  signal
 0       2
~~~

## محاسبهٔ دستی با دادهٔ M73_L1.csv

~~~text
python3 python/hand_check.py
left 5
right 2
result 3
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/scales.R
  slope unknown     LOD     LOQ
   3.00    3.50    0.33    1.00
               mean   sd   cv
 9.8 10.0 10.2 10.0  0.2  2.0
 a.(Intercept)            b.x     assumed_sd unknown_signal        wrong.x
      2.000000       3.000000       0.300000      12.500000       4.166667
        step.x         center             xx
      0.100000       2.500000      17.500000
      AUC      Cmax      Tmax half_life
     14.5       8.0       1.0       1.0
     hour linear    mixed cumulative
[1,]    1    4.0 4.000000        4.0
[2,]    2    6.0 5.770780       10.0
[3,]    3    3.0 2.885390       13.0
[4,]    4    1.5 1.442695       14.5
    lambda      mixed       tail      total
 0.6931472 14.0988653  1.4426950 15.9426950
comparison    control
         3          5
delta_delta       ratio
         -2           4
  sample      group target reference delta
1     A1    control     25        20     5
2     A2    control     26        20     6
3     A3    control     24        20     4
4     B1 comparison     23        20     3
5     B2 comparison     24        20     4
6     B3 comparison     22        20     2

	Welch Two Sample t-test

data:  diffs$comparison and diffs$control
t = -2.4495, df = 4, p-value = 0.07048
alternative hypothesis: true difference in means is not equal to 0
95 percent confidence interval:
 -4.2669579  0.2669579
sample estimates:
mean of x mean of y
        3         5

[1]  0.8310701 19.2522871
[1] 2 8
$comparison
arithmetic  geometric
 0.1458333  0.1250000

$control
arithmetic  geometric
0.03645833 0.03125000

~~~
