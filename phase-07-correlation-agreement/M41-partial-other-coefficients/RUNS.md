<div dir="rtl">

# M41 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M41_practice.csv](data/M41_practice.csv) | 60 | `id`، `age`، `marker_x`، `marker_y` |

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

### [M41_L1.R](r/M41_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M41_L1.R` را اجرا کنید.

```text
0.7935761 0.2409004 0.1361198 0.01852861 0.06606673
```

### [M41_L2.R](r/M41_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M41_L2.R` را اجرا کنید.

```text
Warning message:
In chisq.test(tab) : Chi-squared approximation may be incorrect
       k
h       FALSE TRUE
  FALSE    23    2
  TRUE     12   23
           yb
xb          [-Inf,55) [55,75) [75, Inf)
  [-Inf,45)        14       0         0
  [45,65)           8      18         2
  [65, Inf)         0      10         8
       pb  biserial       phi         V         C       eta
0.6812341 0.8607051 0.5771429 0.6007408 0.6474607 0.7676913
```

### [M41_L3.R](r/M41_L3.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M41_L3.R` را اجرا کنید.

```text
tetrachoric  polychoric
  0.8277596   0.8924457
```

### [M41_L1.py](python/M41_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M41_L1.py` را اجرا کنید.

```text
0.7935761206136223 0.24090040543587526 0.1361198456015973 0.018528612366602727 0.06606673306714952
```

### [M41_L2.py](python/M41_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M41_L2.py` را اجرا کنید.

```text
[[23  2]
 [12 23]] [[14  0  0]
 [ 8 18  2]
 [ 0 10  8]]
0.6812340532235261 0.8607050735402557 0.5771428571428577 0.6007407987793727 0.6474607118104099 0.7676913121085941
```

### [M41_L3.py](python/M41_L3.py)

از پوشهٔ ماژول فرمان `python3 python/M41_L3.py` را اجرا کنید.

```text
tetrachoric, polychoric: (np.float64(0.8277608338754522), np.float64(0.8924470748880983))
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M41_practice.csv 60 rows
 id  age  marker_x  marker_y
  1   55     61.96     64.65
~~~

## محاسبهٔ دستی با دادهٔ M41_practice.csv

~~~text
python3 python/hand_check.py
left 64.65
right 62.14666666666667
result 2.5033333333333374
~~~
