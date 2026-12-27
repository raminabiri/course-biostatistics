<div dir="rtl">

# M58 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M58_cox.csv](data/M58_cox.csv) | 10 | `id`، `group`، `time`، `event` |
| [M58_transitions.csv](data/M58_transitions.csv) | 3 | `from`، `stable`، `followup`، `exit` |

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
| L04 | [Excel](excel/L04.md) | [SPSS](spss/L04.md) | [Prism](prism/L04.md) | [R](r/L04.md) | [Python](python/L04.md) |

## در اجرا چه دیدیم؟

در این نوبت کدهای زیر اجرا شدند. خروجی عددی هر برنامه زیر فرمان آن آمده است. عددها را با برچسب و ترتیب همان کد بخوانید. اجرای مستقیم Excel، SPSS و Prism تأیید نشده است.

### [M58_L1.R](r/M58_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M58_L1.R` را اجرا کنید.

```text
groupB
-0.732255
                      2.5 %   97.5 %
groupB 0.4808235 0.07944941 2.909918
```

### [M58_L2.R](r/M58_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M58_L2.R` را اجرا کنید.

```text
chisq df    p
group  0.166  1 0.68
GLOBAL 0.166  1 0.68
         1          2          3          4          5
-0.3247001  0.6245982 -0.3906519 -0.4190219  0.5097757
```

### [M58_L3.R](r/M58_L3.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M58_L3.R` را اجرا کنید.

```text
A   B
3.4 4.4
(Intercept)      groupB
   4.272090    1.555958
```

### [M58_L4.R](r/M58_L4.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M58_L4.R` را اجرا کنید.

```text
stable followup exit
[1,]   0.49     0.26 0.25
```

### [M58_L1.py](python/M58_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M58_L1.py` را اجرا کنید.

```text
-0.7322549871133526 0.48082351585291544
```

### [M58_L2.py](python/M58_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M58_L2.py` را اجرا کنید.

```text
1 -0.3247000812085117
2 0.6245981511881211
3 -0.39065187629253445
4 -0.41902189942676055
5 0.5097757057396859
```

### [M58_L3.py](python/M58_L3.py)

از پوشهٔ ماژول فرمان `python3 python/M58_L3.py` را اجرا کنید.

```text
{'A': 3.4000000000000004, 'B': 4.4} 1.0
```

### [M58_L4.py](python/M58_L4.py)

از پوشهٔ ماژول فرمان `python3 python/M58_L4.py` را اجرا کنید.

```text
[0.7, 0.2, 0.1]
[0.48999999999999994, 0.26, 0.25]
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M58_cox.csv 10 rows
 id group  time  event
  1     A     1      1
~~~

## محاسبهٔ دستی با دادهٔ M58_cox.csv

~~~text
python3 python/hand_check.py
left 9
right 2
result 7
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/paths.R
   groupB
-0.732255
                      2.5 %   97.5 %
groupB 0.4808235 0.07944941 2.909918
       chisq df    p
group  0.166  1 0.68
GLOBAL 0.166  1 0.68
         1          2          3          4          5
-0.3247001  0.6245982 -0.3906519 -0.4190219  0.5097757
  A   B
3.4 4.4
(Intercept)      groupB
   4.272090    1.555958
  id group time event a b        pr          u
1  1     A    1     1 5 5 0.3247001 -0.3247001
6  6     B    2     1 4 5 0.3754018  0.6245982
3  3     A    3     1 3 4 0.3906519 -0.3906519
4  4     A    4     1 2 3 0.4190219 -0.4190219
9  9     B    5     1 1 2 0.4902243  0.5097757
         null         score           lik            se
-8.936508e-01 -1.124645e-11 -8.827439e+00  9.185780e-01
        group
1 1 -2.102141
2 2  1.902880
3 3 -2.380387
4 4 -2.500078
5 5  1.418452
  [,1]     [,2] [,3]
A  2.6 3.133333  3.4
B  2.8 3.600000  4.4
    scale     shape hr.groupB
0.4869574 2.0535678 0.4033846
       1        2
3.573792 5.560670
     stable followup exit
[1,]   0.49     0.26 0.25
     stable followup exit
[1,]    0.7      0.2  0.1
[2,]    0.0      0.6  0.4
[3,]    0.0      0.0  1.0
     stable followup exit
[1,]   0.49     0.26 0.25
[2,]   0.00     0.36 0.64
[3,]   0.00     0.00 1.00
 direct.exit  late.stable via.followup
        0.10         0.07         0.08
             [,1]     [,2]
stable   3.333333 1.666667
followup 0.000000 2.500000
~~~
