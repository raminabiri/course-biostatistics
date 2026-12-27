<div dir="rtl">

# M22 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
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

### [M22_workshop.R](r/M22_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M22_workshop.R` را اجرا کنید.

```text
L1: Time

Error: id
          Df Sum Sq Mean Sq F value Pr(>F)
Residuals 11  951.1   86.46

Error: id:time
          Df Sum Sq Mean Sq F value  Pr(>F)
time       2 163.18   81.59   25.11 2.1e-06 ***
Residuals 22  71.49    3.25
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
L2: GG: 0.9045648 1.80913 19.90043 5.655069e-06
L3: paired comparisons
             p_raw       p_holm
T1-T0 2.758923e-03 5.517847e-03
T2-T0 2.291386e-05 6.874159e-05
T2-T1 5.736406e-03 5.736406e-03

	Paired t-test

data:  wide[, i[1]] and wide[, i[2]]
t = 6.9927, df = 11, p-value = 2.291e-05
alternative hypothesis: true mean difference is not equal to 0
95 percent confidence interval:
 3.568981 6.847685
sample estimates:
mean difference
       5.208333
```

### [M22_workshop.py](python/M22_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M22_workshop.py` را اجرا کنید.

```text
L1: Time: 25.109578395181604 2 22 2.096394160764438e-06
L2: GG: 0.9045648487849962 1.8091296975699924 19.900426673269916 5.655069176223554e-06
L3: paired comparisons
T1-T0: 2.375000, CI=(1.012789, 3.737211), P=0.0027589235, Holm=0.0055178469
T2-T0: 5.208333, CI=(3.568981, 6.847685), P=2.2913863e-05, Holm=6.874159e-05
T2-T1: 2.833333, CI=(1.009211, 4.657456), P=0.0057364057, Holm=0.0057364057
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
practice.csv 72 rows
 id  group  time  condition  value
  1      0     0          0   41.2
~~~

## محاسبهٔ دستی با دادهٔ practice.csv

~~~text
python3 python/hand_check.py
left 45.7
right 41.2
result 4.5
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/contrasts.R
L1: Time

Error: id
          Df Sum Sq Mean Sq F value Pr(>F)
Residuals 11  951.1   86.46

Error: id:time
          Df Sum Sq Mean Sq F value  Pr(>F)
time       2 163.18   81.59   25.11 2.1e-06 ***
Residuals 22  71.49    3.25
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
L2: GG: 0.9045648 1.80913 19.90043 5.655069e-06
L3: paired comparisons
             p_raw       p_holm
T1-T0 2.758923e-03 5.517847e-03
T2-T0 2.291386e-05 6.874159e-05
T2-T1 5.736406e-03 5.736406e-03

	Paired t-test

data:  wide[, i[1]] and wide[, i[2]]
t = 6.9927, df = 11, p-value = 2.291e-05
alternative hypothesis: true mean difference is not equal to 0
95 percent confidence interval:
 3.568981 6.847685
sample estimates:
mean difference
       5.208333

       0        1        2
48.80000 51.17500 54.00833
     overall individual.1
    51.32778     43.53333
   time
id           0          1          2
  1  0.1944444 -1.6805556  1.4861111
  2  1.5277778  0.1527778 -1.6805556
  3  1.0277778  0.1527778 -1.1805556
       id      time     error
951.06556 163.18056  71.48611
       total partial.time general.time
1185.7322222    0.6953717    0.1376201
   T1-T0 T2-T0 T2-T1
1    0.5   6.5   6.0
2    1.0   2.0   1.0
3    1.5   3.0   1.5
4    2.0   4.0   2.0
5    2.5   5.0   2.5
6    3.0   0.5  -2.5
7    4.5   9.0   4.5
8   -0.5   4.5   5.0
9    5.5   5.5   0.0
10   0.5   6.5   6.0
11   6.5   7.5   1.0
12   1.5   8.5   7.0
   T1-T0    T2-T0    T2-T1
4.596591 6.657197 8.242424
           u          v
u  2.2982955 -0.4576157
v -0.4576157  4.2004419
[1] 4.304808 2.193929
      estimate        se          raw         holm
T1-T0 2.375000 0.6189097 2.758923e-03 5.517847e-03
T2-T0 5.208333 0.7448264 2.291386e-05 6.874159e-05
T2-T1 2.833333 0.8287754 5.736406e-03 5.736406e-03
                     multiplied     monotone
T2-T0 2.291386e-05 6.874159e-05 6.874159e-05
T1-T0 2.758923e-03 5.517847e-03 5.517847e-03
T2-T1 5.736406e-03 5.736406e-03 5.736406e-03
~~~
