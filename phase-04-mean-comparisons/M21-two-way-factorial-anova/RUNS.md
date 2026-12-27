<div dir="rtl">

# M21 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [practice.csv](data/practice.csv) | 40 | `a`، `b`، `c`، `replicate`، `value` |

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

### [M21_workshop.R](r/M21_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M21_workshop.R` را اجرا کنید.

```text
L1:
Analysis of Variance Table

Response: value
                    Df Sum Sq Mean Sq F value    Pr(>F)
factor(a)            1    125   125.0      50 2.646e-06 ***
factor(b)            1     80    80.0      32 3.571e-05 ***
factor(a):factor(b)  1     20    20.0       8   0.01211 *
Residuals           16     40     2.5
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
L2: 7
L3:
Analysis of Variance Table

Response: value
                              Df Sum Sq Mean Sq F value    Pr(>F)
factor(a)                      1  302.5  302.50    48.4 7.021e-08 ***
factor(b)                      1  202.5  202.50    32.4 2.652e-06 ***
factor(c)                      1   22.5   22.50     3.6  0.066834 .
factor(a):factor(b)            1   62.5   62.50    10.0  0.003417 **
factor(a):factor(c)            1    2.5    2.50     0.4  0.531583
factor(b):factor(c)            1    2.5    2.50     0.4  0.531583
factor(a):factor(b):factor(c)  1    2.5    2.50     0.4  0.531583
Residuals                     32  200.0    6.25
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
```

### [M21_workshop.py](python/M21_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M21_workshop.py` را اجرا کنید.

```text
L1: (np.float64(8.0), np.float64(0.012109338778587875))
L2: 7.0
L3: (np.float64(0.40000000000000907), np.float64(0.5315827319761323))
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
practice.csv 40 rows
 a  b  c  replicate  value
 0  0  0          0     38
~~~

## محاسبهٔ دستی با دادهٔ practice.csv

~~~text
python3 python/hand_check.py
left 43.5
right 40.5
result 3.0
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/cells.R
L1:
Analysis of Variance Table

Response: value
                    Df Sum Sq Mean Sq F value    Pr(>F)
factor(a)            1    125   125.0      50 2.646e-06 ***
factor(b)            1     80    80.0      32 3.571e-05 ***
factor(a):factor(b)  1     20    20.0       8   0.01211 *
Residuals           16     40     2.5
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
L2: 7
L3:
Analysis of Variance Table

Response: value
                              Df Sum Sq Mean Sq F value    Pr(>F)
factor(a)                      1  302.5  302.50    48.4 7.021e-08 ***
factor(b)                      1  202.5  202.50    32.4 2.652e-06 ***
factor(c)                      1   22.5   22.50     3.6  0.066834 .
factor(a):factor(b)            1   62.5   62.50    10.0  0.003417 **
factor(a):factor(c)            1    2.5    2.50     0.4  0.531583
factor(b):factor(c)            1    2.5    2.50     0.4  0.531583
factor(a):factor(b):factor(c)  1    2.5    2.50     0.4  0.531583
Residuals                     32  200.0    6.25
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
, , 0

   0  1
0 40 42
1 43 49

, , 1

   0  1
0 41 43
1 44 52

, , c = 0

   b
a   0 1
  0 5 5
  1 5 5

, , c = 1

   b
a   0 1
  0 5 5
  1 5 5

            Estimate Std. Error   t value     Pr(>|t|)
(Intercept)       40  0.7071068 56.568542 7.387417e-20
a                  3  1.0000000  3.000000 8.479499e-03
b                  2  1.0000000  2.000000 6.277196e-02
a:b                4  1.4142136  2.828427 1.210934e-02
                 Estimate Std. Error       t value     Pr(>|t|)
(Intercept)  4.000000e+01   1.118034  3.577709e+01 2.220619e-27
a            3.000000e+00   1.581139  1.897367e+00 6.683448e-02
b            2.000000e+00   1.581139  1.264911e+00 2.150376e-01
c            1.000000e+00   1.581139  6.324555e-01 5.315827e-01
a:b          4.000000e+00   2.236068  1.788854e+00 8.310911e-02
a:c         -4.072567e-15   2.236068 -1.821307e-15 1.000000e+00
b:c         -3.229967e-15   2.236068 -1.444485e-15 1.000000e+00
a:b:c        2.000000e+00   3.162278  6.324555e-01 5.315827e-01
    2.5 %    97.5 %
-4.441349  8.441349
        w  contrast        se     lower     upper
0.0000000 3.0000000 1.0000000 0.8800947 5.1199053
        w  contrast        se     lower     upper
0.2500000 4.0000000 0.7905694 2.3240677 5.6759323
        w  contrast        se     lower     upper
0.5000000 5.0000000 0.7071068 3.5010006 6.4989994
        w  contrast        se     lower     upper
0.7500000 6.0000000 0.7905694 4.3240677 7.6759323
       w contrast       se    lower    upper
1.000000 7.000000 1.000000 4.880095 9.119905
0 1
4 6
  0 1
0 3 3
1 7 9
  additive          F confidence
     45.00       8.00       0.95
, , 0

    0   1
0 2.5 2.5
1 2.5 2.5

, , 1

   0  1
0 10 10
1 10 10

            (Intercept)    a    b  a:b
(Intercept)         0.5 -0.5 -0.5  0.5
a                  -0.5  1.0  0.5 -1.0
b                  -0.5  0.5  1.0 -1.0
a:b                 0.5 -1.0 -1.0  2.0
~~~
