<div dir="rtl">

# M17 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [values.csv](data/values.csv) | 8 | `value` |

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

### [M17_workshop.R](r/M17_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M17_workshop.R` را اجرا کنید.

```text
n      mean        sd        se
 8.000000 54.000000  4.690416  1.658312
         t         df      p_two
2.41209076 7.00000000 0.04663059
        z  pz_right    pz_two
1.4142136 0.0786496 0.1572992
 pt_right   pt_left
0.0233153 0.9766847
                     [,1]      [,2]
mean_ci       50.07871429 57.921286
difference_ci  0.07871429  7.921286
```

### [M17_workshop.py](python/M17_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M17_workshop.py` را اجرا کنید.

```text
L1: N=8, mean=54.000000, SD=4.690416, SE=1.658312
t=2.412091, df=7, p_two=0.046631
L2: z=1.414214, p_right=0.078650, p_two=0.157299
L3: p_right=0.023315, p_left=0.976685
mean_ci=[50.078714, 57.921286]
difference_ci=[0.078714, 7.921286]
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
values.csv 8 rows
 value
    47
~~~

## محاسبهٔ دستی با دادهٔ values.csv

~~~text
python3 python/hand_check.py
left 4.69041575982343
right 2.8284271247461903
result 1.6583123951777
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/reasoning.R
        n      mean        sd        se
 8.000000 54.000000  4.690416  1.658312
         t         df      p_two
2.41209076 7.00000000 0.04663059
        z  pz_right    pz_two
1.4142136 0.0786496 0.1572992
 pt_right   pt_left
0.0233153 0.9766847
                     [,1]      [,2]
mean_ci       50.07871429 57.921286
difference_ci  0.07871429  7.921286
[1] 47 50 51 53 55 56 59 61
   delta  seKnown
4.000000 2.828427
~~~
