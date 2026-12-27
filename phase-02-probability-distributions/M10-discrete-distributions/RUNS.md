<div dir="rtl">

# M10 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M10_draws.csv](data/M10_draws.csv) | 210 | `draw_id`، `item_1`، `item_2`، `item_3`، `item_4`، `marked_count`، `exactly_two` |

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

### [M10_module.R](r/M10_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M10_module.R` را اجرا کنید.

```text
[1] 0.2048000 0.1804470 0.1382400 0.2167183
```

### [M10_practice.R](r/M10_practice.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M10_practice.R` را اجرا کنید.

```text
L1: 0.2048 0.26272
L2: 0.1353353 0.25
L3: 0.3
```

### [M10_module.py](python/M10_module.py)

از پوشهٔ ماژول فرمان `python3 python/M10_module.py` را اجرا کنید.

```text
(0.2048000000000001, 0.1804470443154836, 0.13824, 0.21671826625386997)
```

### [M10_practice.py](python/M10_practice.py)

از پوشهٔ ماژول فرمان `python3 python/M10_practice.py` را اجرا کنید.

```text
L1: exactly two = 0.2048000000000001
L1: at least two = 0.26271999999999984
L2: zero calls = 0.1353352832366127
L2: one failure before the second success = 0.25
L3: two marked = 0.3
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M10_draws.csv 210 rows
 draw_id  item_1  item_2  item_3  item_4  marked_count  exactly_two
       1       1       2       3       4             3            0
~~~

## محاسبهٔ دستی با دادهٔ M10_draws.csv

~~~text
python3 python/hand_check.py
left 63
right 210
result 0.3
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/counts.R
[1] 0.2048000 0.1804470 0.1382400 0.2167183
L1: 0.2048 0.26272
L2: 0.1353353 0.25
L3: 0.3
  k ways     one    mass     cdf
1 0    1 0.32768 0.32768 0.32768
2 1    5 0.08192 0.40960 0.73728
3 2   10 0.02048 0.20480 0.94208
4 3   10 0.00512 0.05120 0.99328
5 4    5 0.00128 0.00640 0.99968
6 5    1 0.00032 0.00032 1.00000
   mean     var   right
1.00000 0.80000 0.05792
  k    poisson negative
1 0 0.13533528 0.250000
2 1 0.27067057 0.250000
3 2 0.27067057 0.187500
4 3 0.18044704 0.125000
5 4 0.09022352 0.078125
6 5 0.03608941 0.046875
 pois_tail    nb_tail      nbvar
0.05265302 0.10937500 4.00000000
     mu     var    ways       p
3.00000 7.50000 4.00000 0.13824
  k  fav        mass replacement
1 0 1365 0.281733746  0.31640625
2 1 2275 0.469556244  0.42187500
3 2 1050 0.216718266  0.21093750
4 3  150 0.030959752  0.04687500
5 4    5 0.001031992  0.00390625
       total        first       second  after_other         mean       binvar
4845.0000000    0.2500000    0.2105263    0.2631579    1.0000000    0.7500000
      hypvar
   0.6315789
~~~
