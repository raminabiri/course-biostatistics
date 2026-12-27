<div dir="rtl">

# M60 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M60_roc.csv](data/M60_roc.csv) | 10 | `id`، `reference`، `score_a`، `score_b` |
| [M60_table.csv](data/M60_table.csv) | 4 | `reference`، `test`، `count` |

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

### [M60_L1.R](r/M60_L1.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M60_L1.R` را اجرا کنید.

```text
sensitivity specificity         PPV         NPV      LRplus     LRminus
  0.9000000   0.8000000   0.7500000   0.9230769   4.5000000   0.1250000
```

### [M60_L2.R](r/M60_L2.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M60_L2.R` را اجرا کنید.

```text
A         B  variance         z         p
0.8000000 0.8800000 0.0048000 1.1547005 0.2482131
```

### [M60_L3.R](r/M60_L3.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M60_L3.R` را اجرا کنید.

```text
NRI   IDI
0.400 0.026
```

### [M60_L1.py](python/M60_L1.py)

از پوشهٔ ماژول فرمان `python3 python/M60_L1.py` را اجرا کنید.

```text
(0.9, 0.8, 0.75, 0.9230769230769231, 4.500000000000001, 0.12499999999999997)
```

### [M60_L2.py](python/M60_L2.py)

از پوشهٔ ماژول فرمان `python3 python/M60_L2.py` را اجرا کنید.

```text
0.8 0.88 0.0048000000000000004 1.154700538379251 0.24821307898992384
```

### [M60_L3.py](python/M60_L3.py)

از پوشهٔ ماژول فرمان `python3 python/M60_L3.py` را اجرا کنید.

```text
(0.4, 0.026000000000000034)
```

</div>

## بازسازی شکل کارگاه

اجرای دوبارهٔ اسکریپت‌های R و Python از پوشهٔ ماژول انجام شد. خروجی شکل با `python3 figures/workshop.py` به دست آمد. هیچ نمونه‌گیری تصادفی در رسم انجام نمی‌شود.

~~~text
score_a [(0.0, 0.0), (0.0, 0.2), (0.0, 0.4), (0.0, 0.6), (0.2, 0.6), (0.4, 0.6), (0.4, 0.8), (0.6, 0.8), (0.6, 1.0), (0.8, 1.0), (1.0, 1.0)]
score_b [(0.0, 0.0), (0.0, 0.2), (0.0, 0.4), (0.0, 0.6), (0.2, 0.6), (0.2, 0.8), (0.4, 0.8), (0.4, 1.0), (0.6, 1.0), (0.8, 1.0), (1.0, 1.0)]
source rows 10
~~~

## دادهٔ واقعی UCI

~~~text
python3 python/public.py
n, M, B 569 212 357
pairs, wins, ties, AUC 75684 70940 30 0.9375165160403784
~~~

## محاسبهٔ دستی با دادهٔ M60_table.csv

~~~text
python3 python/hand_check.py
left 36
right 40
result 0.9
~~~

## بازسازی محاسبات درس

~~~text
Rscript --vanilla r/accuracy_check.R
sensitivity specificity         PPV         NPV      LRplus     LRminus
  0.9000000   0.8000000   0.7500000   0.9230769   4.5000000   0.1250000
  reference test count
1         1    1    36
2         1    0     4
3         0    1    12
4         0    0    48
prevalence       odds   odds_pos   odds_neg   prob_pos   prob_neg
0.40000000 0.66666667 3.00000000 0.08333333 0.75000000 0.07692308
prevalence       odds   odds_pos   odds_neg   prob_pos   prob_neg
0.10000000 0.11111111 0.50000000 0.01388889 0.33333333 0.01369863
        A         B  variance         z         p
0.8000000 0.8800000 0.0048000 1.1547005 0.2482131
   id reference score_a score_b
1   1         1    0.95    0.90
2   2         1    0.85    0.78
3   3         1    0.72    0.80
4   4         1    0.55    0.67
5   5         1    0.40    0.50
6   6         0    0.70    0.71
7   7         0    0.60    0.58
8   8         0    0.50    0.47
9   9         0    0.35    0.36
10 10         0    0.20    0.28
     [,1] [,2] [,3]
[1,]  1.0  1.0  0.0
[2,]  1.0  1.0  0.0
[3,]  1.0  1.0  0.0
[4,]  0.6  0.8  0.2
[5,]  0.4  0.6  0.2
     [,1] [,2] [,3]
[1,]  0.6  0.6  0.0
[2,]  0.6  0.8  0.2
[3,]  0.8  1.0  0.2
[4,]  1.0  1.0  0.0
[5,]  1.0  1.0  0.0
       delta           se    var_cases var_controls
  0.08000000   0.06928203   0.00240000   0.00240000
   cuts tpr fpr   J
1   Inf 0.0 0.0 0.0
2  0.95 0.2 0.0 0.2
3  0.85 0.4 0.0 0.4
4  0.72 0.6 0.0 0.6
5  0.70 0.6 0.2 0.4
6  0.60 0.6 0.4 0.2
7  0.55 0.8 0.4 0.4
8  0.50 0.8 0.6 0.2
9  0.40 1.0 0.6 0.4
10 0.35 1.0 0.8 0.2
11 0.20 1.0 1.0 0.0
 area   win  ties pairs
  0.8  20.0   0.0  25.0
   cuts tpr fpr   J
1   Inf 0.0 0.0 0.0
2  0.90 0.2 0.0 0.2
3  0.80 0.4 0.0 0.4
4  0.78 0.6 0.0 0.6
5  0.71 0.6 0.2 0.4
6  0.67 0.8 0.2 0.6
7  0.60 0.8 0.2 0.6
8  0.58 0.8 0.4 0.4
9  0.50 1.0 0.4 0.6
10 0.47 1.0 0.6 0.4
11 0.36 1.0 0.8 0.2
12 0.28 1.0 1.0 0.0
 area   win  ties pairs
 0.88 22.00  0.00 25.00
  NRI   IDI
0.400 0.026
   transition
    -1 0 1
  0  1 4 0
  1  0 4 1
  reference score_a score_b
1         0   0.470    0.48
2         1   0.694    0.73
  A.1   B.1
0.224 0.250
  reference change
1         0  0.010
2         1  0.036
threshold  positive  negative       NRI     moved
      0.6       0.2       0.2       0.4       0.2
threshold  positive  negative       NRI     moved
      0.6       0.2       0.0       0.2       0.1
~~~

~~~text
python3 figures/moves.py
crossing 4 0.55 0.67
crossing 7 0.6 0.58
~~~
