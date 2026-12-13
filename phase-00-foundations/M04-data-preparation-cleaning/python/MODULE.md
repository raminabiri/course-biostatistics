<div dir="rtl">

# M04 در Python

از پوشهٔ ماژول اجرا کنید `python3 python/M04_module.py`. فایل از کتابخانهٔ استاندارد بهره می‌گیرد. `setdefault` برای شناسه‌ای که هنوز در دیکشنری نیست فهرست تازه می‌سازد و اندازه‌گیری را با append به آن اضافه می‌کند. برای شناسهٔ بدون آزمایش، میانگین محاسبه نمی‌شود و مقدار None است. فشار −۹۹ و متن خالی هم در خروجی نشانهٔ گمشدگی دارند. خط دوم ۱۶۸ و ۲۶٫۰۴ و خط سوم None برای LDL دارد.

## در خروجی مقدار خام و تازه را جدا ببینید

این نمونه را در فایل تازه ذخیره کنید و از پوشهٔ ماژول با Python اجرا کنید. خوانندهٔ CSV ابتدا عددها را به‌صورت متن تحویل می‌دهد. `float` آن‌ها را برای محاسبه به عدد تبدیل می‌کند.

```python
from csv import DictReader

with open("data/M04_module_registry.csv", newline="") as file:
    for row in DictReader(file):
        height_raw = float(row["height_raw"])
        pressure_raw = float(row["sbp_raw"])
        height = height_raw * 100 if row["pid"] == "2" else height_raw
        pressure = None if pressure_raw == -99 else pressure_raw
        print(row["pid"], height_raw, height, pressure_raw, pressure)
```

در سطر شناسهٔ ۲ قد از ۱٫۶۸ به ۱۶۸ می‌رسد. در سطر شناسهٔ ۳ مقدار تحلیل `None` است. این کد فقط ورودی را می‌خواند و خروجی را چاپ می‌کند. اگر هنگام اجرا فایل پیدا نشد، بررسی کنید پوشهٔ فعلی همان پوشه‌ای باشد که `data` در آن قرار دارد.

<details>
<summary>فیلم و مرجع نوشتاری</summary>

**متوسط.** فیلم با pandas نشان می‌دهد چرا باید مقدار گمشده را پیش از محاسبه بشناسیم. تمرین با csv و None اجرا می‌شود و نصب pandas لازم نیست. [فیلم پاک‌سازی داده از کوری شیفر](https://www.youtube.com/watch?v=KdmPHEnPJPs) · [مرجع رسمی csv در Python](https://docs.python.org/3/library/csv.html)

</details>

[بازگشت به درس](../lessons/README.md) · [پاسخ‌ها](../solutions/module.md)

</div>
