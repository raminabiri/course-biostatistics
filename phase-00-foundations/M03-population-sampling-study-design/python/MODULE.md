<div dir="rtl">

# M03 در Python

از پوشهٔ ماژول اجرا کنید `python3 python/M03_module.py`. هر سطر به شکل دیکشنری با نام ستون خوانده می‌شود. `sort_key` برای هر سطر یک جفت عدد می‌سازد. `sorted(..., key=sort_key)` نخست بر u و هنگام تساوی بر id مرتب می‌کند. `[:10]` ده ردیف نخست را نگه می‌دارد. تبدیل float مهم است تا عددها به شکل متن مرتب نشوند. در خروجی ۰٫۲۷۵، ۰٫۴ و ۱۲٫۵ و ترتیب دو بازو را کنترل کنید.

## یک وارسی کوچک پیش از اجرای کارگاه

در یک فایل تازه، این خط‌ها را وارد کنید و از پوشهٔ ماژول اجرا کنید. این فایل ابتدا نمونهٔ آماده را می‌خواند و فقط صورت و مخرج را می‌سنجد.

```python
from csv import DictReader

with open("data/M03_sample_reference.csv", newline="") as file:
    rows = list(DictReader(file))
    cases = sum(int(row["htn"]) for row in rows)
    print(rows[0]["id"], cases, len(rows), cases / len(rows))
```

انتظار داریم `552 4 10 0.4` ببینیم. اگر شمار ۱۱ بود، بررسی کنید عنوان ستون به‌جای سرستون به‌عنوان داده وارد نشده باشد. حالا فایل اصلی کارگاه را اجرا کنید. نتیجهٔ ۰٫۴ در آن باید از انتخاب ده نفر از چارچوب ۶۰۰ نفری بازسازی شود.

<details>
<summary>فیلم و مرجع نوشتاری</summary>

**مقدماتی.** [فیلم مرتب‌سازی با کلید در Python از کوری شیفر](https://www.youtube.com/watch?v=D3JvDWO-BY4) · [راهنمای رسمی ترتیب و کلید مرتب‌سازی Python](https://docs.python.org/3/howto/sorting.html). بخش key را دنبال کنید و تابع دوشرطی تمرین را از فایل بخوانید.

</details>

[بازگشت به درس](../lessons/README.md) · [پاسخ‌ها](../solutions/module.md)

</div>
