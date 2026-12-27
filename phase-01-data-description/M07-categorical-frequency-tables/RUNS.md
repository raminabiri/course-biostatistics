<div dir="rtl">

# M07 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M07_module.csv](data/M07_module.csv) | 6 | `center`، `status`، `count` |
| [M07_survey.csv](data/M07_survey.csv) | 200 | `id`، `sex`، `age_group`، `region`، `education`، `smoking`، `flu_vacc`، `chronic`، `self_health` |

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

### [M07_module.R](r/M07_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M07_module.R` را اجرا کنید.

```text
status
center negative positive unknown
     A       28       12      10
     B       12        8       0
  A   B
0.3 0.4
         overall A_among_positive
       0.3333333        0.6000000        0.2400000        0.4400000
```

### [M07_solutions.R](r/M07_solutions.R)

از پوشهٔ r فرمان `Rscript --vanilla M07_solutions.R` را اجرا کنید.

```text
n  pct
never   119 59.5
former   36 18.0
current  45 22.5
            n  pct   cum
primary    51 25.5  25.5
secondary  92 46.0  71.5
university 57 28.5 100.0
       n pct
no   138  69
yes   54  27
<NA>   8   4

  no  yes
71.9 28.1

      never former current Sum
  F      74     11       8  93
  M      45     25      37 107
  Sum   119     36      45 200

    never former current
  F  79.6   11.8     8.6
  M  42.1   23.4    34.6

        no yes
  18-39 68  14
  40-59 50  16
  60+   20  24
18-39 40-59   60+
 17.1  24.2  54.5
18-39 40-59   60+
 25.9  29.6  44.4

  0   1
143  52
[1] 26.7

         0  1
  rural 58 19
  urban 85 33
rural urban
 24.7  28.0
   F    M
 8.6 34.6
 M
26
   M
4.02
   M
5.62
```

### [M07_module.py](python/M07_module.py)

از پوشهٔ ماژول فرمان `python3 python/M07_module.py` را اجرا کنید.

```text
{'A': 0.3, 'B': 0.4} 0.3333333333333333 0.6 (0.24, 0.44)
```

### [M07_solutions.py](python/M07_solutions.py)

از پوشهٔ python فرمان `python3 M07_solutions.py` را اجرا کنید.

```text
n   pct
smoking
never    119  59.5
former    36  18.0
current   45  22.5
            n   pct    cum
education
1          51  25.5   25.5
2          92  46.0   71.5
3          57  28.5  100.0
            n   pct
flu_vacc
no        138  69.0
yes        54  27.0
NaN         8   4.0
valid %: {'no': 71.9, 'yes': 28.1}
smoking  never  former  current  All
sex
F           74      11        8   93
M           45      25       37  107
All        119      36       45  200
smoking  never  former  current
sex
F         79.6    11.8      8.6
M         42.1    23.4     34.6
flu_vacc   no  yes
age_group
18-39      68   14
40-59      50   16
60+        20   24
row % yes: {'18-39': 17.1, '40-59': 24.2, '60+': 54.5}
col % yes: {'18-39': 25.9, '40-59': 29.6, '60+': 44.4}
{np.int64(0): 143, np.int64(1): 52} 26.7
{'rural': 24.7, 'urban': 28.0}
pct: {'F': 8.6, 'M': 34.6}
diff pp: 26.0  ratio: 4.02
odds ratio: 5.62
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M07_module.csv 6 rows
center   status  count
     A positive     12
~~~

## محاسبهٔ دستی با دادهٔ M07_module.csv

~~~text
python3 python/hand_check.py
left 12
right 40
result 0.3
~~~
