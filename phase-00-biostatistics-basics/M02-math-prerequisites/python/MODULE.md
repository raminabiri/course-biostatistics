<div dir="rtl">

# M02 در Python

## بازسازی نمونهٔ درس

در یک فایل تازه، خط‌های زیر را وارد و اجرا کنید. نام `ref` سهم مرجع و `comparison` سهم مقایسه را نگه می‌دارد. `print` هر جواب را در ترمینال نشان می‌دهد.

```python
ref = 12 / 300
comparison = 9 / 300
print(round(ref, 2), round(comparison, 2))
print(round(100 * (ref - comparison), 2))
print(round(100 * (ref - comparison) / ref, 2))
```

خروجی به ترتیب ۰٫۰۴ و ۰٫۰۳، سپس ۱ و سپس ۲۵ است. در Python از `/` برای تقسیم استفاده کنید. اگر از `//` استفاده کنید، حاصل تقسیم نخست صفر می‌شود، زیرا آن عملگر نتیجه را به سمت پایین گرد می‌کند.

## کارگاه تکمیلی با دادهٔ دیگر

از پوشهٔ ماژول اجرا کنید `python3 python/M02_module.py`. برای این فایل هیچ بستهٔ اضافه‌ای لازم نیست.

`sum(v**2 for v in x)` مربع هر عضو را در جمع وارد می‌کند. در `sum(x)**2` مربع پس از جمع گرفته می‌شود. اندیس در Python از صفر شروع می‌شود، پس `table[1]` سطر دوم است. `range(4)` مقدارهای ۰ تا ۳ می‌دهد. `log2` برای نسبت نهایی پایهٔ دو را به کار می‌برد. دیکشنری answers نام هر مقدار را کنار آن چاپ می‌کند تا ترتیب خروجی گم نشود.

<details>
<summary>فیلم و مرجع نوشتاری</summary>

**مقدماتی.** [فیلم کوری شیفر دربارهٔ اعداد و توان در Python](https://www.youtube.com/watch?v=khKv-8q7YmY) · [راهنمای رسمی Python برای محاسبات عددی](https://docs.python.org/3/tutorial/introduction.html#using-python-as-a-calculator). بخش تقسیم، توان و پرانتز برای این درس کافی است.

</details>

[درس](../lessons/README.md) · [پاسخ تشریحی](../solutions/module.md)

</div>
