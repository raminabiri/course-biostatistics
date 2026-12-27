<div dir="rtl">

# M26 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [practice.csv](data/practice.csv) | 32 | `a`، `b`، `replicate`، `baseline`، `y`، `z`، `y0`، `z0` |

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

### [M26_workshop.R](r/M26_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M26_workshop.R` را اجرا کنید.

```text
L1: end by group
          Df       Pillai     approx F       num Df       den Df       Pr(>F)
1.000000e+00 7.193855e-01 3.717231e+01 2.000000e+00 2.900000e+01 9.944806e-09
          Df        Wilks     approx F       num Df       den Df       Pr(>F)
1.000000e+00 2.806145e-01 3.717231e+01 2.000000e+00 2.900000e+01 9.944806e-09
              Df Hotelling-Lawley         approx F           num Df
    1.000000e+00     2.563608e+00     3.717231e+01     2.000000e+00
          den Df           Pr(>F)
    2.900000e+01     9.944806e-09
          Df          Roy     approx F       num Df       den Df       Pr(>F)
1.000000e+00 2.563608e+00 3.717231e+01 2.000000e+00 2.900000e+01 9.944806e-09
L2: end interaction
         Df      Pillai    approx F      num Df      den Df      Pr(>F)
 1.00000000  0.09453011  1.40938588  2.00000000 27.00000000  0.26169726
        Df      Wilks   approx F     num Df     den Df     Pr(>F)
 1.0000000  0.9054699  1.4093859  2.0000000 27.0000000  0.2616973
              Df Hotelling-Lawley         approx F           num Df
       1.0000000        0.1043990        1.4093859        2.0000000
          den Df           Pr(>F)
      27.0000000        0.2616973
        Df        Roy   approx F     num Df     den Df     Pr(>F)
 1.0000000  0.1043990  1.4093859  2.0000000 27.0000000  0.2616973
L3: change by group
          Df       Pillai     approx F       num Df       den Df       Pr(>F)
 1.000000000  0.001159555  0.016833062  2.000000000 29.000000000  0.983317422
         Df       Wilks    approx F      num Df      den Df      Pr(>F)
 1.00000000  0.99884045  0.01683306  2.00000000 29.00000000  0.98331742
              Df Hotelling-Lawley         approx F           num Df
     1.000000000      0.001160901      0.016833062      2.000000000
          den Df           Pr(>F)
    29.000000000      0.983317422
          Df          Roy     approx F       num Df       den Df       Pr(>F)
 1.000000000  0.001160901  0.016833062  2.000000000 29.000000000  0.983317422
  a        y        z     dy     dz
1 0 45.59375 26.90625 0.8125 0.7375
2 1 51.76875 25.14375 0.8750 0.7375
```

### [M26_workshop.py](python/M26_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M26_workshop.py` را اجرا کنید.

