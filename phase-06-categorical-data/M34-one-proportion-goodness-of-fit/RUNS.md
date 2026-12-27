<div dir="rtl">

# M34 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M34_practice.csv](data/M34_practice.csv) | 100 | `id`، `on_time`، `route` |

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

### [M34_workshop.R](r/M34_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M34_workshop.R` را اجرا کنید.

```text
L1: 0.02844397 0.05688793
L2: 2 0.02275013 0.04550026
L3: 10.33333 2 0.005703549
Corrected P: 0.05743312
95% exact interval: 0.4972092 0.6967052
95% Wilson interval: 0.5020026 0.6905987
Exact multinomial Pearson tail: 0.005865473
```

### [M34_workshop.py](python/M34_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M34_workshop.py` را اجرا کنید.

```text
L1: 0.028443966820490444 0.05688793364098089
L2: 1.9999999999999996 0.022750131948179216 0.04550026389635843
L3: 10.333333333333332 2 0.0057035489980074025
Corrected P: 0.05743311963200361
95% exact interval: ConfidenceInterval(low=np.float64(0.4972091504223348), high=np.float64(0.6967052312971226))
95% Wilson interval: ConfidenceInterval(low=np.float64(0.5020025867910618), high=np.float64(0.6905987135675411))
Exact multinomial Pearson tail: 0.005865472835320122
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M34_practice.csv 100 rows
 id  on_time route
  1        0     A
~~~

## محاسبهٔ دستی با دادهٔ M34_practice.csv

~~~text
python3 python/hand_check.py
left 60
right 100
result 0.6
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/tails.R
L1: 0.02844397 0.05688793
L2: 2 0.02275013 0.04550026
L3: 10.33333 2 0.005703549
Corrected P: 0.05743312
95% exact interval: 0.4972092 0.6967052
95% Wilson interval: 0.5020026 0.6905987
Exact multinomial Pearson tail: 0.005865473
      mass     strict  inclusive       left
0.01084387 0.01760010 0.02844397 0.02844397
       k         mass
 [1,]  0 0.0282475249
 [2,]  1 0.1210608210
 [3,]  2 0.2334744405
 [4,]  3 0.2668279320
 [5,]  4 0.2001209490
 [6,]  5 0.1029193452
 [7,]  6 0.0367569090
 [8,]  7 0.0090016920
 [9,]  8 0.0014467005
[10,]  9 0.0001377810
[11,] 10 0.0000059049
       se0      sehat       z_cc
0.05000000 0.04898979 1.90000000
       mid       half      lower      upper
0.59630065 0.09429806 0.50200259 0.69059871
  obs expected      resid component
A  65       50  2.1213203 4.5000000
B  25       30 -0.9128709 0.8333333
C  10       20 -2.2360680 5.0000000
    patterns         mass
5.151000e+03 4.727661e-05
~~~
