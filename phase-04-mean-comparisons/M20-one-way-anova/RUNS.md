<div dir="rtl">

# M20 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [practice.csv](data/practice.csv) | 15 | `group`، `value` |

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

### [M20_workshop.R](r/M20_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M20_workshop.R` را اجرا کنید.

```text
L1:
            Df Sum Sq Mean Sq F value  Pr(>F)
group        2  196.9   98.47   10.66 0.00218 **
Residuals   12  110.8    9.23
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
L2:

	One-way analysis of means (not assuming equal variances)

data:  value and group
F = 9.2664, num df = 2.0000, denom df = 7.4434, p-value = 0.009547

Brown-Forsythe: 10.66426 0.00472002
L3 contrast: 8.8
  Tukey multiple comparisons of means
    95% family-wise confidence level

Fit: aov(formula = value ~ group, data = d)

$group
    diff        lwr       upr     p adj
B-A  3.4 -1.7271129  8.527113 0.2211334
C-A  8.8  3.6728871 13.927113 0.0016937
C-B  5.4  0.2728871 10.527113 0.0389065

[1] 0.102249807 0.001900489          NA 0.031507071
```

### [M20_workshop.py](python/M20_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M20_workshop.py` را اجرا کنید.

```text
L1: F_onewayResult(statistic=np.float64(10.664259927797833), pvalue=np.float64(0.002178669310387227))
L2 Welch: 9.266388696980004 0.00954656669407088
L2 Brown-Forsythe: 10.664259927797842 0.004720019755735587
L3 contrast: 8.800000000000004
Pairwise Group Comparisons (95.0% Confidence Interval)
Comparison  Statistic  p-value  Lower CI  Upper CI
 (0 - 1)     -3.400     0.221    -8.527     1.727
 (0 - 2)     -8.800     0.002   -13.927    -3.673
 (1 - 0)      3.400     0.221    -1.727     8.527
 (1 - 2)     -5.400     0.039   -10.527    -0.273
 (2 - 0)      8.800     0.002     3.673    13.927
 (2 - 1)      5.400     0.039     0.273    10.527
```

</div>

## بازسازی شکل کارگاه

اجرای دوبارهٔ اسکریپت‌های R و Python از پوشهٔ ماژول انجام شد. خروجی شکل با `python3 figures/workshop.py` به دست آمد. هیچ نمونه‌گیری تصادفی در رسم انجام نمی‌شود.

~~~text
       mean       sem
group
A      50.8  0.860233
B      54.2  1.157584
C      59.6  1.860108
source rows 15
~~~
## دادهٔ واقعی زنبق، اجرای کد مشترک
~~~text
python3 ../M18-independent-t-test/python/iris.py
                 count   mean       std
species
Iris-setosa         50  5.006  0.352490
Iris-versicolor     50  5.936  0.516171
Iris-virginica      50  6.588  0.635880
setosa - versicolor -0.9299999999999997 TtestResult(statistic=np.float64(-10.52098626754911), pvalue=np.float64(3.7467426139838634e-17), df=np.float64(86.53800179765497)) ConfidenceInterval(low=np.float64(-1.1057073727210804), high=np.float64(-0.7542926272789189))
all species F_onewayResult(statistic=np.float64(119.26450218450468), pvalue=np.float64(1.6696691907693826e-31))
~~~

## محاسبهٔ دستی با دادهٔ practice.csv

~~~text
python3 python/hand_check.py
left 59.6
right 50.8
result 8.800000000000004
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/anova_check.R
L1:
            Df Sum Sq Mean Sq F value  Pr(>F)
group        2  196.9   98.47   10.66 0.00218 **
Residuals   12  110.8    9.23
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
L2:

	One-way analysis of means (not assuming equal variances)

data:  value and group
F = 9.2664, num df = 2.0000, denom df = 7.4434, p-value = 0.009547

Brown-Forsythe: 10.66426 0.00472002
L3 contrast: 8.8
  Tukey multiple comparisons of means
    95% family-wise confidence level

Fit: aov(formula = value ~ group, data = d)

$group
    diff        lwr       upr     p adj
B-A  3.4 -1.7271129  8.527113 0.2211334
C-A  8.8  3.6728871 13.927113 0.0016937
C-B  5.4  0.2728871 10.527113 0.0389065

[1] 0.102249807 0.001900489          NA 0.031507071
  n    m   s2        ssb  ssw         w     share         v
A 5 50.8  3.7  82.688889 14.8 1.3513514 0.5662156  2.466667
B 5 54.2  6.7   2.222222 26.8 0.7462687 0.3126862  4.466667
C 5 59.6 17.3 112.022222 69.2 0.2890173 0.1210981 11.533333
          k           N       grand       first    within.A   between.A
  3.0000000  15.0000000  54.8666667  48.0000000  -2.8000000  -4.0666667
      total         ssb         ssw         sst         mse           F
 -6.8666667 196.9333333 110.8000000 307.7333333   9.2333333  10.6642599
       eta2          wm           h       welch         df2       bf_df
  0.6399480  52.9287968   0.3582594   9.2663887   7.4433964   8.5761869
     width.A         SE.A          t.C      raw_p.C     critical
5.1271129253 1.9218047074 4.5790292667 0.0006334963 3.7729289594
            A          B
B 0.102249807         NA
C 0.001900489 0.03150707
      A  B  C
[1,] 48 51 54
[2,] 53 57 65
~~~
