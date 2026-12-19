<div dir="rtl">

# M13 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [events.csv](data/events.csv) | 20 | id,group,event |
| [measurements.csv](data/measurements.csv) | 45 | id,group,value |

این سطرهای ساختگی برای بازسازی خلاصه‌های درس ساخته شده‌اند. فایل‌های workshop نمونهٔ درس و فایل‌های module نمونهٔ بانک تمرین را دنبال می‌کنند. دو فایل رخداد و اندازه‌گیری، هر جا هر دو وجود دارند، دو مطالعهٔ جدا هستند. آن‌ها را با شناسه به هم پیوند ندهید.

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

### [M13_module.R](r/M13_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M13_module.R` را اجرا کنید.

```text
[1]   2.0000000  95.8722029 104.1277971   0.6000000   0.4232036   0.7540937
[7]   5.0000000   2.8284271
```

### [M13_workshop.R](r/M13_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M13_workshop.R` را اجرا کنید.

```text
Wilson: 0.02786648 0.3010336
L1: 45.8722 54.1278
L2: 0.01234853 0.3169827
L3: -1.411357 9.411357
```

### [M13_module.py](python/M13_module.py)

از پوشهٔ ماژول فرمان `python3 python/M13_module.py` را اجرا کنید.

```text
(2.0, np.float64(95.87220287674396), np.float64(104.12779712325604), 0.6, np.float64(0.42320360253322475), np.float64(0.7540937188319815), 5, 2.8284271247461903)
```

### [M13_workshop.py](python/M13_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M13_workshop.py` را اجرا کنید.

```text
L1: (np.float64(45.87220287674395), np.float64(54.12779712325605))
L2: ConfidenceInterval(low=np.float64(0.012348527170294804), high=np.float64(0.3169827140190823)) ConfidenceInterval(low=np.float64(0.027866481213768224), high=np.float64(0.30103364522848725))
L3: (np.float64(-1.4113572533946215), np.float64(9.411357253394621))
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
events.csv 20 rows
  id group  event
A001     A      0
~~~

## محاسبهٔ دستی با دادهٔ events.csv

~~~text
python3 python/hand_check.py
left 2
right 20
result 0.1
~~~
