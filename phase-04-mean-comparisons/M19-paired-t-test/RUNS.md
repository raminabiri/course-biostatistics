<div dir="rtl">

# M19 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [values.csv](data/values.csv) | 8 | `before`، `after` |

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

### [M19_workshop.R](r/M19_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M19_workshop.R` را اجرا کنید.

```text
L1: -3.875 -11.05934
L2: 0.9910312 0.3503824
L3: 5.487829e-06 -4.703523 -3.046477
```

### [M19_workshop.py](python/M19_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M19_workshop.py` را اجرا کنید.

```text
L1: -3.875 -11.059344054196474
L2: 0.9910312089651149 0.35038244411336755
L3: 5.48782892123283e-06 ConfidenceInterval(low=np.float64(-4.703522824682822), high=np.float64(-3.046477175317178))
```

</div>
## بازاجرای دادهٔ ساختگی و شکل‌ها از پوشهٔ ماژول

فرمان‌ها از پوشهٔ ماژول

- `python3 python/M19_workshop.py`
- `Rscript --vanilla r/M19_workshop.R`
- `python3 figures/paired.py`

~~~text
L1: -3.875 -11.059344054196474
L2: 0.9910312089651149 0.35038244411336755
L3: 5.48782892123283e-06 ConfidenceInterval(low=np.float64(-4.703522824682822), high=np.float64(-3.046477175317178))
L1: -3.875 -11.05934 
L2: 0.9910312 0.3503824 
L3: 5.487829e-06 -4.703523 -3.046477 
before [47. 50. 51. 53. 55. 56. 59. 61.] after [45. 46. 48. 49. 50. 52. 54. 57.] d [-2. -4. -3. -4. -5. -4. -5. -4.]
sum, n, mean, SS -31.0 8 -3.875 6.875
SD SE t df p2 pLeft 0.9910312089651149 0.35038244411336755 -11.059344054196474 7 1.097565784246566e-05 5.48782892123283e-06
95% CI ConfidenceInterval(low=np.float64(-4.703522824682822), high=np.float64(-3.046477175317178)) critical 2.364624251592784 half width 0.828522824682822
reversed pairing mean, SD -3.875 8.708575412447532
half SE n 32
small [-2 -5 -1] -8 -2.6666666666666665 -1.5
~~~

## محاسبهٔ دستی با دادهٔ values.csv

~~~text
python3 python/hand_check.py
left 45
right 47
result -2
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/reasoning.R
L1: -3.875 -11.05934
L2: 0.9910312 0.3503824
L3: 5.487829e-06 -4.703523 -3.046477
     before after  d
[1,]     47    45 -2
[2,]     50    46 -4
[3,]     51    48 -3
[4,]     53    49 -4
[5,]     55    50 -5
[6,]     56    52 -4
[7,]     59    54 -5
[8,]     61    57 -4
         cov          var            p
1.871429e+01 9.821429e-01 1.097566e-05
~~~
