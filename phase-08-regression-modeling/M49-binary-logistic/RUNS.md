<div dir="rtl">

# M49 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M49_calibration.csv](data/M49_calibration.csv) | 6 | `bin`، `n`، `mean_prediction`، `observed` |
| [M49_counts.csv](data/M49_counts.csv) | 2 | `group`، `group_b`، `completed`، `not_completed` |
| [M49_separation.csv](data/M49_separation.csv) | 2 | `group`، `group_b`، `completed`، `not_completed` |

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

### [M49_L1.R](r/M49_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M49_L1.R` را اجرا کنید.

```text
(Intercept)     group_b
 -0.4054651   0.8109302
  1   2
0.4 0.6
[1] 2.25
```

### [M49_L2.R](r/M49_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M49_L2.R` را اجرا کنید.

```text
bin  n mean_prediction observed expected observed_rate component
1   1 50            0.15        5      7.5          0.10 0.9803922
2   2 50            0.25       15     12.5          0.30 0.6666667
3   3 50            0.35       20     17.5          0.40 0.5494505
4   4 50            0.55       25     27.5          0.50 0.5050505
5   5 50            0.65       38     32.5          0.76 2.6593407
6   6 50            0.80       37     40.0          0.74 1.1250000
[1] 6.485901
```

### [M49_L3.R](r/M49_L3.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M49_L3.R` را اجرا کنید.

```text
[1]   0.04545455   0.95454545 441.00000000
```

### [M49_L1.py](python/M49_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M49_L1.py` را اجرا کنید.

```text
-0.40546510810816444 0.8109302162163288 2.25 [0.4, 0.6]
```

### [M49_L2.py](python/M49_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M49_L2.py` را اجرا کنید.

```text
1 7.5 0.1 0.9803921568627451
2 12.5 0.3 0.6666666666666666
3 17.5 0.4 0.5494505494505495
4 27.500000000000004 0.5 0.5050505050505065
5 32.5 0.76 2.659340659340659
6 40.0 0.74 1.1250000000000002
Sum: 6.485900537371127
```

### [M49_L3.py](python/M49_L3.py)

از پوشهٔ ماژول فرمان `python3 python/M49_L3.py` را اجرا کنید.

```text
[0.045454545454545456, 0.9545454545454546] 441.0
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M49_calibration.csv 6 rows
 bin  n  mean_prediction  observed
   1 50             0.15         5
~~~

## محاسبهٔ دستی با دادهٔ M49_calibration.csv

~~~text
python3 python/hand_check.py
left 5
right 50
result 0.1
~~~
## بازسازی دو سهم در کالیبراسیون
~~~text
python3 python/calibration_check.py
bin n p O E O-E observed_none expected_none event_term none_term sum
1 50.0 0.15 5.0 7.5 -2.5 45.0 42.5 0.8333333333333334 0.14705882352941177 0.9803921568627452
2 50.0 0.25 15.0 12.5 2.5 35.0 37.5 0.5 0.16666666666666666 0.6666666666666666
3 50.0 0.35 20.0 17.5 2.5 30.0 32.5 0.35714285714285715 0.19230769230769232 0.5494505494505495
4 50.0 0.55 25.0 27.500000000000004 -2.5000000000000036 25.0 22.499999999999996 0.22727272727272788 0.2777777777777786 0.5050505050505065
5 50.0 0.65 38.0 32.5 5.5 12.0 17.5 0.9307692307692308 1.7285714285714286 2.6593406593406597
6 50.0 0.8 37.0 40.0 -3.0 13.0 10.0 0.225 0.9 1.125
total 6.485900537371128
overall observed and expected 140 137.5
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/reasoning.R
(Intercept)     group_b
 -0.4054651   0.8109302
  1   2
0.4 0.6
[1] 2.25
  group group_b completed not_completed
1     A       0         8            12
2     B       1        12             8
  bin  n mean_prediction observed expected observed_rate component
1   1 50            0.15        5      7.5          0.10 0.9803922
2   2 50            0.25       15     12.5          0.30 0.6666667
3   3 50            0.35       20     17.5          0.40 0.5494505
4   4 50            0.55       25     27.5          0.50 0.5050505
5   5 50            0.65       38     32.5          0.76 2.6593407
6   6 50            0.80       37     40.0          0.74 1.1250000
[1] 6.485901
[1]   0.04545455   0.95454545 441.00000000
  group group_b completed not_completed
1     A       0         0            10
2     B       1        10             0
~~~
