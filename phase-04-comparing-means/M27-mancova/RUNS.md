<div dir="rtl">

# M27 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [practice.csv](data/practice.csv) | 32 | `a`، `b`، `replicate`، `baseline`، `y`، `z`، `y0`، `z0` |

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

### [M27_workshop.R](r/M27_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M27_workshop.R` را اجرا کنید.

```text
L1 adjusted predictions at 25:
         y        z
1 44.36607 26.07292
2 47.95536 24.05208
L1 effect A in B0:
        Df     Pillai   approx F     num Df     den Df     Pr(>F)
 1.0000000  0.5286702  6.7299403  2.0000000 12.0000000  0.0109635
L2 effect A:B:
         Df      Pillai    approx F      num Df      den Df      Pr(>F)
 1.00000000  0.09492353  1.36342720  2.00000000 26.00000000  0.27346930
L3 effect A:x:
         Df      Pillai    approx F      num Df      den Df      Pr(>F)
 1.00000000  0.09197532  1.26614567  2.00000000 25.00000000  0.29937853
                     y          z
(Intercept) 44.4241071 26.0461310
x            0.8517857  0.5327381
a1           3.8214286 -2.1279762
b1           2.3392857  1.7202381
a1:b1        1.3000000 -1.4000000
                      y          z
(Intercept) 44.43303571 25.9479167
x            0.83392857  0.7291667
a1           3.76785714 -1.5386905
b1           2.32142857  1.9166667
a1:b1        1.33571429 -1.7928571
x:a1         0.03571429 -0.3928571
```

### [M27_workshop.py](python/M27_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M27_workshop.py` را اجرا کنید.

```text
L1 adjusted predictions at 25: [[44.36607143 26.07291667]
 [47.95535714 24.05208333]]
L1 effect A in B0: {'Pillai': np.float64(0.5286702164948972), 'Wilks': np.float64(0.47132978350510274), 'Hotelling-Lawley': np.float64(1.1216567146751797), 'Roy': np.float64(1.1216567146751797), 'F': np.float64(6.729940288051078), 'df1': 2, 'df2': np.int32(12), 'p': np.float64(0.010963502075194588)}
L2 effect A:B: {'Pillai': np.float64(0.09492352891330813), 'Wilks': np.float64(0.9050764710866919), 'Hotelling-Lawley': np.float64(0.10487901513928094), 'Roy': np.float64(0.10487901513928094), 'F': np.float64(1.3634271968106522), 'df1': 2, 'df2': np.int32(26), 'p': np.float64(0.2734692963551011)}
L3 effect A:x: {'Pillai': np.float64(0.09197532152740788), 'Wilks': np.float64(0.908024678472592), 'Hotelling-Lawley': np.float64(0.10129165396927489), 'Roy': np.float64(0.10129165396927489), 'F': np.float64(1.266145674615936), 'df1': 2, 'df2': np.int32(25), 'p': np.float64(0.29937852908976864)}
Coefficients of A:x: [ 0.03571429 -0.39285714]
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
practice.csv 32 rows
 a  b  replicate  baseline    y    z   y0   z0
 0  0          0        22 39.9 22.0 40.4 22.2
~~~

## محاسبهٔ دستی با دادهٔ practice.csv

~~~text
python3 python/hand_check.py
left 27.0
right 25.0
result 2.0
~~~
