<div dir="rtl">

# M06 در Python

در پوشهٔ ماژول اجرا کنید `python3 python/M06_module.py`. `quantiles(x,n=4,method="inclusive")` سه نقطهٔ برش چهار بخش را می‌دهد. پیمانهٔ statistics همراه Python است. در عبارت `[v for v in x if ...]` فقط عددهای خارج از یکی از دو حصار به فهرست نتیجه می‌روند. log2 مستقیماً لگاریتم پایهٔ دو می‌گیرد.

## پرچم را بسازید و ورودی را کنار آن نگه دارید

این کد را در فایل تازه اجرا کنید. گزینهٔ `inclusive` قرارداد چارک همین تمرین است. از خروجی سه‌عضوی، چارک اول و سوم را برای ساخت حصار به کار می‌بریم.

```python
from statistics import quantiles

values = [1, 2, 3, 4, 5, 6, 7, 8, 40]
q1, median, q3 = quantiles(values, n=4, method="inclusive")
spread = q3 - q1
low, high = q1 - 1.5 * spread, q3 + 1.5 * spread
flagged = [value for value in values if value < low or value > high]
print(q1, median, q3)
print(low, high, flagged)
```

باید ۳، ۵ و ۷ و سپس −۳، ۱۳ و فهرست `[40]` چاپ شود. فهرست `values` را جدا چاپ کنید تا ببینید ساخت فهرست پرچم‌ها دادهٔ خام را عوض نکرده است.

<details>
<summary>فیلم و مرجع نوشتاری</summary>

**مقدماتی.** بخش میانه و مرتب‌بودن داده در فیلم برای فهم چارک کافی است. تابع دقیق quantiles و روش inclusive را در مرجع ببینید. [فیلم خلاصهٔ توصیفی در Python](https://www.youtube.com/watch?v=5cKcTmQiz1A) · [مرجع رسمی statistics](https://docs.python.org/3/library/statistics.html#statistics.quantiles)

</details>

[بازگشت به درس](../lessons/README.md) · [پاسخ‌ها](../solutions/module.md)

</div>
