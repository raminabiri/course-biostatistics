<div dir="rtl">

# M35 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M35_practice.csv](data/M35_practice.csv) | 150 | `id`، `group`، `response` |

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

### [M35_workshop.R](r/M35_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M35_workshop.R` را اجرا کنید.

```text
L1: 4 0.04550026 3.24 0.07186064 2
L2 Fisher: 0.0713424
L3: 6.714286 0.1517795 6.713849 0.1518051 1.732051 0.09090909
```

### [M35_workshop.py](python/M35_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M35_workshop.py` را اجرا کنید.

```text
L1: 4.0 0.04550026389635857 3.24 0.07186063822585143 1.9999999999999996
L2: 2.25 0.0713424034882103 0.05688809477083548
L3: 6.7142857142857135 0.15177952226129712 6.713849055822016 0.1518050567037207 1.7320508075688772 0.0909090909090909
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M35_practice.csv 150 rows
 id group response
  1     A      yes
~~~

## محاسبهٔ دستی با دادهٔ M35_practice.csv

~~~text
python3 python/hand_check.py
left 30
right 50
result 0.6
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/table_check.R
L1: 4 0.04550026 3.24 0.07186064 2
L2 Fisher: 0.0713424
L3: 6.714286 0.1517795 6.713849 0.1518051 1.732051 0.09090909
          Sum
A   30 20  50
B   20 30  50
Sum 50 50 100
  [,1] [,2]
A   25   25
B   25   25
  [,1] [,2]
A    1    1
B    1    1
   A    B pool   se   OR
0.60 0.40 0.50 0.10 2.25
     tables    observed       lower       upper       total       df.df
51.00000000  0.02201539 20.00000000 30.00000000  0.07134240  1.00000000

      yes partial  no Sum
  A    30      12   8  50
  B    20      18  12  50
  C    25      10  15  50
  Sum  75      40  35 150

    yes  partial       no
  A  25 13.33333 11.66667
  B  25 13.33333 11.66667
  C  25 13.33333 11.66667

           yes    partial         no
  A 1.00000000 0.13333333 1.15238095
  B 1.00000000 1.63333333 0.00952381
  C 0.00000000 0.83333333 0.95238095

           yes    partial         no
  A  1.7320508 -0.5222330 -1.5015520
  B -1.7320508  1.8278154  0.1365047
  C  0.0000000 -1.3055824  1.3650473
    df.df         V
4.0000000 0.1496026
          Sum
    3 1 0   4
    0 2 2   4
    1 0 3   4
Sum 4 3 5  12
~~~

~~~text
python3 figures/conditional.py
observed, probability, sum in both tails 30 0.022015393458584692 0.0713424034882103
~~~
