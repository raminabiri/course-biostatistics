<div dir="rtl">

# M04 | از فایل تمرین تا خروجی

[درس‌نامه](lessons/README.md) · [گزارش وارسی](VALIDATION.md)

## کدام فایل را باز کنیم؟

نام فایل را با راهنمای همان بخش بسنجید. شمار سطرهای زیر، عنوان ستون‌ها را در بر نمی‌گیرد. اگر فایل چند ستون دارد و فقط یک ستون می‌بینید، هنگام ورود جداکننده را ویرگول بگذارید.

| فایل | سطر داده | نام ستون‌ها |
|---|---:|---|
| [M04_labs.csv](data/M04_labs.csv) | 83 | `pid`، `test_date`، `ldl`، `hdl` |
| [M04_module_labs.csv](data/M04_module_labs.csv) | 3 | `pid`، `ldl` |
| [M04_module_registry.csv](data/M04_module_registry.csv) | 3 | `pid`، `height_raw`، `weight_kg`، `sbp_raw`، `smoker` |
| [M04_registry_raw.csv](data/M04_registry_raw.csv) | 42 | `entry_no`، `pid`، `sex`، `dob`، `visit_date`، `height_cm`، `weight_kg`، `sbp`، `dbp`، `smoker`، `pregnant`، `hba1c` |
| [M04_site2.csv](data/M04_site2.csv) | 5 | `entry_no`، `pid`، `sex`، `dob`، `visit_date`، `height_cm`، `weight_kg`، `sbp`، `dbp`، `smoker`، `pregnant`، `hba1c` |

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

### [M04_module.R](r/M04_module.R)

از پوشهٔ ماژول فرمان `Rscript --vanilla r/M04_module.R` را اجرا کنید.

```text
pid height_cm sbp smoker      bmi ldl
1   1       166 156     no 21.41094 120
2   2       168 138    yes 26.04167 140
3   3       153  NA   <NA> 26.57098  NA
```

### [M04_solutions.R](r/M04_solutions.R)

از پوشهٔ r فرمان `Rscript --vanilla M04_solutions.R` را اجرا کنید.

```text
[1] 42
[1] 40
[1] 1
[1] 11

     m      f      F     F  female Female      m      M     M    male   Male
     1      2      9      2      1      1      1     22      1      1      1
[1] 9
[1] 27
[1] 40

 F  M
14 26

  no  yes <NA>
  35    4    1
[1] 3
[1] 39
   rule pid  variable             old      new
1    P1  12       row exact duplicate  removed
2    P2  27       row     entry_no=42  removed
3    P5   5 height_cm            1.68      168
4    P5  18 height_cm            1720     <NA>
5    P6   9 weight_kg             7.8     <NA>
6    P7  31       sbp             -99     <NA>
7    P7  14       sbp            1450     <NA>
8    P8  22   sbp,dbp           88 95     <NA>
9    P9   1  pregnant             yes     <NA>
10  P10  35       dob      2031-05-02     <NA>
11  P11   3       row          age<18 excluded
[1] 48.42
[1] 38
[1] 26.43
[1] 37
[1] 5

  <40 40-59  >=60  <NA>
   14    14    10     1
[1] 143
[1] 36
[1] 83
[1] 36
[1] 39
[1]  4 15 23 30 38
[1] 120.58

   1    2    3 <NA>
   5   12   17    5
[1]  3 99
[1] 44
[1] 44

 1  2
39  5
[1] 143
[1] 41
```

### [M04_module.py](python/M04_module.py)

از پوشهٔ ماژول فرمان `python3 python/M04_module.py` را اجرا کنید.

```text
('1', 166.0, 156.0, 'no', 21.410944984758313, 120.0)
('2', 168.0, 138.0, 'yes', 26.04166666666667, 140.0)
('3', 153.0, None, None, 26.570976974667865, None)
```

### [M04_solutions.py](python/M04_solutions.py)

از پوشهٔ python فرمان `python3 M04_solutions.py` را اجرا کنید.

```text
ع۱: 42 40 1
sex
M         22
F          9
f          2
F          2
m          1
 m         1
Male       1
male       1
Female     1
M          1
female     1
Name: count, dtype: int64
smoker forms: 9
rows: 40
{'M': 26, 'F': 14}
{'no': 35, 'yes': 4, nan: 1}
analysis n: 39
   rule  pid   variable              old       new
0    P1   12        row  exact duplicate   removed
1    P2   27        row      entry_no=42   removed
2    P5    5  height_cm             1.68      x100
3    P5   18  height_cm           1720.0       nan
4    P6    9  weight_kg              7.8       nan
5    P7   31        sbp            -99.0       nan
6    P7   14        sbp           1450.0       nan
7    P8   22    sbp,dbp        88.0 95.0       nan
8    P9    1   pregnant              yes       nan
9   P10   35        dob       2031-05-02       nan
10  P11    3        row           age<18  excluded
ع۵: 48.42 38 26.43 37 5 143.0 36
{'<40': 14, '40-59': 14, '>=60': 10, nan: 1}
labs: 83 36
merged rows: 39
no labs: [4, 15, 23, 30, 38]
mean LDL: 120.58
{1.0: 5, 2.0: 12, 3.0: 17, nan: 5}
unmatched lab pids: [3, 99]
ع۷: 44 44 {1: 39, 2: 5} 143.0 41
```

</div>

## شکل خواندن داده

اجرای `python3 figures/read_data.py` از پوشهٔ ماژول، بدون نمونه‌گیری تصادفی. سطر آغازین برای وارسی ورودی آمده است.

~~~text
M04_labs.csv 83 rows
 pid  test_date   ldl  hdl
   1 2025-04-15 163.0 46.0
~~~

## محاسبهٔ دستی با دادهٔ M04_labs.csv

~~~text
python3 python/hand_check.py
left 120.0
right 163.0
result -43.0
~~~
