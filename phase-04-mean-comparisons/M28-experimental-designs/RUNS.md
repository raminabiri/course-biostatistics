<div dir="rtl">

# M28 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [practice.csv](data/practice.csv) | 75 | `design`، `u`، `v`، `w`، `period`، `value` |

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

### [M28_workshop.R](r/M28_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M28_workshop.R` را اجرا کنید.

```text
L1 block:
Analysis of Variance Table

Response: value
          Df Sum Sq Mean Sq F value    Pr(>F)
factor(u)  4 519.07 129.767 29.7176 7.506e-05 ***
factor(w)  2  78.40  39.200  8.9771  0.009027 **
Residuals  8  34.93   4.367
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
L1 Latin:
Analysis of Variance Table

Response: value
          Df  Sum Sq Mean Sq F value    Pr(>F)
factor(u)  3  66.687  22.229  7.9037 0.0165908 *
factor(v)  3  33.688  11.229  3.9926 0.0703467 .
factor(w)  3 243.187  81.062 28.8222 0.0005829 ***
Residuals  6  16.875   2.812
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
L2: 9.618182 0.03617481 1.222222
L3: 2.6 0.0007341631
L3: period effect and treatment interval
period
   1.3
   2.5 %   97.5 %
1.467355 3.732645
```

### [M28_workshop.py](python/M28_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M28_workshop.py` را اجرا کنید.

```text
L1 block: (np.float64(8.97709923664121), np.float64(0.009026709423498314))
L1 Latin: (np.float64(28.82222222222216), np.float64(0.0005829123474364778))
L2: 9.61818181818183 0.03617480843166761 1.222222222222222
L3: 2.5999999999999988 0.0007341631270918828
L3: period effect 1.2999999999999985
L3: treatment 95% CI 1.4673551809952197 3.732644819004778
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
practice.csv 75 rows
design  u  v  w  period  value
 block  0  0  0       0   52.0
~~~

## محاسبهٔ دستی با دادهٔ practice.csv

~~~text
python3 python/hand_check.py
left 972.0
right 15
result 64.8
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/design_check.R
L1 block:
Analysis of Variance Table

Response: value
          Df Sum Sq Mean Sq F value    Pr(>F)
factor(u)  4 519.07 129.767 29.7176 7.506e-05 ***
factor(w)  2  78.40  39.200  8.9771  0.009027 **
Residuals  8  34.93   4.367
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
L1 Latin:
Analysis of Variance Table

Response: value
          Df  Sum Sq Mean Sq F value    Pr(>F)
factor(u)  3  66.687  22.229  7.9037 0.0165908 *
factor(v)  3  33.688  11.229  3.9926 0.0703467 .
factor(w)  3 243.187  81.062 28.8222 0.0005829 ***
Residuals  6  16.875   2.812
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
L2: 9.618182 0.03617481 1.222222
L3: 2.6 0.0007341631
L3: period effect and treatment interval
period
   1.3
   2.5 %   97.5 %
1.467355 3.732645
   w
u    0  1  2
  0 52 57 62
  1 57 63 62
  2 62 62 69
  3 67 68 69
  4 72 74 76

    0 1 2
  0 1 1 1
  1 1 1 1
  2 1 1 1
  3 1 1 1
  4 1 1 1
     grand        row     method      first prediction   residual        sse
  64.80000   57.00000   62.00000   52.00000   54.20000   -2.20000   34.93333
   v
u   0 1 2 3
  0 0 1 2 3
  1 1 2 3 0
  2 2 3 0 1
  3 3 0 1 2
   w
u    0  1  2  3
  0 43 48 53 58
  1 50 51 50 56
  2 47 54 52 59
  3 49 57 58 60

    0 1 2 3
  0 1 1 1 1
  1 1 1 1 1
  2 1 1 1 1
  3 1 1 1 1

    0 1 2 3
  0 1 1 1 1
  1 1 1 1 1
  2 1 1 1 1
  3 1 1 1 1
     grand        row     method      first prediction   residual        sse
   52.8125    50.5000    47.2500    43.0000    43.6250    -0.6250    16.8750
                    Df Sum Sq Mean Sq
factor(u)            1 88.167  88.167
factor(u):factor(v)  4 36.667   9.167
Residuals           18 77.000   4.278
   v
u   0 1 2
  0 4 4 4
  1 4 4 4
  u v value
1 0 0  42.0
2 1 0  46.0
3 0 1  45.0
4 1 1  47.5
5 0 2  44.0
6 1 2  49.0
  u    value
1 0 43.66667
2 1 47.50000
        t.t       df.df           p
-3.10131937  4.00000000  0.03617481
   u v design.0 w.0 value.0 design.1 w.1 value.1 change
56 0 0    cross   0    32.0    cross   1    36.7    4.7
58 1 1    cross   1    36.2    cross   0    32.9   -3.3
60 2 0    cross   0    31.9    cross   1    37.6    5.7
62 3 1    cross   1    36.1    cross   0    33.8   -2.3
64 4 0    cross   0    35.3    cross   1    38.5    3.2
66 5 1    cross   1    36.0    cross   0    34.7   -1.3
68 6 0    cross   0    35.2    cross   1    39.4    4.2
70 7 1    cross   1    39.4    cross   0    39.1   -0.3
72 8 0    cross   0    38.6    cross   1    40.3    1.7
74 9 1    cross   1    39.3    cross   0    40.0    0.7
   0    1
 3.9 -1.3
method.0   period       df
     2.6      1.3      8.0
  column     labs     rows subjects    level
   51.50     6.00    24.00    10.00     0.95
~~~
