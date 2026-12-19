<div dir="rtl">

# M61 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M61_design.csv](data/M61_design.csv) | 2 | `difference`، `sd`، `alpha`، `power` |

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

### [M61_L1.R](r/M61_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M61_L1.R` را اجرا کنید.

```text
normal     exact ceil_normal ceil_exact
[1,]  62.79104  63.76561          63         64
[2,] 174.41955 175.38467         175        176
```

### [M61_L2.R](r/M61_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M61_L2.R` را اجرا کنید.

```text
proportion correlation       anova
  293.15129    84.92781    31.12903
```

### [M61_L3.R](r/M61_L3.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M61_L3.R` را اجرا کنید.

```text
events       total equivalence
   379.3517    950.0000    190.3077
```

### [M61_L1.py](python/M61_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M61_L1.py` را اجرا کنید.

```text
62.791037874792686 63
174.41954965220194 175
```

### [M61_L2.py](python/M61_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M61_L2.py` را اجرا کنید.

```text
293.15128550648694 84.9278111157752 294 85
```

### [M61_L3.py](python/M61_L3.py)

از پوشهٔ ماژول فرمان `python3 python/M61_L3.py` را اجرا کنید.

```text
379.3517295973811 950 190.30771890373276
```

</div>

## بازسازی شکل کارگاه

اجرای دوبارهٔ اسکریپت‌های R و Python از پوشهٔ ماژول انجام شد. خروجی شکل با `python3 figures/workshop.py` به دست آمد. هیچ نمونه‌گیری تصادفی در رسم انجام نمی‌شود.

~~~text
5 63
3 175
source rows 2
~~~

## محاسبهٔ دستی با دادهٔ M61_design.csv

~~~text
python3 python/hand_check.py
left 5
right 10
result 0.5
~~~
