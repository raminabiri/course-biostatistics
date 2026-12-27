<div dir="rtl">

# M33 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [practice.csv](data/practice.csv) | 32 | `a`، `b`، `replicate`، `baseline`، `value` |
| [prism_art_ranks.csv](data/prism_art_ranks.csv) | 32 | `a`، `b`، `replicate`، `rank_a`، `rank_b`، `rank_ab` |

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

### [M33_workshop.R](r/M33_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M33_workshop.R` را اجرا کنید.

```text
L1 a 66.93532 6.617927e-09
L1 b 39.5938 8.363949e-07
L1 a:b 10.86706 0.002664021
L2: 14.49006 6.568182 0.6264205 0.0001409013 0.0103818 0.4286714
L3: 11.82073 0.003997912
Registered S3 method overwritten by 'lme4':
  method           from
  na.action.merMod car
Analysis of Variance of Aligned Rank Transformed Data

Table Type: Anova Table (Type III tests)
Model: No Repeated Measures (lm)
Response: art(value)

      Df Df.res F value     Pr(>F)
1 a    1     28  66.935 6.6179e-09 ***
2 b    1     28  39.594 8.3639e-07 ***
3 a:b  1     28  10.867   0.002664  **
---
Signif. codes:   0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
```

### [M33_workshop.py](python/M33_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M33_workshop.py` را اجرا کنید.

```text
L1 1 (np.float64(66.93532338308458), np.float64(6.6179269229598595e-09))
L1 2 (np.float64(39.5937984496124), np.float64(8.363949484780347e-07))
L1 3 (np.float64(10.867057922939525), np.float64(0.002664021452338598))
L2: [14.49005682  6.56818182  0.62642045] [1.40901316e-04 1.03817958e-02 4.28671363e-01]
L3: (np.float64(11.82073234270552), np.float64(0.0039979119841742055))
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
practice.csv 32 rows
 a  b  replicate  baseline  value
 0  0          1        24  27.24
~~~

## محاسبهٔ دستی با دادهٔ practice.csv

~~~text
python3 python/hand_check.py
left 29.884999999999998
right 28.045
result 1.8399999999999963
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/alignment.R
L1 a 66.93532 6.617927e-09
L1 b 39.5938 8.363949e-07
L1 a:b 10.86706 0.002664021
L2: 14.49006 6.568182 0.6264205 0.0001409013 0.0103818 0.4286714
L3: 11.82073 0.003997912

    0 1
  0 8 8
  1 8 8
    grand    mean_a    mean_b mean_cell
 30.24250  28.56000  28.95875  28.02625
  a b replicate baseline value        a     b interaction rA rI raw
1 0 0         1       24 27.24 -2.46875 -2.07    -0.03625  3 14   2
2 0 0         2       26 26.51 -3.19875 -2.80    -0.76625  1 11   1
3 0 0         3       25 28.75 -0.95875 -0.56     1.47375 11 26  11
4 0 0         4       27 28.02 -1.68875 -1.29     0.74375  8 21   6
         0        1
0 28.02625 29.09375
1 29.89125 33.95875
      0      1
0  7.25 13.125
1 17.25 28.375
Analysis of Variance Table

Response: r
          Df  Sum Sq Mean Sq F value    Pr(>F)
a          1 1275.13 1275.13 43.5541 3.705e-07 ***
b          1  578.00  578.00 19.7426 0.0001268 ***
a:b        1   55.12   55.12  1.8829 0.1808998
Residuals 28  819.75   29.28
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
 var ties
  88    0
  a b replicate baseline value  adjusted baseRank rank
1 0 0         1       24 27.24 -3.899703      1.5    2
2 0 0         2       26 26.51 -6.385587      5.5    1
3 0 0         3       25 28.75  1.357355      3.5    8
4 0 0         4       27 28.02 -3.128529      7.5    5
5 0 0         5       29 27.29 -6.614413     11.5    3
6 0 0         6       28 29.53  2.128529      9.5   11
   (Intercept) rank(baseline)
      5.342496       0.371471
  a  adjusted
1 0 -2.898217
2 1  2.898217
Analysis of Variance Table

Response: adjusted
          Df Sum Sq Mean Sq F value   Pr(>F)
a          1 134.40 134.395  11.821 0.003998 **
Residuals 14 159.17  11.369
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
                Estimate Std. Error  t value    Pr(>|t|)
(Intercept)    2.3705183  2.0489119 1.156965 0.268104471
rank(baseline) 0.3800855  0.1907545 1.992537 0.067739065
a1             5.7975107  1.7495941 3.313632 0.005598945
~~~
