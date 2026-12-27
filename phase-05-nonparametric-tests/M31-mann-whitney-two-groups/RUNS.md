<div dir="rtl">

# M31 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [extended.csv](data/extended.csv) | 48 | `group`، `value` |
| [practice.csv](data/practice.csv) | 14 | `group`، `value` |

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

### [M31_workshop.R](r/M31_workshop.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M31_workshop.R` را اجرا کنید.

```text
data/practice.csv
L1: U of A and P: 32 0.3828671
L2: conditional KS:        D         p
0.2857143 0.9627040
L3: HL, median table and Fisher P:
[1] 2

    FALSE TRUE
  A     3    4
  B     4    3
[1] 1
data/extended.csv
L1: U of A and P: 357 0.1541233
L2: conditional KS:        D         p
0.2083333 0.5784025
L3: HL, median table and Fisher P:
[1] 2

    FALSE TRUE
  A    12   12
  B    14   10
[1] 0.7724818
```

### [M31_workshop.py](python/M31_workshop.py)

از پوشهٔ ماژول فرمان `python3 python/M31_workshop.py` را اجرا کنید.

```text
practice.csv
L1: U of A and P: 32.0 0.3828671328671329
L2: conditional KS: 0.2857142857142857 0.9627039627039627
L3: HL, median table and Fisher P: 2.0 [[4, 3], [3, 4]] 1.0
extended.csv
L1: U of A and P: 357.0 0.1541233295870879
L2: conditional KS: 0.20833333333333334 0.5784024638511358
L3: HL, median table and Fisher P: 2.0 [[12, 12], [10, 14]] 0.7724818212447502
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
extended.csv 48 rows
group  value
    A      6
~~~

## محاسبهٔ دستی با دادهٔ extended.csv

~~~text
python3 python/hand_check.py
left 12.5
right 11.5
result 1.0
~~~

## شمارش همهٔ تخصیص‌های فایل کوچک و شکل تفاضل‌ها

~~~text
python3 python/audit_ranks.py
practice.csv 7 7 ranks [ 2.  5.  6.  9. 11. 13. 14.] sum 60.0 U 32.0 fraction 0.6530612244897959
wins, ties, losses 32 0 17
medians 13.0 11.0 gap 2.0 pairs 49 HL 2.0 pooled 11.5
value, count A, count B, gap numerator [[  4   0   1  -7]
 [  6   1   1   0]
 [  7   1   2  -7]
 [  8   1   3 -14]
 [  9   2   3  -7]
 [ 10   3   3   0]
 [ 11   3   4  -7]
 [ 12   3   5 -14]
 [ 13   4   5  -7]
 [ 14   4   6 -14]
 [ 15   5   6  -7]
 [ 18   5   7 -14]
 [ 19   6   7  -7]
 [ 22   7   7   0]]
U center, D, permutations, U tail, D tail 24.5 0.2857142857142857 3432 1314 3304
two-sided 0.38286713286713286 0.9627039627039627
extended.csv 24 24 ranks [ 5.   8.  11.  11.  14.  14.  17.5 17.5 21.  21.  24.5 24.5 28.  31.5
 31.5 35.  37.5 39.  40.5 42.  44.  45.  46.  48. ] sum 657.0 U 357.0 fraction 0.6197916666666666
wins, ties, losses 343 28 205
medians 12.5 11.5 gap 1.0 pairs 576 HL 2.0 pooled 12.0
tiny [3 5] [2 5] [[ 1 -2]
 [ 3  0]] [2.  3.5 1.  3.5] 2.5 0.625
~~~

~~~text
python3 figures/ranks.py
differences [[  2  -1  -2  -5  -6  -8 -12]
 [  5   2   1  -2  -3  -5  -9]
 [  6   3   2  -1  -2  -4  -8]
 [  9   6   5   2   1  -1  -5]
 [ 11   8   7   4   3   1  -3]
 [ 15  12  11   8   7   5   1]
 [ 18  15  14  11  10   8   4]] median 2.0
~~~
