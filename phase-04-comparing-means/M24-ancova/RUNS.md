<div dir="rtl">

# M24 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [change.csv](data/change.csv) | 12 | `a`، `baseline`، `change` |
| [practice.csv](data/practice.csv) | 24 | `a`، `b`، `replicate`، `baseline`، `value` |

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

### [M24_workshop.R](r/M24_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M24_workshop.R` را اجرا کنید.

```text
L1: adjusted means at baseline 24
       1        2
48.94286 51.28571
    2.5 %    97.5 %
0.6718151 4.0138992
Analysis of Variance Table

Model 1: value ~ a + x
Model 2: value ~ a * x
  Res.Df    RSS Df  Sum of Sq  F Pr(>F)
1      9 10.971
2      8 10.971  1 1.7764e-15  0      1
L2: A by B, then comparison of slopes
Analysis of Variance Table

Model 1: value ~ a + b + x
Model 2: value ~ a * b + x
  Res.Df    RSS Df Sum of Sq      F Pr(>F)
1     20 23.158
2     19 21.943  1     1.215 1.0521 0.3179
Analysis of Variance Table

Model 1: value ~ a * b + x
Model 2: value ~ a * b * x
  Res.Df    RSS Df Sum of Sq  F Pr(>F)
1     19 21.943
2     16 21.943  3         0  0      1
L3: difference in change adjusted at baseline 24
Analysis of Variance Table

Model 1: change ~ x
Model 2: change ~ x + a
  Res.Df    RSS Df Sum of Sq      F Pr(>F)
1     10 22.289
2      9 17.638  1    4.6509 2.3732 0.1578
       a
1.442857
     2.5 %     97.5 %
-0.6759022  3.5616165
```

### [M24_workshop.py](python/M24_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M24_workshop.py` را اجرا کنید.

```text
L1: adjusted means 48.942857142857136 51.285714285714285
L1: difference CI (np.float64(0.6718150533475196), np.float64(4.013899232366772))
L1: slope test (np.float64(0.0), np.float64(1.0))
L2: A by B (np.float64(1.052050781250012), np.float64(0.3179174633419253))
L2: slopes (np.float64(6.044547578514747e-15), np.float64(1.0))
L3: change (np.float64(2.373170465511694), np.float64(0.15782360962752623))
L3: difference and CI 1.4428571428571428 (np.float64(-0.6759022481861068), np.float64(3.5616165339003922))
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
change.csv 12 rows
 a  baseline  change
 0      20.0    -0.2
~~~

## محاسبهٔ دستی با دادهٔ change.csv

~~~text
python3 python/hand_check.py
left 20.0
right -0.2
result 19.8
~~~
