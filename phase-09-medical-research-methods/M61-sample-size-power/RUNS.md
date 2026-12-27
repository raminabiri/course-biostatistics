<div dir="rtl">

# M61 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M61_design.csv](data/M61_design.csv) | 2 | `difference`، `sd`، `alpha`، `power` |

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

### [M61_L1.R](r/M61_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M61_L1.R` را اجرا کنید.

```text
normal     exact ceil_normal ceil_exact
[1,]  62.79104  63.76561          63         64
[2,] 174.41955 175.38467         175        176
```

### [M61_L2.R](r/M61_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M61_L2.R` را اجرا کنید.

```text
proportion correlation       anova
  293.15129    84.92781    31.12903
```

### [M61_L3.R](r/M61_L3.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M61_L3.R` را اجرا کنید.

```text
events       total equivalence
   379.3517    950.0000    190.3077
```

### [M61_L1.py](python/M61_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M61_L1.py` را اجرا کنید.

```text
62.791037874792686 63
174.41954965220194 175
```

### [M61_L2.py](python/M61_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M61_L2.py` را اجرا کنید.

```text
293.15128550648694 84.9278111157752 294 85
```

### [M61_L3.py](python/M61_L3.py)

از پوشهٔ ماژول فرمان `python3 python/M61_L3.py` را اجرا کنید.

```text
379.3517295973811 950 190.30771890373276
```

</div>

## بازسازی شکل کارگاه

اجرای دوبارهٔ اسکریپت‌های R و Python از پوشهٔ ماژول انجام شد. خروجی شکل با `python3 figures/workshop.py` به دست آمد. هیچ نمونه‌گیری تصادفی در رسم انجام نمی‌شود.

~~~text
5 63
3 175
source rows 2
~~~

## محاسبهٔ دستی با دادهٔ M61_design.csv

~~~text
python3 python/hand_check.py
left 5
right 10
result 0.5
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/power_check.R
        normal     exact ceil_normal ceil_exact
[1,]  62.79104  63.76561          63         64
[2,] 174.41955 175.38467         175        176
  difference sd alpha power
1          5 10  0.05   0.8
2          3 10  0.05   0.8
  z_alpha   z_power     ratio
1.9599640 0.8416212 2.7777778
   n total     power
1 63   126 0.7951683
2 64   128 0.8014596
    n total     power
1 175   350 0.7991335
2 176   352 0.8013794
 proportion correlation       anova
  293.15129    84.92781    31.12903
[1]  8 10 12
         p1          p2          p0           u           v           n
  0.2000000   0.3000000   0.2500000   1.2002279   0.5119382 293.1512855
      total         rho      fisher       pairs      center     between
588.0000000   0.3000000   0.3095196  85.0000000  10.0000000   4.0000000
         sd      within   per_group           N
  5.0000000  25.0000000  32.0000000  96.0000000
          n       power
293.0000000   0.7997966
         n      power
294.000000   0.801138
         n      power
31.0000000  0.7981908
        n     power
32.000000  0.811864
     events       total equivalence
   379.3517    950.0000    190.3077
              q              hr           logHR events_required
      0.5000000       0.7500000      -0.2876821     380.0000000
fraction    total
     0.3   1267.0
fraction    total
     0.4    950.0
fraction    total
     0.5    760.0
         margin              sd true_difference           z_one       z_central
       3.000000       10.000000        0.000000        1.644854        1.281552
       coverage
       0.900000
         n         se      bound      power
190.000000   1.025978   1.312416   0.799168
          n          se       bound       power
191.0000000   1.0232890   1.3168393   0.8018602
~~~
