<div dir="rtl">

# M15 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [events.csv](data/events.csv) | 200 | id,group,event |
| [measurements.csv](data/measurements.csv) | 40 | id,group,value |

این سطرهای ساختگی برای بازسازی خلاصه‌های درس ساخته شده‌اند. فایل‌های workshop نمونهٔ درس و فایل‌های module نمونهٔ بانک تمرین را دنبال می‌کنند. دو فایل رخداد و اندازه‌گیری، هر جا هر دو وجود دارند، دو مطالعهٔ جدا هستند. آن‌ها را با شناسه به هم پیوند ندهید.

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

### [M15_module.R](r/M15_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M15_module.R` را اجرا کنید.

```text
[1]  5.00  0.50  0.15  0.25  0.10  0.60 10.00  4.00
```

### [M15_workshop.R](r/M15_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M15_workshop.R` را اجرا کنید.

```text
L1: 0.5 0.4900662
L2: 0.1 1.5 1.714286
L3: 64 per group
```

### [M15_module.py](python/M15_module.py)

از پوشهٔ ماژول فرمان `python3 python/M15_module.py` را اجرا کنید.

```text
(5, 0.5, 0.15, 0.25, 0.1, 0.6, 10.0, 4.0)
```

### [M15_workshop.py](python/M15_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M15_workshop.py` را اجرا کنید.

```text
L1: 0.5 0.4900662251655629
L2: 0.09999999999999998 1.4999999999999998 1.7142857142857144
L3: 64 per group; power = 0.8014595579222541
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
events.csv 200 rows
  id group  event
A001     A      0
~~~

## محاسبهٔ دستی با دادهٔ events.csv

~~~text
python3 python/hand_check.py
left 0.3
right 0.2
result 0.09999999999999998
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/effect_check.R
L1: 0.5 0.4900662
L2: 0.1 1.5 1.714286
L3: 64 per group
   n mean sd   ss
1 20   54  8 1216
2 20   50  8 1216
        df     pooled      delta          d     approx          J    exact_g
38.0000000  8.0000000  4.0000000  0.5000000  0.9801325  0.9801104  0.4900552
[1] -1.121357  9.121357
attr(,"conf.level")
[1] 0.95
     event
group  0  1
    A 70 30
    B 80 20
        pa         pb         rd     points         rr   relative         or
 0.3000000  0.2000000  0.1000000 10.0000000  1.5000000 50.0000000  1.7142857
   reverse
 0.6666667
     effect       alpha      target       exact           n       total
  0.5000000   0.0500000   0.8000000  63.7656102  64.0000000 128.0000000
     before       power        loss       enrol
  0.7951683   0.8014596   0.1500000  76.0000000
     effect       alpha      target       exact           n       total
  0.2500000   0.0500000   0.8000000 252.1275018 253.0000000 506.0000000
     before       power        loss       enrol
  0.7998008   0.8013584   0.1500000 298.0000000
        logOR            SE      critical
    0.5389965     0.3318419     1.9599640     0.8945793     3.2850921
       odds_a        odds_b alternative_d      retained
    0.4285714     0.2500000     1.0000000     0.8500000
~~~
