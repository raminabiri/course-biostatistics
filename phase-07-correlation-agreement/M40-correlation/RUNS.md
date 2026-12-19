<div dir="rtl">

# M40 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M40_practice.csv](data/M40_practice.csv) | 60 | `id`، `group`، `age`، `marker_x`، `marker_y` |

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

### [M40_workshop.R](r/M40_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M40_workshop.R` را اجرا کنید.

```text
L1: 0.7855361 2.719256e-07 1.359628e-07
L2: 0.7662324 0.6123437
                 age    marker_x  marker_y
age       1.00000000 -0.02269955 0.1727993
marker_x -0.02269955  1.00000000 0.7855361
marker_y  0.17279934  0.78553609 1.0000000
L3: 0.7855361 0.2616443 2.909235 0.003623144
```

### [M40_workshop.py](python/M40_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M40_workshop.py` را اجرا کنید.

```text
L1: 0.7855360871888353 2.719255823856223e-07 1.3596279119281116e-07
L2: 0.7662323626252612 0.6123436645677189
[[ 1.         -0.02269955  0.17279934]
 [-0.02269955  1.          0.78553609]
 [ 0.17279934  0.78553609  1.        ]]
L3: 0.7855360871888353 0.2616443420787304 2.909234974384868 0.0036231443231750132
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M40_practice.csv 60 rows
 id group  age  marker_x  marker_y
  1     A   54        57        69
~~~

## محاسبهٔ دستی با دادهٔ M40_practice.csv

~~~text
python3 python/hand_check.py
left 57
right 43.733333333333334
result 13.266666666666666
~~~
