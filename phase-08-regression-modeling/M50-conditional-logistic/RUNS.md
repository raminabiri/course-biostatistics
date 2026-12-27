<div dir="rtl">

# M50 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M50_pairs.csv](data/M50_pairs.csv) | 4 | `case_exposed`، `control_exposed`، `pairs` |
| [M50_sets.csv](data/M50_sets.csv) | 36 | `set_id`، `case`، `exposed` |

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

### [M50_L1.R](r/M50_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M50_L1.R` را اجرا کنید.

```text
[1] 3.00000000 1.09861229 0.07681274
```

### [M50_L2.R](r/M50_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M50_L2.R` را اجرا کنید.

```text
[1] 1.386294 4.000000 1.386294
```

### [M50_L1.py](python/M50_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M50_L1.py` را اجرا کنید.

```text
3.0 1.0986122886681098 0.076812744140625
```

### [M50_L2.py](python/M50_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M50_L2.py` را اجرا کنید.

```text
12 1.3862943611198908 4.000000000000001
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M50_pairs.csv 4 rows
 case_exposed  control_exposed  pairs
            0                0     12
~~~

## محاسبهٔ دستی با دادهٔ M50_pairs.csv

~~~text
python3 python/hand_check.py
left 12
right 4
result 3.0
~~~

## بازسازی فرمول‌ها از سطرهای کارگاه

~~~text
Rscript --vanilla r/matched_check.R
      total        same           b           c           n           q
40.00000000 24.00000000 12.00000000  4.00000000 16.00000000  0.75000000
         OR    reversed       level       alpha       lower       upper
 3.00000000  0.33333333  0.95000000  0.05000000  0.47622918  0.92733796
     OR_low     OR_high        tail   two_sided
 0.90923198 12.76234447  0.03840637  0.07681274
             coef exp(coef)  se(coef)        z   Pr(>|z|)
exposure 1.098612         3 0.5773503 1.902852 0.05705982
            coef exp(coef)  se(coef)        z   Pr(>|z|)
exposed 1.386294         4 0.6123724 2.263809 0.02358585
        exp(coef) exp(-coef) lower .95 upper .95
exposed         4       0.25  1.204502  13.28349
  set_id case exposed weights      prob
1      1    1       1       4 0.6666667
2      1    0       0       1 0.1666667
3      1    0       0       1 0.1666667
   set_id case exposed weights      prob
34     12    1       0       1 0.1666667
35     12    0       1       4 0.6666667
36     12    0       0       1 0.1666667
        cases exposed_cases          null        fitted          beta
   12.0000000     8.0000000   -13.1833475   -10.4107587     1.3862944
           OR     null_prob    one_of_two      combined
    4.0000001     0.3333333     0.1666667     0.3333333
~~~

## شکل مجموعه‌های همسان

~~~text
python3 figures/sets.py
sets, exposed case fraction, odds ratio 12 0.6666666666666666 3.9999999999999996
~~~
