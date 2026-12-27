<div dir="rtl">

# M38 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M38_practice.csv](data/M38_practice.csv) | 240 | `id`، `stratum`، `group`، `success` |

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

### [M38_workshop.R](r/M38_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M38_workshop.R` را اجرا کنید.

```text
easy hard
A 0.90 0.40
B 0.95 0.45
        A         B
0.8166667 0.5333333
L2: 0.7260274 0.5010526 0.479038
L3: 0.2124803 0.6448303
```

### [M38_workshop.py](python/M38_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M38_workshop.py` را اجرا کنید.

```text
L1: [0.9 0.4] [0.95 0.45] 0.8166666666666667 0.5333333333333333
L2: 0.7260273972602739 0.5010526315789449 0.47903796982270985
L3: 0.21248031463912445 0.6448302660689645
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M38_practice.csv 240 rows
 id stratum group  success
  1    easy     A        1
~~~

## محاسبهٔ دستی با دادهٔ M38_practice.csv

~~~text
python3 python/hand_check.py
left 0.9
right 0.95
result -0.04999999999999993
~~~

## بازسازی فرمول‌ها از سطرهای کارگاه

~~~text
Rscript --vanilla r/strata_check.R
, , stratum = easy


group  1  0
    A 90 10
    B 19  1

, , stratum = hard


group  1  0
    A  8 12
    B 45 55


group  1  0
    A 98 22
    B 64 56
[1] 3.897727

	Mantel-Haenszel chi-squared test without continuity correction

data:  tab
Mantel-Haenszel X-squared = 0.50105, df = 1, p-value = 0.479
alternative hypothesis: true common odds ratio is not equal to 1
95 percent confidence interval:
 0.3021513 1.7445424
sample estimates:
common odds ratio
        0.7260274

           stratum
                  easy        hard
  odds       0.4736842  0.81481481
  expected  90.8333333  8.83333333
  variance   1.3993931  4.14449113
  residual  -0.8333333 -0.83333333
  ad         0.7500000  3.66666667
  bc         1.5833333  4.50000000
  fitted    90.4274262  7.54012734
  component  0.1589299  0.05355041
       bd         p
0.2124803 0.6448303
  easy hard
A 0.90 0.40
B 0.95 0.45
   A    B
0.65 0.70
 easy  hard
-0.05 -0.05
        A         B
0.8166667 0.5333333
~~~
