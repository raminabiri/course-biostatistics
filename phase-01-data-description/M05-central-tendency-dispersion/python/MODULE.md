<div dir="rtl">

# M05 در Python

در پوشهٔ ماژول اجرا کنید `python3 python/M05_module.py`. از statistics، تابع‌های mean و median و variance و stdev را می‌گیریم. stdev با مخرج نمونه‌ای کار می‌کند. تابع len تعداد مشاهده‌هاست. در خروجی mean_after باید ۱۸ و median_after باید ۱۴ باشد. variance=۱۰ واحد مربع دارد و sd و se دوباره در مقیاس دقیقه‌اند.

## بدون نصب بسته، پنج مقدار را بررسی کنید

این کد را در فایل تازه ذخیره و از پوشهٔ ماژول اجرا کنید. `stdev` در این نمونه انحراف معیار نمونه‌ای را حساب می‌کند.

```python
from csv import DictReader
from math import sqrt
from statistics import mean, median, stdev

with open("data/M05_module.csv", newline="") as file:
    rows = list(DictReader(file))

before = [float(row["wait"]) for row in rows]
after = [float(row["replacement"]) for row in rows]
print(mean(before), mean(after))
print(median(before), median(after))
print(stdev(before), stdev(before) / sqrt(len(before)))
```

به‌ترتیب ۱۴ و ۱۸، سپس ۱۴ و ۱۴ و در خط آخر حدود ۳٫۱۶ و ۱٫۴۱ را می‌بینید. اگر پیام نبود فایل گرفتید، پوشهٔ اجرای فرمان را بررسی کنید. اگر پیام تبدیل به عدد گرفتید، محتوای CSV را وارسی کنید.

<details>
<summary>فیلم و مرجع نوشتاری</summary>

**مقدماتی.** بخش تفاوت واریانس و انحراف معیار را ببینید. فیلم محاسبه را دستی کدنویسی می‌کند. در تمرین از تابع‌های آماده استفاده می‌کنیم. [فیلم واریانس و SD در Python](https://www.youtube.com/watch?v=lwfAJM3KZCE) · [مرجع رسمی statistics](https://docs.python.org/3/library/statistics.html)

</details>

[بازگشت به درس](../lessons/README.md) · [پاسخ‌ها](../solutions/module.md)

</div>
