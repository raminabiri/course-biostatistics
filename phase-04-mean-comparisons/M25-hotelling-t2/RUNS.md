<div dir="rtl">

# M25 | از فایل تمرین تا خروجی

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

### [M25_workshop.R](r/M25_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M25_workshop.R` را اجرا کنید.

```text
L1: 4.846807 2.261843 0.1408654
L2: 76.90824 37.17231 9.944806e-09
L3: 37.196 17.99806 7.312103e-06
              y         z
lower 0.3611234 0.3960734
upper 1.3263766 1.0789266
```

### [M25_workshop.py](python/M25_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M25_workshop.py` را اجرا کنید.

```text
L1: (np.float64(4.846807297763265), np.float64(2.261843405622857), np.float64(0.14086537080684342))
L2: (np.float64(76.90823610312725), np.float64(37.17231411651151), np.float64(9.94480596326255e-09))
L3: (np.float64(37.195995327423944), np.float64(17.998062255205134), np.float64(7.312103372652522e-06))
L3 simultaneous intervals: [[0.36112345 1.32637655]
 [0.39607339 1.07892661]]
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
practice.csv 32 rows
 a  b  replicate  baseline    y    z   y0   z0
 0  0          0        22 39.9 22.0 40.4 22.2
~~~

## بازسازی محاسبهٔ دستی

~~~text
python3 python/geometry.py
n, center, delta 16 [45.59375 26.90625] [-1.40625 -0.09375]
covariance [[8.28195833 3.64604167]
 [3.64604167 5.90729167]] determinant 35.63032361111109
weights, squared distance, T2 [-0.22355431  0.12210982] 0.30292545611020405 4.846807297763265
mean difference A1-A0 [ 6.175  -1.7625]
first paired change, mean [-0.5 -0.2] [0.84375 0.7375 ]
~~~

## محاسبهٔ دستی با دادهٔ practice.csv

~~~text
python3 python/hand_check.py
left 39.9
right 40.4
result -0.5
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/directions.R
L1: 4.846807 2.261843 0.1408654
L2: 76.90824 37.17231 9.944806e-09
L3: 37.196 17.99806 7.312103e-06
              y         z
lower 0.3611234 0.3960734
upper 1.3263766 1.0789266
         y        z        d          w
y 8.281958 3.646042 -1.40625 -0.2235543
z 3.646042 5.907292 -0.09375  0.1221098
       det         sq   diagonal
35.6303236  0.3029255  3.8442333
       T2         F         p
4.8468073 2.2618434 0.1408654
         y        z
y 9.702292 3.087458
z 3.087458 2.793292
         y        z       g         u
y 8.992125 3.366750  6.1750  1.180453
z 3.366750 4.350292 -1.7625 -1.318714
  weight  optimal
 8.00000 76.90824
       y0   z0    y  z    y    z
[1,] 40.4 22.2 39.9 22 -0.5 -0.2
[2,] 43.1 24.2 44.1 25  1.0  0.8
[3,] 39.3 26.2 41.8 28  2.5  1.8
          y         z
y 1.0877016 0.3447581
z 0.3447581 0.5443548
      y       z
0.84375 0.73750
  factor     rank
6.852714 2.000000
                          est     lower     upper
1.0000000 0.0000000 0.8437500 0.3611234 1.3263766
                          est     lower     upper
0.0000000 1.0000000 0.7375000 0.3960734 1.0789266
                             est      lower      upper
 1.0000000 -1.0000000  0.1062500 -0.3430188  0.5555188
                          est     lower     upper
1.0000000 1.0000000 1.5812500 0.8761553 2.2863447
~~~

~~~text
python3 figures/ellipse.py
[0.84375 0.7375 ] [0.48262655 0.34142661]
~~~