```text
L1: end by group {'Pillai': np.float64(0.7193855114112914), 'Wilks': np.float64(0.2806144885887087), 'Hotelling-Lawley': np.float64(2.563607870104245), 'Roy': np.float64(2.563607870104245), 'F': np.float64(37.17231411651155), 'df1': 2, 'df2': np.int32(29), 'p': np.float64(9.944805963262436e-09)}
L2: end interaction {'Pillai': np.float64(0.09453010927511317), 'Wilks': np.float64(0.9054698907248869), 'Hotelling-Lawley': np.float64(0.10439895378457668), 'Roy': np.float64(0.10439895378457668), 'F': np.float64(1.4093858760917852), 'df1': 2, 'df2': np.int32(27), 'p': np.float64(0.2616972636049055)}
L3: change by group {'Pillai': np.float64(0.0011595547309833022), 'Wilks': np.float64(0.9988404452690166), 'Hotelling-Lawley': np.float64(0.0011609008590666356), 'Roy': np.float64(0.0011609008590666356), 'F': np.float64(0.016833062456466215), 'df1': 2, 'df2': np.int32(29), 'p': np.float64(0.983317422207252)}
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
practice.csv 32 rows
 a  b  replicate  baseline    y    z   y0   z0
 0  0          0        22 39.9 22.0 40.4 22.2
~~~

## محاسبهٔ دستی با دادهٔ practice.csv

~~~text
python3 python/hand_check.py
left 25.14375
right 26.90625
result -1.7624999999999993
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/profile_check.R
L1: end by group
          Df       Pillai     approx F       num Df       den Df       Pr(>F)
1.000000e+00 7.193855e-01 3.717231e+01 2.000000e+00 2.900000e+01 9.944806e-09
          Df        Wilks     approx F       num Df       den Df       Pr(>F)
1.000000e+00 2.806145e-01 3.717231e+01 2.000000e+00 2.900000e+01 9.944806e-09
              Df Hotelling-Lawley         approx F           num Df
    1.000000e+00     2.563608e+00     3.717231e+01     2.000000e+00
          den Df           Pr(>F)
    2.900000e+01     9.944806e-09
          Df          Roy     approx F       num Df       den Df       Pr(>F)
1.000000e+00 2.563608e+00 3.717231e+01 2.000000e+00 2.900000e+01 9.944806e-09
L2: end interaction
         Df      Pillai    approx F      num Df      den Df      Pr(>F)
 1.00000000  0.09453011  1.40938588  2.00000000 27.00000000  0.26169726
        Df      Wilks   approx F     num Df     den Df     Pr(>F)
 1.0000000  0.9054699  1.4093859  2.0000000 27.0000000  0.2616973
              Df Hotelling-Lawley         approx F           num Df
       1.0000000        0.1043990        1.4093859        2.0000000
          den Df           Pr(>F)
      27.0000000        0.2616973
        Df        Roy   approx F     num Df     den Df     Pr(>F)
 1.0000000  0.1043990  1.4093859  2.0000000 27.0000000  0.2616973
L3: change by group
          Df       Pillai     approx F       num Df       den Df       Pr(>F)
 1.000000000  0.001159555  0.016833062  2.000000000 29.000000000  0.983317422
         Df       Wilks    approx F      num Df      den Df      Pr(>F)
 1.00000000  0.99884045  0.01683306  2.00000000 29.00000000  0.98331742
              Df Hotelling-Lawley         approx F           num Df
     1.000000000      0.001160901      0.016833062      2.000000000
          den Df           Pr(>F)
    29.000000000      0.983317422
          Df          Roy     approx F       num Df       den Df       Pr(>F)
 1.000000000  0.001160901  0.016833062  2.000000000 29.000000000  0.983317422
  a        y        z     dy     dz
1 0 45.59375 26.90625 0.8125 0.7375
2 1 51.76875 25.14375 0.8750 0.7375
  a b replicate baseline    y  z   y0   z0   dy   dz
1 0 0         0       22 39.9 22 40.4 22.2 -0.5 -0.2
   b
a   0 1
  0 8 8
  1 8 8
  a b       y       z
1 0 0 44.8500 26.3125
2 1 0 50.3750 25.2500
3 0 1 46.3375 27.5000
4 1 1 53.1625 25.0375
                y       z
2           5.525 -1.0625
4           6.825 -2.4625
interaction 1.300 -1.4000
: 0
: 0
          y        z
y 10.197143 2.246429
z  2.246429 5.138393
------------------------------------------------------------
: 1
: 0
         y        z
y 7.879286 2.385714
z 2.385714 2.928571
------------------------------------------------------------
: 0
: 1
         y        z
y 6.285536 4.557143
z 4.557143 6.714286
------------------------------------------------------------
: 1
: 1
        y       z
y 8.47125 4.56875
z 4.56875 3.03125
  a       y0       z0        y        z     dy     dz
1 0 44.78125 26.16875 45.59375 26.90625 0.8125 0.7375
2 1 50.89375 24.40625 51.76875 25.14375 0.8750 0.7375
      y0      z0     y       z     dy dz
2 6.1125 -1.7625 6.175 -1.7625 0.0625  0
         y        z
1 -5.69375 -4.90625
         y        z
y 269.7638 101.0025
z 101.0025 130.5088
         y         z
y 305.0450 -87.06750
z -87.0675  24.85125
      lambda       Pillai        Wilks           df            F            p
2.563608e+00 7.193855e-01 2.806145e-01 2.900000e+01 3.717231e+01 9.944806e-09
      y       z
1 -4.95 -4.3125
          y         z
y 229.83250  96.30625
z  96.30625 124.68750
      y     z
y  3.38 -3.64
z -3.64  3.92
     lambda      Pillai       Wilks          df           F           p
 0.10439895  0.09453011  0.90546989 27.00000000  1.40938588  0.26169726
       dy      dz
1 -1.3125 -0.9375
        dy      dz
dy 33.6875 10.6875
dz 10.6875 16.8750
             dy           dz
dy 3.125000e-02 3.552714e-15
dz 3.552714e-15 0.000000e+00
      lambda       Pillai        Wilks           df            F            p
 0.001160901  0.001159555  0.998840445 29.000000000  0.016833062  0.983317422
~~~

~~~text
python3 figures/profiles.py
y 0 44.85 46.3375 44.78125 45.59375
y 1 50.375 53.1625 50.89375 51.76875
z 0 26.3125 27.5 26.16875 26.90625
z 1 25.25 25.0375 24.40625 25.14375
~~~
