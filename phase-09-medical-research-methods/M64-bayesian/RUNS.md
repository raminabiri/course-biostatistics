<div dir="rtl">

# M64 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M64_L2.csv](data/M64_L2.csv) | 1 | `k`، `n` |
| [M64_densities.csv](data/M64_densities.csv) | 101 | `probability`، `prior`، `posterior` |
| [M64_response.csv](data/M64_response.csv) | 1 | `responded`، `total`، `prior_a`، `prior_b` |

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

## در اجرا چه دیدیم؟

در این نوبت کدهای زیر اجرا شدند. خروجی عددی هر برنامه زیر فرمان آن آمده است. عددها را با برچسب و ترتیب همان کد بخوانید. اجرای مستقیم Excel، SPSS و Prism تأیید نشده است.

### [M64_L1.R](r/M64_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M64_L1.R` را اجرا کنید.

```text
a         b      mean     lower     upper
9.0000000 5.0000000 0.6428571 0.3857383 0.8614207
```

### [M64_L2.R](r/M64_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M64_L2.R` را اجرا کنید.

```text
null alternative        BF10   posterior
 0.11718750  0.09090909  0.77575758  0.43686007
```

### [M64_L1.py](python/M64_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M64_L1.py` را اجرا کنید.

```text
9 5 0.6428571428571429 0.3857383382492947 0.8614206611098392
```

### [M64_L2.py](python/M64_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M64_L2.py` را اجرا کنید.

```text
0.1171875 0.09090909090909091 0.7757575757575758 0.4368600682593856
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M64_densities.csv 101 rows
 probability  prior  posterior
         0.0    0.0        0.0
~~~

## محاسبهٔ دستی با دادهٔ M64_densities.csv

~~~text
python3 python/hand_check.py
left 0.01
right 0.0
result 0.01
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/predictive.R
        s      mean     above      both      plug  marginal        bf posterior
2.0000000 0.6428571 0.8665771 0.4285714 0.4132653 0.1118881 0.9547786 0.4884331
    odds2
0.6563051
    seven   atleast
0.1968636 0.5100956
         s       mean      above       both       plug   marginal         bf
1.00000000 0.66666667 0.88671875 0.46153846 0.44444444 0.09090909 0.77575758
 posterior      odds2
0.43686007 0.60807601
    seven   atleast
0.1946042 0.5619195
         s       mean      above       both       plug   marginal         bf
10.0000000  0.5666667  0.7708708  0.3290323  0.3211111  0.1256515  1.0722258
 posterior      odds2
 0.5174271  0.6819795
    seven   atleast
0.1754577 0.3308631
                                                                 mean        sd
1.0000000 2.0000000 3.0000000 1.0000000 2.0000000 3.0000000 2.0000000 0.8944272
        t        df
5.4772256 5.0000000
       r    scale       bf
0.500000 1.581139 5.519343
        r     scale        bf
 1.000000  2.645751 20.239937
       r    scale       bf
 2.00000  5.00000 35.97983
    sigma       tau        mu        sd     above    future
1.0000000 1.0000000 1.7142857 0.3779645 0.9706091 0.7479821
~~~
