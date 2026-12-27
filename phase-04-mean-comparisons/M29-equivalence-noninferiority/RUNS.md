<div dir="rtl">

# M29 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [means.csv](data/means.csv) | 40 | `id`، `group_id`، `value` |
| [proportions.csv](data/proportions.csv) | 400 | `id`، `group_id`، `response` |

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

### [M29_workshop.R](r/M29_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M29_workshop.R` را اجرا کنید.

```text
L1: CI inside margins: TRUE
L2: means
     estimate            se       p_lower       p_upper        p_tost
 0.4000000000  0.6000000005  0.0001411953  0.0055957997  0.0055957997
           lo            hi
-0.6115726770  1.4115726770
L3: proportions, unpooled Wald approximation
    estimate           se      p_lower      p_upper       p_tost           lo
 0.030000000  0.049553002  0.001234717  0.034667005  0.034667005 -0.051507435
          hi
 0.111507435
```

### [M29_workshop.py](python/M29_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M29_workshop.py` را اجرا کنید.

```text
L1: CI inside margins: True
L2: means: {'estimate': np.float64(0.3999999999999986), 'se': np.float64(0.6000000005154591), 'p_lower': np.float64(0.00014119529214944205), 'p_upper': np.float64(0.005595799676894985), 'p_tost': np.float64(0.005595799676894985), 'lo': np.float64(-0.6115726769690844), 'hi': np.float64(1.4115726769690815)}
L3: proportions, unpooled Wald approximation: {'estimate': np.float64(0.030000000000000027), 'se': np.float64(0.0495530019272294), 'p_lower': np.float64(0.0012347172643908436), 'p_upper': np.float64(0.03466700544498579), 'p_tost': np.float64(0.03466700544498579), 'lo': np.float64(-0.05150743494633654), 'hi': np.float64(0.1115074349463366)}
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
means.csv 40 rows
 id  group_id     value
  1         1 50.640128
~~~

## محاسبهٔ دستی با دادهٔ means.csv

~~~text
python3 python/hand_check.py
left 50.400000000000006
right 50.00000000000001
result 0.3999999999999986
~~~

## کنترل مرزها، ترتیب گروه و سطح بازه

~~~text
Rscript --vanilla r/bounds.R
   n1    n0    m1    m0    v1    v0    se df.df
 20.0  20.0  50.4  50.0   3.6   3.6   0.6  38.0
critical     half
1.685954 1.011573
            t                           t
 3.9999999966  0.0001411953 -2.6666666644  0.0055957997
[1] -0.6115727  1.4115727
attr(,"conf.level")
[1] 0.9
[1] 0.5090129
   v
      0   1
  0 116  84
  1 110  90
           d           se           z1           z2           pL           pU
 0.030000000  0.049553002  3.027061816 -1.816237090  0.001234717  0.034667005
[1] -0.05150743  0.11150743
[1] -0.0671221  0.1271221
~~~
