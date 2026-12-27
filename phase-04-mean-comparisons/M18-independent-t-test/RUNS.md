<div dir="rtl">

# M18 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [long.csv](data/long.csv) | 16 | `group`، `value` |
| [values.csv](data/values.csv) | 8 | `A`، `B` |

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

### [M18_workshop.R](r/M18_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M18_workshop.R` را اجرا کنید.

```text
L1: 1.768441 13.70971
L2: 1.768441 0.09876122
L3: 0.04961045 -0.8340007 8.584001
```

### [M18_workshop.py](python/M18_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M18_workshop.py` را اجرا کنید.

```text
L1: 1.7684407292126758 13.709707350834009
L2: 1.7684407292126758 0.09876122316683364
L3: 0.049610446693747576 ConfidenceInterval(low=np.float64(-0.8340006835932074), high=np.float64(8.584000683593207))
```

</div>

## بازسازی شکل کارگاه

اجرای دوبارهٔ اسکریپت‌های R و Python از پوشهٔ ماژول انجام شد. خروجی شکل با `python3 figures/workshop.py` به دست آمد. هیچ نمونه‌گیری تصادفی در رسم انجام نمی‌شود.

~~~text
         mean       std  count
group
A      54.000  4.690416      8
B      50.125  4.051014      8
difference, SE 3.875 2.1911958574518815
TtestResult(statistic=np.float64(1.7684407292126758), pvalue=np.float64(0.09922089338749515), df=np.float64(13.709707350834009)) ConfidenceInterval(low=np.float64(-0.8340006835932074), high=np.float64(8.584000683593207)) 2.149055123292016
source rows 16
~~~
## دادهٔ واقعی زنبق و مقایسهٔ گونه‌ها
~~~text
python3 python/iris.py
                 count   mean       std
species
Iris-setosa         50  5.006  0.352490
Iris-versicolor     50  5.936  0.516171
Iris-virginica      50  6.588  0.635880
setosa - versicolor -0.9299999999999997 TtestResult(statistic=np.float64(-10.52098626754911), pvalue=np.float64(3.7467426139838634e-17), df=np.float64(86.53800179765497)) ConfidenceInterval(low=np.float64(-1.1057073727210804), high=np.float64(-0.7542926272789189))
all species F_onewayResult(statistic=np.float64(119.26450218450468), pvalue=np.float64(1.6696691907693826e-31))
~~~

## محاسبهٔ دستی با دادهٔ long.csv

~~~text
python3 python/hand_check.py
left 54.0
right 50.125
result 3.875
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/independent_check.R
L1: 1.768441 13.70971
L2: 1.768441 0.09876122
L3: 0.04961045 -0.8340007 8.584001
         n       mean   variance         sd         ss          v
  8.000000  54.000000  22.000000   4.690416 154.000000   2.750000
         n       mean   variance         sd         ss          v
  8.000000  50.125000  16.410714   4.051014 114.875000   2.051339

	Welch Two Sample t-test

data:  a and b
t = 1.7684, df = 13.71, p-value = 0.09922
alternative hypothesis: true difference in means is not equal to 0
95 percent confidence interval:
 -0.8340007  8.5840007
sample estimates:
mean of x mean of y
   54.000    50.125


	Two Sample t-test

data:  a and b
t = 1.7684, df = 14, p-value = 0.09876
alternative hypothesis: true difference in means is not equal to 0
95 percent confidence interval:
 -0.8246477  8.5746477
sample estimates:
mean of x mean of y
   54.000    50.125


	Welch Two Sample t-test

data:  a and b
t = 1.7684, df = 13.71, p-value = 0.04961
alternative hypothesis: true difference in means is greater than 0
95 percent confidence interval:
 0.009841974         Inf
sample estimates:
mean of x mean of y
   54.000    50.125


	Welch Two Sample t-test

data:  b and a
t = -1.7684, df = 13.71, p-value = 0.09922
alternative hypothesis: true difference in means is not equal to 0
95 percent confidence interval:
 -8.5840007  0.8340007
sample estimates:
mean of x mean of y
   50.125    54.000

                       pooled   student     welch
 8.000000  8.000000 19.205357  2.191196  2.191196
                       pooled   student     welch
 5.000000 20.000000 17.382764  2.084632  2.284849
                       pooled   student     welch
20.000000  5.000000 21.027950  2.292812  2.093357
       delta  allocations      extreme            p
3.875000e+00 1.287000e+04 1.430000e+03 1.111111e-01
critical     half    alpha
2.149055 4.709001 0.050000
~~~
