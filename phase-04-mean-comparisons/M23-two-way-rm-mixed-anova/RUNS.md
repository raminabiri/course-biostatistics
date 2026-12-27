<div dir="rtl">

# M23 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [condition-differences.csv](data/condition-differences.csv) | 36 | `id`، `time`، `condition_1_minus_0` |
| [practice.csv](data/practice.csv) | 72 | `id`، `group`، `time`، `condition`، `value` |
| [wide.csv](data/wide.csv) | 12 | `id`، `group`، `t0c0`، `t0c1`، `t1c0`، `t1c1`، `t2c0`، `t2c1` |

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

### [M23_workshop.R](r/M23_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M23_workshop.R` را اجرا کنید.

```text
L1: time by condition
               Df Sum Sq Mean Sq F value Pr(>F)
time:condition  2  17.85   8.926   4.153 0.0295 *
Residuals      22  47.28   2.149
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
L2: group 1 minus group 0 change

	Two Sample t-test

data:  wide$change[wide$group == 1] and wide$change[wide$group == 0]
t = 3.0275, df = 10, p-value = 0.01273
alternative hypothesis: true difference in means is not equal to 0
95 percent confidence interval:
 0.9021144 5.9312190
sample estimates:
mean of x mean of y
 6.916667  3.500000

L3: time by group in condition 0
           Df Sum Sq Mean Sq F value   Pr(>F)
time        2 163.18   81.59  30.469 8.49e-07 ***
group:time  2  17.93    8.97   3.348   0.0557 .
Residuals  20  53.56    2.68
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
```

### [M23_workshop.py](python/M23_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M23_workshop.py` را اجرا کنید.

```text
L1: F, degrees of freedom, P: (np.float64(4.152956381260094), 2, 22, np.float64(0.02950179444729357))
L2: Difference, t, degrees of freedom, P: 3.416666666666668 3.027500273528629 10.0 0.01273135995676373
L2: 95% CI: ConfidenceInterval(low=np.float64(0.9021143771590219), high=np.float64(5.931218956174314))
L3: F, degrees of freedom, P: (np.float64(3.348029045643155), 2, 20, np.float64(0.05569658529506635))
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
condition-differences.csv 36 rows
 id  time  condition_1_minus_0
  1     0                  4.5
~~~

## محاسبهٔ دستی با دادهٔ condition-differences.csv

~~~text
python3 python/hand_check.py
left 6.4
right 4.5
result 1.9000000000000004
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/contrasts.R
L1: time by condition
               Df Sum Sq Mean Sq F value Pr(>F)
time:condition  2  17.85   8.926   4.153 0.0295 *
Residuals      22  47.28   2.149
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
L2: group 1 minus group 0 change

	Two Sample t-test

data:  wide$change[wide$group == 1] and wide$change[wide$group == 0]
t = 3.0275, df = 10, p-value = 0.01273
alternative hypothesis: true difference in means is not equal to 0
95 percent confidence interval:
 0.9021144 5.9312190
sample estimates:
mean of x mean of y
 6.916667  3.500000

L3: time by group in condition 0
           Df Sum Sq Mean Sq F value   Pr(>F)
time        2 163.18   81.59  30.469 8.49e-07 ***
group:time  2  17.93    8.97   3.348   0.0557 .
Residuals  20  53.56    2.68
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
      start middle  end
 [1,]   4.5    6.4  2.8
 [2,]  -1.0    1.4  3.8
 [3,]   4.5    7.4  4.8
 [4,]  -1.0    2.4  5.8
 [5,]   4.5    2.9  6.8
 [6,]  -1.0    3.4  7.8
 [7,]   4.5    3.9  3.3
 [8,]   4.5    4.4  4.3
 [9,]   4.5    4.9 10.8
[10,]   4.5    5.4  6.3
[11,]   4.5    5.9  7.3
[12,]   4.5    6.4  2.8
   start   middle      end
3.125000 4.566667 5.550000
[1]  3.020833 10.083333 12.687500
       ss       err         F
35.703889 94.569444  4.152956
 [1] 6.5 2.0 3.0 4.0 5.0 0.5 9.0 4.5 5.5 6.5 7.5 8.5

	Welch Two Sample t-test

data:  change by group
t = -3.0275, df = 9.6007, p-value = 0.01331
alternative hypothesis: true difference in means between group 0 and group 1 is not equal to 0
95 percent confidence interval:
 -5.9454655 -0.8878678
sample estimates:
mean in group 0 mean in group 1
       3.500000        6.916667

       0        1
4.600000 3.041667
       linear       bend
[1,] 17.51042  0.4201389
[2,] 19.10417 34.4513889
[1] 17.93056 53.55556
Analysis of Variance Table

Response: I(t0c0 - 2 * t1c0 + t2c0)
              Df  Sum Sq Mean Sq F value Pr(>F)
factor(group)  1   2.521  2.5208   0.122 0.7342
Residuals     10 206.708 20.6708
~~~
