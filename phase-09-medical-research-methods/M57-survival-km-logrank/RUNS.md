<div dir="rtl">

# M57 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M57_time.csv](data/M57_time.csv) | 10 | `id`، `group`، `time`، `event` |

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

### [M57_L1.R](r/M57_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M57_L1.R` را اجرا کنید.

```text
group time risk events  survival
1 group=A    1    5      1 0.8000000
2 group=A    3    3      1 0.5333333
3 group=A    4    2      1 0.2666667
4 group=B    2    5      1 0.8000000
5 group=B    5    2      1 0.4000000
```

### [M57_L2.R](r/M57_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M57_L2.R` را اجرا کنید.

```text
O         E         V     chisq         p
3.0000000 2.1063492 1.2040338 0.6632802 0.4154043
```

### [M57_L3.R](r/M57_L3.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M57_L3.R` را اجرا کنید.

```text
logrank   breslow    tarone
chisq 0.6632802 0.7538462 0.7672178
p     0.4154043 0.3852612 0.3810791
```

### [M57_L1.py](python/M57_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M57_L1.py` را اجرا کنید.

```text
A 1 5 1 0.8
A 3 3 1 0.5333333333333334
A 4 2 1 0.2666666666666667
B 2 5 1 0.8
B 5 2 1 0.4
```

### [M57_L2.py](python/M57_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M57_L2.py` را اجرا کنید.

```text
3.0 2.1063492063492064 1.2040337616528092 0.6632801890010275 0.415404296174411
```

### [M57_L3.py](python/M57_L3.py)

از پوشهٔ ماژول فرمان `python3 python/M57_L3.py` را اجرا کنید.

```text
logrank 0.6632801890010275 0.415404296174411
breslow 0.7538461538461538 0.3852612410903167
tarone 0.7672177961513426 0.3810791278417316
```

</div>

## بازسازی شکل کارگاه

اجرای دوبارهٔ اسکریپت‌های R و Python از پوشهٔ ماژول انجام شد. خروجی شکل با `python3 figures/workshop.py` به دست آمد. هیچ نمونه‌گیری تصادفی در رسم انجام نمی‌شود.

~~~text
A 1 5 1 0.8
A 2 4 0 0.8
A 3 3 1 0.5333333333333334
A 4 2 1 0.2666666666666667
A 5 1 0 0.2666666666666667
B 2 5 1 0.8
B 3 4 0 0.8
B 4 3 0 0.8
B 5 2 1 0.4
B 6 1 0 0.4
source rows 10
~~~

## دادهٔ واقعی UCI

~~~text
python3 python/public.py
n, deaths, censored 299 96 203
first day, risk, deaths, survival 4 299 1 0.9966555183946488
day 90 survival, risk before 90 0.7626795340593714 189
~~~

## محاسبهٔ دستی با دادهٔ M57_time.csv

~~~text
python3 python/hand_check.py
left 1
right 10
result 0.1
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/risk_table.R
        O         E         V     chisq         p
3.0000000 2.1063492 1.2040338 0.6632802 0.4154043
        logrank   breslow    tarone
chisq 0.6632802 0.7538462 0.7672178
p     0.4154043 0.3852612 0.3810791
     t a b  n          U         V weighted
[1,] 1 5 5 10  0.5000000 0.2500000        5
[2,] 2 4 5  9 -0.4444444 0.2469136       -4
[3,] 3 3 4  7  0.5714286 0.2448980        4
[4,] 4 2 3  5  0.6000000 0.2400000        3
[5,] 5 1 2  3 -0.3333333 0.2222222       -1
    logrank breslow   tarone
U 0.8936508       7 2.523954
V 1.2040338      65 8.303175
Call: survfit(formula = Surv(time, event) ~ group, data = d)

                group=A
 time n.risk n.event survival std.err lower 95% CI upper 95% CI
    1      5       1    0.800   0.179       0.5161            1
    2      4       0    0.800   0.179       0.5161            1
    3      3       1    0.533   0.248       0.2142            1
    4      2       1    0.267   0.226       0.0507            1
    5      1       0    0.267   0.226       0.0507            1

                group=B
 time n.risk n.event survival std.err lower 95% CI upper 95% CI
    2      5       1      0.8   0.179       0.5161            1
    3      4       0      0.8   0.179       0.5161            1
    4      3       0      0.8   0.179       0.5161            1
    5      2       1      0.4   0.297       0.0935            1
    6      1       0      0.4   0.297       0.0935            1

Call: survfit(formula = Surv(time, event) ~ group, data = d)

        n events rmean* se(rmean) median 0.95LCL 0.95UCL
group=A 5      3    3.4     0.656      4       3      NA
group=B 5      2    4.4     0.537      5       5      NA
    * restricted mean with upper limit =  5
 greenwood         se
0.06162963 0.24825316
~~~
