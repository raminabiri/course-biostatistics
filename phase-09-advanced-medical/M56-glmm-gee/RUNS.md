<div dir="rtl">

# M56 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M56_binary.csv](data/M56_binary.csv) | 48 | `id`، `group`، `time`، `completed` |
| [M56_counts.csv](data/M56_counts.csv) | 16 | `id`، `group`، `time`، `exposure`، `events` |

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

### [M56_L1.R](r/M56_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M56_L1.R` را اجرا کنید.

```text
OR robust_se
3.3333333 0.5428619
```

### [M56_L2.R](r/M56_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M56_L2.R` را اجرا کنید.

```text
$independent
     [,1] [,2] [,3]
[1,]    1    0    0
[2,]    0    1    0
[3,]    0    0    1

$exchangeable
     [,1] [,2] [,3]
[1,]  1.0  0.4  0.4
[2,]  0.4  1.0  0.4
[3,]  0.4  0.4  1.0

$AR1
     [,1] [,2] [,3]
[1,] 1.00  0.4 0.16
[2,] 0.40  1.0 0.40
[3,] 0.16  0.4 1.00

[1] "independence"
              Estimate   Std.err     Wald   Pr(>|W|)
(Intercept) -0.6931472 0.3750000 3.416555 0.06454559
groupB       1.2039728 0.5428619 4.918748 0.02656676
[1] "exchangeable"
              Estimate   Std.err     Wald   Pr(>|W|)
(Intercept) -0.6931472 0.3750000 3.416555 0.06454559
groupB       1.2039728 0.5428619 4.918748 0.02656676
[1] "ar1"
              Estimate   Std.err     Wald   Pr(>|W|)
(Intercept) -0.7057436 0.3740356 3.560148 0.05918248
groupB       1.2165692 0.5425887 5.027269 0.02495121
```

### [M56_L3.R](r/M56_L3.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M56_L3.R` را اجرا کنید.

```text
IRR robust_se
2.0000000 0.3227486
```

### [M56_L1.py](python/M56_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M56_L1.py` را اجرا کنید.

```text
3.333333333333334 0.5428619291072768
```

### [M56_L2.py](python/M56_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M56_L2.py` را اجرا کنید.

```text
[[1, 0, 0], [0, 1, 0], [0, 0, 1]]
[[1, 0.4, 0.4], [0.4, 1, 0.4], [0.4, 0.4, 1]]
[[1.0, 0.4, 0.16000000000000003], [0.4, 1.0, 0.4], [0.16000000000000003, 0.4, 1.0]]
```

### [M56_L3.py](python/M56_L3.py)

از پوشهٔ ماژول فرمان `python3 python/M56_L3.py` را اجرا کنید.

```text
2.0 0.3227486121839514
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M56_binary.csv 48 rows
 id group  time  completed
A01     A     0          0
~~~

## محاسبهٔ دستی با دادهٔ M56_binary.csv

~~~text
python3 python/hand_check.py
left 7
right 16
result 0.4375
~~~
