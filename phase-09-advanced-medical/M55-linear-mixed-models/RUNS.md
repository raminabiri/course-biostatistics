<div dir="rtl">

# M55 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M55_clusters.csv](data/M55_clusters.csv) | 12 | `class_id`، `group`، `y` |
| [M55_repeated.csv](data/M55_repeated.csv) | 18 | `id`، `time`، `y` |

## چگونه از همان داده در پنج برنامه شروع کنیم؟

**[Excel](../../phase-00-foundations/M01-data-and-variables/excel/START.md)** — کارپوشهٔ خالی را باز کنید. از Data → From Text/CSV پیش‌نمایش ستون‌ها را ببینید. پیش از Load، نوع شناسه‌های دارای صفر آغازین را Text بگذارید. اگر میانگین با درس نمی‌خواند، با COUNT شمار عددها را بررسی کنید. سلول خالی و صفر اثر یکسان ندارند.

**[SPSS](../../phase-00-foundations/M01-data-and-variables/spss/START.md)** — از File → Import Data → CSV نام ستون‌ها را از سطر اول بخوانید. در Variable View نوع عددها و کدهای گمشده را ببینید. پیش از تحلیل تازه، وضعیت Filter، Weight و Split File را بازبینی کنید. شمار موارد معتبر را در Output با گروه مورد بررسی بسنجید.

**[Prism](../../phase-00-foundations/M01-data-and-variables/prism/START.md)** — از File → New Project چیدمان معرفی‌شده در راهنمای همان بخش را انتخاب کنید. اگر جدول Column است، عنوان گروه را بالای ستون بگذارید. برای XY ترتیب هر جفت را نگه دارید. اگر جدول شمارهاست، درصدها را جای شمار نگذارید. در Results نام روش و شمار داده‌های واردشده را بخوانید.

**[R](../../phase-00-foundations/M01-data-and-variables/r/START.md)** — در RStudio از File → Open File کد را باز کنید. از Session → Set Working Directory پوشهٔ اجرای نوشته‌شده کنار کد را انتخاب کنید و Source را بزنید. خطای باز نشدن فایل را با دیدن مسیر جاری در getwd() پیگیری کنید.

**[Python](../../phase-00-foundations/M01-data-and-variables/python/START.md)** — فایل py را در ویرایشگر باز کنید. در Terminal از پوشهٔ نوشته‌شده کنار کد فرمان را اجرا کنید. در خطای ModuleNotFoundError نام بسته و محیط اجرا را بررسی کنید. اگر فایل پیدا نشد، مسیر پوشهٔ data را نسبت به محل اجرا بسنجید.

| بخش | Excel | SPSS | Prism | R | Python |
|---|---|---|---|---|---|
| L01 | [Excel](excel/L01.md) | [SPSS](spss/L01.md) | [Prism](prism/L01.md) | [R](r/L01.md) | [Python](python/L01.md) |
| L02 | [Excel](excel/L02.md) | [SPSS](spss/L02.md) | [Prism](prism/L02.md) | [R](r/L02.md) | [Python](python/L02.md) |
| L03 | [Excel](excel/L03.md) | [SPSS](spss/L03.md) | [Prism](prism/L03.md) | [R](r/L03.md) | [Python](python/L03.md) |

## در اجرا چه دیدیم؟

در این نوبت کدهای زیر اجرا شدند. خروجی عددی هر برنامه زیر فرمان آن آمده است. عددها را با برچسب و ترتیب همان کد بخوانید. اجرای مستقیم Excel، SPSS و Prism تأیید نشده است.

### [M55_L1.R](r/M55_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M55_L1.R` را اجرا کنید.

```text
(Intercept)        time
  34.583333    1.916667
id = pdLogChol(1)
            Variance    StdDev
(Intercept) 353.5146260 18.8019846
Residual      0.3560606  0.5967081
```

### [M55_L2.R](r/M55_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M55_L2.R` را اجرا کنید.

```text
(Intercept)           t
  36.500000    1.916667
id = pdDiag(t)
            Variance     StdDev
(Intercept) 3.535146e+02 1.880199e+01
t           1.634480e-09 4.042870e-05
Residual    3.560606e-01 5.967081e-01
```

### [M55_L3.R](r/M55_L3.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M55_L3.R` را اجرا کنید.

```text
Value Std.Error DF   t-value      p-value
(Intercept)    12  1.999990  8 6.0000300 0.0003233824
groupB          2  2.828413  2 0.7071103 0.5527846168
class_id = pdLogChol(1)
            Variance StdDev
(Intercept) 7.666586 2.768860
Residual    1.000002 1.000001
```

### [M55_L1.py](python/M55_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M55_L1.py` را اجرا کنید.

```text
34.583333333333336 1.9166666666666667 353.5146464646465 0.356060606060606
```

### [M55_L2.py](python/M55_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M55_L2.py` را اجرا کنید.

```text
[1.5, 2.0, 2.0, 2.0, 1.5, 2.5] 1.9166666666666667 0.14166666666666666 0.178030303030303
```

### [M55_L3.py](python/M55_L3.py)

از پوشهٔ ماژول فرمان `python3 python/M55_L3.py` را اجرا کنید.

```text
2.0 2.8284271247461903
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M55_clusters.csv 12 rows
 class_id group  y
        1     A  9
~~~

## محاسبهٔ دستی با دادهٔ M55_clusters.csv

~~~text
python3 python/hand_check.py
left 30
right 3
result 10.0
~~~
