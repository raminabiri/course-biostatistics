<div dir="rtl">

# M46 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M46_practice.csv](data/M46_practice.csv) | 24 | `id`، `group`، `minutes`، `score` |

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

### [M46_workshop.R](r/M46_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M46_workshop.R` را اجرا کنید.

```text
Estimate Std. Error  t value     Pr(>|t|)
(Intercept) 24.887529 1.57676610 15.78391 2.140922e-08
minutes      1.212238 0.09048336 13.39736 1.030279e-07
L1: 0.05128205 0.9472265
      fit      lwr      upr
1 43.0711 41.66464 44.47755
      fit      lwr      upr
1 43.0711 38.04836 48.09383
    Estimate   Std. Error      t value     Pr(>|t|)
0.4737762238 0.1187928165 3.9882565098 0.0007231078
```

### [M46_workshop.py](python/M46_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M46_workshop.py` را اجرا کنید.

```text
L1: [24.88752914  1.21223776] 0.05128205128206176 0.9472265289130352 1.0302786251638706e-07
L2: mean 43.07109557109557 41.66463758240587 44.47755355978527
L2: new 43.07109557109557 38.048361620310956 48.09382952188018
L3: 0.47377622377622464 0.11879281651299416 0.0007231077984989363
```

</div>

## بازسازی شکل کارگاه

اجرای دوبارهٔ اسکریپت‌های R و Python از پوشهٔ ماژول انجام شد. خروجی شکل با `python3 figures/workshop.py` به دست آمد. هیچ نمونه‌گیری تصادفی در رسم انجام نمی‌شود.

~~~text
slope, intercept 1.4491258741258743 26.05565268065269
source rows 24
~~~

## محاسبهٔ دستی با دادهٔ M46_practice.csv

~~~text
python3 python/hand_check.py
left 31.4
right 31.0
result 0.3999999999999986
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/lines.R
             Estimate Std. Error  t value     Pr(>|t|)
(Intercept) 24.887529 1.57676610 15.78391 2.140922e-08
minutes      1.212238 0.09048336 13.39736 1.030279e-07
L1: 0.05128205 0.9472265
      fit      lwr      upr
1 43.0711 41.66464 44.47755
      fit      lwr      upr
1 43.0711 38.04836 48.09383
    Estimate   Std. Error      t value     Pr(>|t|)
0.4737762238 0.1187928165 3.9882565098 0.0007231078
         n          x          y         xx         xy         yy        sse
 12.000000  16.000000  44.283333 572.000000 693.400000 887.396667  46.831002
         s         df   critical
  2.164047  10.000000   2.228139
   id group minutes score      fit       error
1   1     A       5  31.0 30.94872  0.05128205
6   6     A      15  40.0 43.07110 -3.07109557
12 12     A      27  56.4 57.61795 -1.21794872
  minutes          h        se   future      fit      lwr      upr      lwr
1       5 0.29487179 1.1751230 2.462522 30.94872 28.33038 33.56706 25.46188
2      15 0.08508159 0.6312255 2.254228 43.07110 41.66464 44.47755 38.04836
3      16 0.08333333 0.6247066 2.252412 44.28333 42.89140 45.67527 39.26465
4      27 0.29487179 1.1751230 2.462522 57.61795 54.99961 60.23629 52.13111
       upr
1 36.43556
2 48.09383
3 49.30202
4 63.10479
                         Estimate Std. Error   t value     Pr(>|t|)
(Intercept)            43.0710956 0.58599105 73.501286 8.223964e-26
I(minutes - 15)         1.2122378 0.08399921 14.431538 4.896179e-12
groupB                  9.4428904 0.82871649 11.394597 3.374649e-10
I(minutes - 15):groupB  0.4737762 0.11879282  3.988257 7.231078e-04
                            2.5 %     97.5 %
(Intercept)            41.8487397 44.2934515
I(minutes - 15)         1.0370185  1.3874570
groupB                  7.7142181 11.1715627
I(minutes - 15):groupB  0.2259788  0.7215737
(Intercept)     minutes
  27.223776    1.686014
Analysis of Variance Table

Model 1: score ~ minutes + group
Model 2: score ~ I(minutes - 15) * group
  Res.Df     RSS Df Sum of Sq      F    Pr(>F)
1     21 144.916
2     20  80.719  1    64.197 15.906 0.0007231 ***
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
~~~

~~~text
python3 figures/bands.py

~~~
