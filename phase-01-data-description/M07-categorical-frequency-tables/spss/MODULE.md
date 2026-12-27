<div dir="rtl">

# M07 در SPSS

[نیاز به تأیید با نرم‌افزار]

[Syntax](M07_module.sps) را اجرا کنید. WEIGHT BY freq هر سطر تجمیع‌شده را با شمارش همان دسته وارد محاسبات می‌کند. در جدول نخست نامعلوم‌ها دیده می‌شوند. در جدول دوم، SELECT IF به‌طور موقت فقط معلوم‌ها را نگه می‌دارد. در سطر A و ستون Positive مقدار Row % باید ۳۰ و Column % باید ۶۰ باشد. برای دادهٔ فردی با یک ردیف به ازای نفر، WEIGHT BY لازم نیست.

<details>
<summary>فیلم و مرجع نوشتاری</summary>

**مقدماتی.** در بخش Crosstabs تفاوت Row و Column را ببینید. [ویدیوی دانشگاه گولف](https://guides.lib.uoguelph.ca/c.php?g=525348&p=5273035) · [راهنمای نوشتاری UCLA برای تفسیر Crosstabs](https://stats.oarc.ucla.edu/spss/faq/how-do-i-interpret-the-results-from-crosstabs/)

</details>

[بازگشت به درس](../lessons/README.md) · [پاسخ‌ها](../solutions/module.md)

## یک شمار، سه مخرج

در نسخهٔ کاری داده، در Data View ستون `count` شمار پرونده‌های هر سطر است. در **Data → Weight Cases** آن را به عنوان وزن انتخاب کنید و **Analyze → Descriptive Statistics → Crosstabs** را باز کنید. `center` را در سطر، `status` را در ستون و در Cells، شمار و درصد سطری و ستونی را درخواست کنید. در خانهٔ A و positive، درصد سطری ۲۴٪ و درصد ستونی ۶۰٪ است. برای ۳۰٪، شمار ۱۲ را بر مجموع ستون‌های positive و negative همان سطر، یعنی ۴۰، تقسیم کنید. در پایان وزن‌دهی را خاموش کنید.

</div>
