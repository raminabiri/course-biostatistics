<div dir="rtl">

# M47 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M47_practice.csv](data/M47_practice.csv) | 60 | `id`، `group`، `prior`، `hours`، `score` |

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

### [M47_workshop.R](r/M47_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M47_workshop.R` را اجرا کنید.

```text
(Intercept)           h
  54.664001    3.039702
(Intercept)           h       prior      groupB
 16.9189982   0.6898388   0.6323436   3.0578191
              Estimate Std. Error   t value     Pr(>|t|)
(Intercept) 17.6907031  2.1968080  8.052913 7.151404e-11
h            1.2237517  0.3269827  3.742558 4.369586e-04
groupB       2.2482500  0.8593806  2.616128 1.145830e-02
prior        0.6294631  0.0363298 17.326359 6.120779e-24
h:groupB    -0.7202641  0.3448454 -2.088658 4.138037e-02
       h   groupB    prior h:groupB
4.534668 1.257249 1.764563 3.874314
L3: 60 -9.575439 0.6169936 8.753366
 h:groupB
0.3629957
```

### [M47_workshop.py](python/M47_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M47_workshop.py` را اجرا کنید.

```text
L1: [54.66400098  3.03970161] [16.9189982   0.68983875  0.63234359  3.05781914]
L2: -0.7202640803425108 0.3448453882565325 0.0413803654829473 [np.float64(4.534668334098095), np.float64(1.257249473712235), np.float64(1.7645628594764866), np.float64(3.8743135953266843)]
L3: 60 -9.575439137945665 0.6169935777278694 8.753365533576469 0.36299573209864205
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M47_practice.csv 60 rows
 id group  prior  hours  score
  1     A     44   8.72  47.62
~~~

## محاسبهٔ دستی با دادهٔ M47_practice.csv

~~~text
python3 python/hand_check.py
left 47.62
right 44
result 3.6199999999999974
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/regression_check.R
(Intercept)           h
  54.664001    3.039702
(Intercept)           h       prior      groupB
 16.9189982   0.6898388   0.6323436   3.0578191
              Estimate Std. Error   t value     Pr(>|t|)
(Intercept) 17.6907031  2.1968080  8.052913 7.151404e-11
h            1.2237517  0.3269827  3.742558 4.369586e-04
groupB       2.2482500  0.8593806  2.616128 1.145830e-02
prior        0.6294631  0.0363298 17.326359 6.120779e-24
h:groupB    -0.7202641  0.3448454 -2.088658 4.138037e-02
       h   groupB    prior h:groupB
4.534668 1.257249 1.764563 3.874314
L3: 60 -9.575439 0.6169936 8.753366
 h:groupB
0.3629957
resid(lm(h ~ prior + group))
                   0.6898388
   h group prior hours   common      fit
1 -1     A    50     8 47.84634 47.94011
2  0     A    50     9 48.53618 49.16386
3  1     A    50    10 49.22602 50.38761
4 -1     B    50     8 50.90416 50.90862
5  0     B    50     9 51.59400 51.41211
6  1     B    50    10 52.28384 51.91560
   (Intercept)     h groupB prior h:groupB
1            1 -0.28      0    44     0.00
2            1 -1.68      1    58    -1.68
60           1 11.00      1    78    11.00
 (Intercept)        hours       groupB        prior hours:groupB
   6.6769377    1.2237517    8.7306267    0.6294631   -0.7202641
     max_gap       slopeB
1.421085e-14 5.034876e-01
        h    groupB     prior  h:groupB
0.7794767 0.2046129 0.4332874 0.7418898
          p           n     average         mse     sum_hat
 5.00000000 60.00000000  0.08333333  8.81131774  5.00000000
   id group prior hours score     h   fitted     resid        hat        cook
1   1     A    44  8.72 47.62 -0.28 45.04443  2.575571 0.06519068 0.011232477
2   2     B    58  7.32 57.30 -1.68 55.60195  1.698046 0.04265393 0.003045855
60 60     B    78 20.00 65.00 11.00 74.57544 -9.575439 0.61699358 8.753365534
     change deletion.60
   8.753366  -25.000727
~~~
