<div dir="rtl">

# M78 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M78_L1.csv](data/M78_L1.csv) | 6 | `group`، `score` |

## چگونه از همان داده در پنج برنامه شروع کنیم؟

**[Excel](../../phase-00-biostatistics-basics/M01-data-and-variables/excel/START.md)** — کارپوشهٔ خالی را باز کنید. از Data → From Text/CSV پیش‌نمایش ستون‌ها را ببینید. پیش از Load، نوع شناسه‌های دارای صفر آغازین را Text بگذارید. اگر میانگین با درس نمی‌خواند، با COUNT شمار عددها را بررسی کنید. سلول خالی و صفر اثر یکسان ندارند.

**[SPSS](../../phase-00-biostatistics-basics/M01-data-and-variables/spss/START.md)** — از File → Import Data → CSV نام ستون‌ها را از سطر اول بخوانید. در Variable View نوع عددها و کدهای گمشده را ببینید. پیش از تحلیل تازه، وضعیت Filter، Weight و Split File را بازبینی کنید. شمار موارد معتبر را در Output با گروه مورد بررسی بسنجید.

**[Prism](../../phase-00-biostatistics-basics/M01-data-and-variables/prism/START.md)** — از File → New Project چیدمان معرفی‌شده در راهنمای همان بخش را انتخاب کنید. اگر جدول Column است، عنوان گروه را بالای ستون بگذارید. برای XY ترتیب هر جفت را نگه دارید. اگر جدول شمارهاست، درصدها را جای شمار نگذارید. در Results نام روش و شمار داده‌های واردشده را بخوانید.

**[R](../../phase-00-biostatistics-basics/M01-data-and-variables/r/START.md)** — در RStudio از File → Open File کد را باز کنید. از Session → Set Working Directory پوشهٔ اجرای نوشته‌شده کنار کد را انتخاب کنید و Source را بزنید. خطای باز نشدن فایل را با دیدن مسیر جاری در getwd() پیگیری کنید.

**[Python](../../phase-00-biostatistics-basics/M01-data-and-variables/python/START.md)** — فایل py را در ویرایشگر باز کنید. در Terminal از پوشهٔ نوشته‌شده کنار کد فرمان را اجرا کنید. در خطای ModuleNotFoundError نام بسته و محیط اجرا را بررسی کنید. اگر فایل پیدا نشد، مسیر پوشهٔ data را نسبت به محل اجرا بسنجید.

| بخش | Excel | SPSS | Prism | R | Python |
|---|---|---|---|---|---|
| L01 | [Excel](excel/L01.md) | [SPSS](spss/L01.md) | [Prism](prism/L01.md) | [R](r/L01.md) | [Python](python/L01.md) |

## در اجرا چه دیدیم؟

در این نوبت کدهای زیر اجرا شدند. خروجی عددی هر برنامه زیر فرمان آن آمده است. عددها را با برچسب و ترتیب همان کد بخوانید. اجرای مستقیم Excel، SPSS و Prism تأیید نشده است.

### [M78_L1.R](r/M78_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M78_L1.R` را اجرا کنید.

```text
boundary canonical   inertia
     4.00      1.00      0.25
```

### [M78_L1.py](python/M78_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M78_L1.py` را اجرا کنید.

```text
4 1.0 0.25
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M78_L1.csv 6 rows
group  score
    A      1
~~~

## محاسبهٔ دستی با دادهٔ M78_L1.csv

~~~text
python3 python/hand_check.py
left 6.0
right 2.0
result 4.0
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/three_methods.R
 boundary canonical   inertia
     4.00      1.00      0.25
Call:
lda(group ~ score, data = d)

Prior probabilities of groups:
  A   B
0.5 0.5

Group means:
  score
A     2
B     6

Coefficients of linear discriminants:
      LD1
score   1
  score          A         B
1   3.5 0.88079708 0.1192029
2   4.0 0.50000000 0.5000000
3   5.0 0.01798621 0.9820138
  score          A          B
1   3.5 0.96727344 0.03272656
2   4.0 0.80000000 0.20000000
3   5.0 0.06826154 0.93173846
new_boundary
    4.346574
[1] A A A B B B
Levels: A B
     x1 x2 y1 y2
[1,]  1  3  2  4
[2,]  3  5  2  4
[3,]  2  7  4  6
[4,]  6  2  5  3
[5,]  5  4  6  1
[6,]  4  6  3  7
[7,]  7  8  8  8
[8,]  8  1  7  2
$cor
[1] 0.9183371 0.7991717

$xcoef
         [,1]        [,2]
x1 -0.1421293  0.07099047
x2 -0.1027892 -0.12113943

$ycoef
          [,1]        [,2]
y1 -0.14999727  0.07376157
y2 -0.07490932 -0.13537063

$xcenter
 x1  x2
4.5 4.5

$ycenter
   y1    y2
4.625 4.375

              [,1]         [,2]
[1,]  9.183371e-01 4.737963e-17
[2,] -1.050321e-16 7.991717e-01
     [,1] [,2]
[1,]   30   10
[2,]   10   30
     [,1] [,2]
[1,] 0.75 0.25
[2,] 0.25 0.75
      [,1]  [,2]
[1,]  0.25 -0.25
[2,] -0.25  0.25
[1] 0.5 0.0
~~~
