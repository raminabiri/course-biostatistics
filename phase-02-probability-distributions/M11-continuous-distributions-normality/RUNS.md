<div dir="rtl">

# M11 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M11_measurements.csv](data/M11_measurements.csv) | 16 | `value` |
| [M11_qq_pairs.csv](data/M11_qq_pairs.csv) | 16 | `normal_quantile`، `value` |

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

### [M11_module.R](r/M11_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M11_module.R` را اجرا کنید.

```text
[1]  0.8413447 10.0000000  0.3678794  2.2621572
```

### [M11_practice.R](r/M11_practice.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M11_practice.R` را اجرا کنید.

```text
L1: 0.02275013 124.6728
L2: 11.33148 0.1353353
L3: 2.262157 0.8282029 0.7973064
```

### [M11_qq.R](r/M11_qq.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M11_qq.R` را اجرا کنید.

```text
null device
          1
```

### [M11_module.py](python/M11_module.py)

از پوشهٔ ماژول فرمان `python3 python/M11_module.py` را اجرا کنید.

```text
(0.8413447460685429, 10.000000000000002, 0.36787944117144233, np.float64(2.262157162798205))
```

### [M11_practice.py](python/M11_practice.py)

از پوشهٔ ماژول فرمان `python3 python/M11_practice.py` را اجرا کنید.

```text
L1: upper tail = 0.022750131948179195
L1: percentile 95 = 124.67280440427209
L2: lognormal mean = 11.331484530668266
L2: exponential survival = 0.1353352832366127
L3: t percentile = 2.262157162798205
L3: chi-square probability = 0.8282028557032665
L3: F probability = 0.7973063575133491
```

</div>

## بازسازی شکل کارگاه

اجرای دوبارهٔ اسکریپت‌های R و Python از پوشهٔ ماژول انجام شد. خروجی شکل با `python3 figures/workshop.py` به دست آمد. هیچ نمونه‌گیری تصادفی در رسم انجام نمی‌شود.

~~~text
QQ slope, intercept 16.154777716949816 102.00000000000006
source rows 16
~~~

## محاسبهٔ دستی با دادهٔ M11_measurements.csv

~~~text
python3 python/hand_check.py
left 145
right 77
result 68
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/areas.R
[1]  0.8413447 10.0000000  0.3678794  2.2621572
  raw standard     density        cdf      upper
1  70       -2 0.003599398 0.02275013 0.97724987
2  85       -1 0.016131382 0.15865525 0.84134475
3 100        0 0.026596152 0.50000000 0.50000000
4 115        1 0.016131382 0.84134475 0.15865525
5 130        2 0.003599398 0.97724987 0.02275013
        band      rounded            q
  0.68268949   0.02659123 124.67280440
  median     mean      q95
10.00000 11.33148 22.76017
         S4          S6 conditional          S2      median
  0.3678794   0.2231302   0.6065307   0.6065307   2.7725887
   normal         t       chi         F
1.9599640 2.2621572 0.1717971 0.2026936
      values       p           q
 [1,]     77 0.03125 -1.86273187
 [2,]     82 0.09375 -1.31801090
 [3,]     87 0.15625 -1.00999017
 [4,]     89 0.21875 -0.77642176
 [5,]     93 0.28125 -0.57913216
 [6,]     96 0.34375 -0.40225007
 [7,]     98 0.40625 -0.23720211
 [8,]    100 0.46875 -0.07841241
 [9,]    101 0.53125  0.07841241
[10,]    103 0.59375  0.23720211
[11,]    105 0.65625  0.40225007
[12,]    107 0.71875  0.57913216
[13,]    111 0.78125  0.77642176
[14,]    116 0.84375  1.00999017
[15,]    122 0.90625  1.31801090
[16,]    145 0.96875  1.86273187
~~~

~~~text
python3 figures/tails.py

~~~
