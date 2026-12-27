<div dir="rtl">

# M16 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M16_groups.csv](data/M16_groups.csv) | 12 | `A`، `B` |
| [M16_long.csv](data/M16_long.csv) | 24 | `group`، `value` |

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
| L04 | [Excel](excel/L04.md) | [SPSS](spss/L04.md) | [Prism](prism/L04.md) | [R](r/L04.md) | [Python](python/L04.md) |

## در اجرا چه دیدیم؟

در این نوبت کدهای زیر اجرا شدند. خروجی عددی هر برنامه زیر فرمان آن آمده است. عددها را با برچسب و ترتیب همان کد بخوانید. اجرای مستقیم Excel، SPSS و Prism تأیید نشده است.

### [M16_module.R](r/M16_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M16_module.R` را اجرا کنید.

```text
[1] 1.333333 1.201850 9.000000 6.800000 3.500000
```

### [M16_workshop.R](r/M16_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M16_workshop.R` را اجرا کنید.

```text
L1: 0.8152566 0.01404242
L2: 1.285033 0.2691678 0.5525295
L3: 2.745626 2.41156
L4: 1.267538 0.2186469
null device
          1
```

### [M16_module.py](python/M16_module.py)

از پوشهٔ ماژول فرمان `python3 python/M16_module.py` را اجرا کنید.

```text
(1.3333333333333333, 1.2018504251546631, 9.0, 6.8, 3.5)
```

### [M16_workshop.py](python/M16_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M16_workshop.py` را اجرا کنید.

```text
L1: ShapiroResult(statistic=np.float64(0.8152565625060051), pvalue=np.float64(0.01404241830213512))
L2: LeveneResult(statistic=np.float64(1.285033112582782), pvalue=np.float64(0.2691677858172664)) BartlettResult(statistic=np.float64(0.3528051237144177), pvalue=np.float64(0.5525294967520289))
L3: 2.745625891934577 2.4115595184316527
L4: TtestResult(statistic=np.float64(1.2675382257313712), pvalue=np.float64(0.2186469159784443), df=np.float64(21.297705389188067))
```

</div>

## بازسازی شکل کارگاه

اجرای دوبارهٔ اسکریپت‌های R و Python از پوشهٔ ماژول انجام شد. خروجی شکل با `python3 figures/workshop.py` به دست آمد. هیچ نمونه‌گیری تصادفی در رسم انجام نمی‌شود.

~~~text
A    5.099020
B    6.126816
dtype: float64
source rows 12
~~~

## محاسبهٔ دستی با دادهٔ M16_groups.csv

~~~text
python3 python/hand_check.py
left 26.0
right 37.53787878787879
result 0.6926337033299697
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/decisions.R
      rank          p          q  a  b
 [1,]    1 0.04166667 -1.7316644 48 43
 [2,]    2 0.12500000 -1.1503494 50 44
 [3,]    3 0.20833333 -0.8122178 51 46
 [4,]    4 0.29166667 -0.5485223 51 47
 [5,]    5 0.37500000 -0.3186394 52 48
 [6,]    6 0.45833333 -0.1046335 53 49
 [7,]    7 0.54166667  0.1046335 53 51
 [8,]    8 0.62500000  0.3186394 54 53
 [9,]    9 0.70833333  0.5485223 55 54
[10,]   10 0.79166667  0.8122178 56 56
[11,]   11 0.87500000  1.1503494 57 59
[12,]   12 0.95833333  1.7316644 68 63
               A         B
mean   54.000000 51.083333
median 53.000000 50.000000
var    26.000000 37.537879
sd      5.099020  6.126816
aad     3.166667  4.916667
mad     2.000000  4.000000
Analysis of Variance Table

Response: values
          Df  Sum Sq Mean Sq F value Pr(>F)
ind        1  18.375  18.375   1.285 0.2692
Residuals 22 314.583  14.299

	Bartlett test of homogeneity of variances

data:  d
Bartlett's K-squared = 0.35281, df = 1, p-value = 0.5525


	Welch Two Sample t-test

data:  a and b
t = 1.2675, df = 21.298, p-value = 0.2186
alternative hypothesis: true difference in means is not equal to 0
95 percent confidence interval:
 -1.864556  7.697889
sample estimates:
mean of x mean of y
 54.00000  51.08333

    index    absdev         Z
12.000000 14.000000  2.745626
      excluded     mean median
 [1,]       48 54.54545     53
 [2,]       50 54.36364     53
 [3,]       51 54.27273     53
 [4,]       51 54.27273     53
 [5,]       52 54.18182     53
 [6,]       53 54.09091     53
 [7,]       53 54.09091     53
 [8,]       54 54.00000     53
 [9,]       55 53.90909     53
[10,]       56 53.81818     53
[11,]       57 53.72727     53
[12,]       68 52.72727     53

	Welch Two Sample t-test

data:  a[-i] and b
t = 0.84506, df = 15.356, p-value = 0.411
alternative hypothesis: true difference in means is not equal to 0
95 percent confidence interval:
 -2.494108  5.781987
sample estimates:
mean of x mean of y
 52.72727  51.08333

       pair    reversed independent
   2.466441   10.672465    2.301048

	One Sample t-test

data:  c(2, -1, 3)
t = 1.1094, df = 2, p-value = 0.3828
alternative hypothesis: true mean is not equal to 0
95 percent confidence interval:
 -3.837812  6.504478
sample estimates:
mean of x
 1.333333

~~~
