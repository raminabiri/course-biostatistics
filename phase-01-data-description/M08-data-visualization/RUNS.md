<div dir="rtl">

# M08 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M08_followup.csv](data/M08_followup.csv) | 16 | `id`، `group`، `age`، `day0`، `day7`، `day14` |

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

### [M08_figures.R](r/M08_figures.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M08_figures.R` را اجرا کنید.

```text
null device
          1
null device
          1
null device
          1
[1] "A"
          age      day0
mean 49.50000 131.37500
sd   14.88048  12.70475
 day0  day7 day14
    8     7     8
[1] -8.75
[1] "B"
          age       day0
mean 50.87500 129.125000
sd   14.67201   7.567553
 day0  day7 day14
    8     8     7
[1] -2.571429
null device
          1
null device
          1
```

### [M08_module.R](r/M08_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M08_module.R` را اجرا کنید.

```text
[1] 9 6 1
    pairs    change
15.000000 -5.866667
```

### [M08_module.py](python/M08_module.py)

از پوشهٔ ماژول فرمان `python3 python/M08_module.py` را اجرا کنید.

```text
[9, 6, 1] 15 -5.866666666666666
```

### [M08_practice.py](python/M08_practice.py)

از پوشهٔ ماژول فرمان `python3 python/M08_practice.py` را اجرا کنید.

```text
A valid counts: [8, 7, 8]
age mean=49.50, SD=14.88
day0 mean=131.38, SD=12.70
B valid counts: [8, 8, 7]
age mean=50.88, SD=14.67
day0 mean=129.12, SD=7.57
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M08_followup.csv 16 rows
 id group  age  day0  day7  day14
  1     A   28   120 116.0  112.0
~~~

## محاسبهٔ دستی با دادهٔ M08_followup.csv

~~~text
python3 python/hand_check.py
left 112.0
right 120
result -8.0
~~~
