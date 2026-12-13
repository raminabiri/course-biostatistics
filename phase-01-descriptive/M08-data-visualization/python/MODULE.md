<div dir="rtl">

# M08 در Python

در پوشهٔ ماژول اجرا کنید `python3 python/M08_module.py`. شرط زنجیره‌ای `lo<=x<hi` دقیقاً مرزِ انتخاب‌شده را اجرا می‌کند. فهرست change تنها برای سطرهای دارای مقدار روز ۱۴ تفاضل می‌سازد. خروجی ۹،۶،۱ و ۱۵ جفت است. برای رسم شکل‌ها فایل [کارگاه Python](../python/M08_practice.py) را اجرا کنید. آن مسیر به matplotlib نیاز دارد و CSV را دوباره از دادهٔ اصلی می‌خواند.

<details>
<summary>فیلم و مرجع نوشتاری</summary>

**مقدماتی.** بخش ساخت شکل و انتخاب محورها را ببینید. [فیلم Microsoft Learn دربارهٔ Matplotlib](https://learn.microsoft.com/en-us/shows/machine-learning-for-beginners/how-to-visualize-data-with-matplotlib-machine-learning-for-beginners) · [مستندات مثال‌های Matplotlib](https://matplotlib.org/stable/plot_types/index.html)

</details>

[بازگشت به درس](../lessons/README.md) · [پاسخ‌ها](../solutions/module.md)

## هر نقطه به کدام فرد تعلق دارد؟

ابتدا از پوشهٔ ماژول فایل محاسبه را اجرا کنید. برای رسم پراکنش با کارگاه Matplotlib، پیش از `scatter` بررسی کنید که فهرست X از سن و فهرست Y از فشار آغازین ساخته شده‌اند و دو مقدار هر فرد در جایگاه یکسان‌اند. `scatter(x, y)` هر جفت را یک نقطه می‌کند. در نمودار پیگیری، برای فردی که فشار روز ۱۴ ندارد فقط نقطهٔ روز صفر را نشان دهید. شمار ۱۵ جفت را در خروجی متنی کنار نمودار وارسی کنید.

</div>
