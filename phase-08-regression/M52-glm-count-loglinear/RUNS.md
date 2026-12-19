<div dir="rtl">

# M52 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M52_counts.csv](data/M52_counts.csv) | 10 | `id`، `events` |
| [M52_rates.csv](data/M52_rates.csv) | 6 | `group`، `exposure`، `events` |
| [M52_table.csv](data/M52_table.csv) | 8 | `stratum`، `a`، `b`، `count` |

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

### [M52_L1.R](r/M52_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M52_L1.R` را اجرا کنید.

```text
(Intercept)      groupB
        0.1         1.4
   1    2    3    4    5    6
10.0 12.0  8.0 28.0 22.4 19.6
```

### [M52_L2.R](r/M52_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M52_L2.R` را اجرا کنید.

```text
mean        variance            size   observed_zero    poisson_zero
      2.0000000       7.1111111       0.7826087       0.4000000       0.1353353
  inflated_zero     hurdle_zero conditional_one
      0.3515015       0.2500000       0.3130353
```

### [M52_L3.R](r/M52_L3.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M52_L3.R` را اجرا کنید.

```text
1  2  3  4  5  6  7  8
10 10 10 10 15 15 15 15
       G2        df         p
4.0271027 2.0000000 0.1335137
```

### [M52_L1.py](python/M52_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M52_L1.py` را اجرا کنید.

```text
{'A': 0.1, 'B': 0.14} 1.4000000000000001 0.336472236621213
```

### [M52_L2.py](python/M52_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M52_L2.py` را اجرا کنید.

```text
2 7.111111111111111 0.782608695652174 0.4 0.1353352832366127 0.3515014624274595 0.25 0.31303528549933135
```

### [M52_L3.py](python/M52_L3.py)

از پوشهٔ ماژول فرمان `python3 python/M52_L3.py` را اجرا کنید.

```text
4.027102710137775 2 0.13351367725131655
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M52_counts.csv 10 rows
 id  events
  1       0
~~~

## محاسبهٔ دستی با دادهٔ M52_counts.csv

~~~text
python3 python/hand_check.py
left 4
right 10
result 0.4
~~~
