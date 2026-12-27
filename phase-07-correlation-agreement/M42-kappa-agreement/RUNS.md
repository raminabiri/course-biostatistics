<div dir="rtl">

# M42 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M42_multiple.csv](data/M42_multiple.csv) | 60 | `id`، `rater_a`، `rater_b`، `rater_c` |
| [M42_two.csv](data/M42_two.csv) | 100 | `id`، `rater_a`، `rater_b` |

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

### [M42_workshop.R](r/M42_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M42_workshop.R` را اجرا کنید.

```text
observed expected     kappa
simple       0.760   0.3352 0.6389892
linear       0.870   0.5528 0.7093023
quadratic    0.925   0.6616 0.7783688
L3: 62 37 81 0.7611111 0.6247455 0.6495676
```

### [M42_workshop.py](python/M42_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M42_workshop.py` را اجرا کنید.

```text
simple 0.76 0.33520000000000005 0.6389891696750902
linear 0.8700000000000001 0.5528 0.7093023255813956
quadratic 0.925 0.6616000000000001 0.7783687943262412
L3: [62 37 81] 0.7611111111111112 0.624745466886454 0.64956761896138
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M42_multiple.csv 60 rows
 id  rater_a  rater_b  rater_c
  1        2        2        2
~~~

## محاسبهٔ دستی با دادهٔ M42_multiple.csv

~~~text
python3 python/hand_check.py
left 44
right 60
result 0.7333333333333333
~~~
## وارسی شمار جفت‌ها و وزن‌ها
~~~text
python3 python/pairs.py
rater_b   0   1   2
rater_a
0        25   6   1
1         4  21   7
2         1   5  30
n, rows, columns, diagonal expected 100 [32 32 36] [30 32 38] [ 9.6  10.24 13.68]
actual, excess, room, kappa 76 42.480000000000004 66.48 0.6389891696750902
gap counts {0: 76, 1: 22, 2: 2}
linear agreement credits 87.0
quadratic agreement credits 92.5
three-rater file, pairwise agreement
a b 44 60
a c 47 60
b c 46 60
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/reasoning.R
          observed expected     kappa
simple       0.760   0.3352 0.6389892
linear       0.870   0.5528 0.7093023
quadratic    0.925   0.6616 0.7783688
L3: 62 37 81 0.7611111 0.6247455 0.6495676
       rater_b
rater_a  0  1  2
      0 25  6  1
      1  4 21  7
      2  1  5 30
      0      1      2
0 0.096 0.1024 0.1216
1 0.096 0.1024 0.1216
2 0.108 0.1152 0.1368
     [,1] [,2] [,3]
[1,]    0    0    3
[2,]    3    0    0
[3,]    0    0    3
[4,]    0    0    3
[5,]    0    0    3
[6,]    3    0    0
[1] 0.3633951 0.3183025
~~~
