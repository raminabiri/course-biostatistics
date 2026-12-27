<div dir="rtl">

# M14 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [measurements.csv](data/measurements.csv) | 25 | id,group,value |

این سطرهای ساختگی برای بازسازی خلاصه‌های درس ساخته شده‌اند. فایل‌های workshop نمونهٔ درس و فایل‌های module نمونهٔ بانک تمرین را دنبال می‌کنند. دو فایل رخداد و اندازه‌گیری، هر جا هر دو وجود دارند، دو مطالعهٔ جدا هستند. آن‌ها را با شناسه به هم پیوند ندهید.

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

### [M14_module.R](r/M14_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M14_module.R` را اجرا کنید.

```text
[1]   2.00000000   2.00000000  24.00000000   0.05693985  99.87220288
[6] 108.12779712
```

### [M14_workshop.R](r/M14_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M14_workshop.R` را اجرا کنید.

```text
L1: 2 24
L2: 0.02846992 0.05693985
L3: -0.1277971 8.127797
```

### [M14_module.py](python/M14_module.py)

از پوشهٔ ماژول فرمان `python3 python/M14_module.py` را اجرا کنید.

```text
(2.0, 2.0, 24, np.float64(0.05693984993659173), np.float64(99.87220287674396), np.float64(108.12779712325604))
```

### [M14_workshop.py](python/M14_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M14_workshop.py` را اجرا کنید.

```text
L1: 2.0 24
L2: 0.028469924968295864 0.05693984993659173
L3: -0.12779712325604908 8.127797123256048
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
measurements.csv 25 rows
  id group  value
A001     A     73
~~~

## محاسبهٔ دستی با دادهٔ measurements.csv

~~~text
python3 python/hand_check.py
left 54.0
right 50
result 4.0
~~~
## بازاجرای احتمال دوطرفهٔ کارگاه با مرجع ۵۰
~~~text
python3 figures/read_data.py
mean, SE, t, df, p 54.0 2.0 2.0 24 0.05693984993659173
95% CI ConfidenceInterval(low=np.float64(49.87220287674395), high=np.float64(58.12779712325605))
measurements.csv 25 rows
  id group  value
A001     A     73
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/decision_check.R
L1: 2 24
L2: 0.02846992 0.05693985
L3: -0.1277971 8.127797
         n        sum       mean         ss         sd     target       diff
        25       1350         54       2400         10         50          4
     first     second  first_dev second_dev         se
        73         39         19        -15          2
    alpha     level      tail critical1 critical2    margin
 0.050000  0.950000  0.025000  1.710882  2.063899  4.127797
     side
"greater"
          t          df           p       lower       upper
 2.00000000 24.00000000  0.02846992 50.57823584         Inf
  side
"less"
         t         df          p      lower      upper
 2.0000000 24.0000000  0.9715301       -Inf 57.4217642
       side
"two.sided"
          t          df           p       lower       upper
 2.00000000 24.00000000  0.05693985 49.87220288 58.12779712
  left_area  right_area split_after
 0.02846992  0.02846992  0.10000000
         shift   shifted_mean shifted_target
            50            104            100
         mu           t           p
50.00000000  2.00000000  0.05693985
        mu          t          p
52.0000000  1.0000000  0.3272869
mu  t  p
54  0  1
          mu            t            p
60.000000000 -3.000000000  0.006205737
~~~

~~~text
python3 figures/interval.py
49.87220287674395 58.12779712325605 0.049999999999999954 0.049999999999999954
~~~
