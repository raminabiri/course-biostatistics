<div dir="rtl">

# M54 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M54_cv.csv](data/M54_cv.csv) | 9 | `id`، `fold`، `x`، `y` |
| [M54_models.csv](data/M54_models.csv) | 2 | `model`، `n`، `k`، `loglik` |
| [M54_penalty.csv](data/M54_penalty.csv) | 4 | `x`، `y` |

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

### [M54_L1.R](r/M54_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M54_L1.R` را اجرا کنید.

```text
model   n k loglik AIC      BIC
1     A 100 2   -120 244 249.2103
2     B 100 5   -115 240 253.0259
```

### [M54_L2.R](r/M54_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M54_L2.R` را اجرا کنید.

```text
mean   linear
5.086292 1.309658
```

### [M54_L3.R](r/M54_L3.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M54_L3.R` را اجرا کنید.

```text
lambda     ridge lasso
1      0 2.0000000   2.0
2      5 1.3333333   1.5
3     10 1.0000000   1.0
4     20 0.6666667   0.0
```

### [M54_L1.py](python/M54_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M54_L1.py` را اجرا کنید.

```text
[('A', 244.0, 249.21034037197617), ('B', 240.0, 253.02585092994047)]
```

### [M54_L2.py](python/M54_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M54_L2.py` را اجرا کنید.

```text
[5.08629239922071, 1.3096575977833265]
```

### [M54_L3.py](python/M54_L3.py)

از پوشهٔ ماژول فرمان `python3 python/M54_L3.py` را اجرا کنید.

```text
0 2.0 2.0
5 1.3333333333333333 1.5
10 1.0 1.0
20 0.6666666666666666 0.0
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M54_cv.csv 9 rows
 id  fold  x  y
  1     1  1  3
~~~

## محاسبهٔ دستی با دادهٔ M54_cv.csv

~~~text
python3 python/hand_check.py
left 9
right 3
result 6
~~~

## بازسازی معیارها، پیش‌بینی هر دور و کمینه‌سازی عددی

~~~text
python3 python/check_formulas.py
A 100.0 2.0 -120.0 240.0 4.0 9.210340371976184 244.0 249.21034037197617
B 100.0 5.0 -115.0 230.0 10.0 23.02585092994046 240.0 253.02585092994047
fold 1.0 ids [1. 4. 7.] sum y 71.0 means 5.5 11.833333333333334 slope intercept 1.8533333333333328 1.6400000000000041
id, x, y, baseline, line, line error
[[ 1.          1.          3.         11.83333333  3.49333333 -0.49333333]
 [ 4.          4.         10.         11.83333333  9.05333333  0.94666667]
 [ 7.          7.         13.         11.83333333 14.61333333 -1.61333333]]
fold 2.0 ids [2. 5. 8.] sum y 62.0 means 5.0 10.333333333333334 slope intercept 1.7380952380952381 1.6428571428571381
id, x, y, baseline, line, line error
[[ 2.          2.          6.         10.33333333  5.11904762  0.88095238]
 [ 5.          5.         11.         10.33333333 10.33333333  0.66666667]
 [ 8.          8.         18.         10.33333333 15.54761905  2.45238095]]
fold 3.0 ids [3. 6. 9.] sum y 61.0 means 4.5 10.166666666666666 slope intercept 1.880000000000001 1.706666666666663
id, x, y, baseline, line, line error
[[ 3.00000000e+00  3.00000000e+00  6.00000000e+00  1.01666667e+01
   7.34666667e+00 -1.34666667e+00]
 [ 6.00000000e+00  6.00000000e+00  1.30000000e+01  1.01666667e+01
   1.29866667e+01  1.33333333e-02]
 [ 9.00000000e+00  9.00000000e+00  1.70000000e+01  1.01666667e+01
   1.86266667e+01 -1.62666667e+00]]
n, SSE, RMSE 9 [232.83333333  15.43682721] [5.0862924 1.3096576]
n, xx, xy 4 10.0 20.0
0 2.0 2.0 sklearn alpha ridge, lasso 0 0.0
5 1.3333333333333333 1.5 sklearn alpha ridge, lasso 5 1.25
10 1.0 1.0 sklearn alpha ridge, lasso 10 2.5
20 0.6666666666666666 0.0 sklearn alpha ridge, lasso 20 5.0
~~~
