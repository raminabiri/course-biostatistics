<div dir="rtl">

# M12 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M12_sample_means.csv](data/M12_sample_means.csv) | 500 | `n1`، `n5`، `n30` |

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

### [M12_module.R](r/M12_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M12_module.R` را اجرا کنید.

```text
two
   0    2    4
0.25 0.50 0.25
      SE2       SE4 prob_at_2
 1.414214  1.000000  0.375000
```

### [M12_simulation.R](r/M12_simulation.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M12_simulation.R` را اجرا کنید.

```text
null device
          1
L1: for n=5, individual measurements = 25000 and means = 5000
L2: theoretical SE for n=25 = 2
   n     mean simulated_se theoretical_se
1  1 10.01163    10.003158      10.000000
2  5 10.15998     4.558394       4.472136
3 30 10.00901     1.811085       1.825742
```

### [M12_module.py](python/M12_module.py)

از پوشهٔ ماژول فرمان `python3 python/M12_module.py` را اجرا کنید.

```text
Counter({2: 2, 0: 1, 4: 1}) 1.4142135623730951 1.0 0.375
```

### [M12_practice.py](python/M12_practice.py)

از پوشهٔ ماژول فرمان `python3 python/M12_practice.py` را اجرا کنید.

```text
L1: numbers of individuals and means: 25000 5000
L2: standard error: 2.0
L3: n=1, mean=10.30, simulated SE=10.38, theoretical SE=10.00
L3: n=5, mean=10.00, simulated SE=4.53, theoretical SE=4.47
L3: n=30, mean=10.00, simulated SE=1.84, theoretical SE=1.83
```

</div>

## بازسازی شکل کارگاه

اجرای دوبارهٔ اسکریپت‌های R و Python از پوشهٔ ماژول انجام شد. خروجی شکل با `python3 figures/workshop.py` به دست آمد. هیچ نمونه‌گیری تصادفی در رسم انجام نمی‌شود.

~~~text
            n1        n5       n30
mean  9.017645  9.964406  9.994727
std   8.522940  4.458792  1.800666
source rows 500
~~~

## محاسبهٔ دستی با دادهٔ M12_sample_means.csv

~~~text
python3 python/hand_check.py
left 8.52294023318605
right 1.8006664659054739
result 4.733214281802182
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/limits.R
two
   0    2    4
0.25 0.50 0.25
      SE2       SE4 prob_at_2
 1.414214  1.000000  0.375000
  Var1 Var2 two
1    0    0   0
2    4    0   2
3    0    4   2
4    4    4   4
four
0 1 2 3 4
1 4 6 4 1
   center       var        sd sample_sd
 2.000000  2.000000  1.414214  1.632993
    n        se      skew          p         z     normal    middle  mass_std
1   1 10.000000 2.0000000 0.30119421 0.2000000 0.42074029 0.1481348 0.8646647
2   5  4.472136 0.8944272 0.28505650 0.4472136 0.32736042 0.3437804 0.7007249
3  30  1.825742 0.3651484 0.13788760 1.0954451 0.13666084 0.7299888 0.6854262
4 100  1.000000 0.2000000 0.02786374 2.0000000 0.02275013 0.9550279 0.6835003
  n  sd  se  n2 se2
 25  10   2 100   1
independent         rho  correlated
   2.000000    0.200000    4.816638
~~~
