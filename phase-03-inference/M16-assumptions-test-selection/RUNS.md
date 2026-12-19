<div dir="rtl">

# M16 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M16_groups.csv](data/M16_groups.csv) | 12 | `A`، `B` |
| [M16_long.csv](data/M16_long.csv) | 24 | `group`، `value` |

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
| L04 | [Excel](excel/L04.md) | [SPSS](spss/L04.md) | [Prism](prism/L04.md) | [R](r/L04.md) | [Python](python/L04.md) |

## در اجرا چه دیدیم؟

در این نوبت کدهای زیر اجرا شدند. خروجی عددی هر برنامه زیر فرمان آن آمده است. عددها را با برچسب و ترتیب همان کد بخوانید. اجرای مستقیم Excel، SPSS و Prism تأیید نشده است.

### [M16_module.R](r/M16_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M16_module.R` را اجرا کنید.

```text
[1] 1.333333 1.201850 9.000000 6.800000 3.500000
```

### [M16_workshop.R](r/M16_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M16_workshop.R` را اجرا کنید.

```text
L1: 0.8152566 0.01404242
L2: 1.285033 0.2691678 0.5525295
L3: 2.745626 2.41156
L4: 1.267538 0.2186469
null device
          1
```

### [M16_module.py](python/M16_module.py)

از پوشهٔ ماژول فرمان `python3 python/M16_module.py` را اجرا کنید.

```text
(1.3333333333333333, 1.2018504251546631, 9.0, 6.8, 3.5)
```

### [M16_workshop.py](python/M16_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M16_workshop.py` را اجرا کنید.

```text
L1: ShapiroResult(statistic=np.float64(0.8152565625060051), pvalue=np.float64(0.01404241830213512))
L2: LeveneResult(statistic=np.float64(1.285033112582782), pvalue=np.float64(0.2691677858172664)) BartlettResult(statistic=np.float64(0.3528051237144177), pvalue=np.float64(0.5525294967520289))
L3: 2.745625891934577 2.4115595184316527
L4: TtestResult(statistic=np.float64(1.2675382257313712), pvalue=np.float64(0.2186469159784443), df=np.float64(21.297705389188067))
```

</div>

## بازسازی شکل کارگاه

اجرای دوبارهٔ اسکریپت‌های R و Python از پوشهٔ ماژول انجام شد. خروجی شکل با `python3 figures/workshop.py` به دست آمد. هیچ نمونه‌گیری تصادفی در رسم انجام نمی‌شود.

~~~text
A    5.099020
B    6.126816
dtype: float64
source rows 12
~~~

## محاسبهٔ دستی با دادهٔ M16_groups.csv

~~~text
python3 python/hand_check.py
left 26.0
right 37.53787878787879
result 0.6926337033299697
~~~
