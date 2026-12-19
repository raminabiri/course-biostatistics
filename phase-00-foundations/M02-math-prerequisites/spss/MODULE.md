<div dir="rtl">

# M02 در SPSS

[نیاز به تأیید با نرم‌افزار]

## بازسازی نمونهٔ درس

۱. در پنجرهٔ **Syntax Editor** یک فایل فرمان تازه باز کنید. فرمان‌های زیر را وارد کنید و **Run → All** را بزنید. این داده یک سطر دارد و چهار شمار ورودی را کنار هم نگه می‌دارد.

```spss
DATA LIST FREE / ref_events ref_total cmp_events cmp_total.
BEGIN DATA
12 300 9 300
END DATA.
COMPUTE ref_share = ref_events / ref_total.
COMPUTE cmp_share = cmp_events / cmp_total.
COMPUTE diff_pp = 100 * (ref_share - cmp_share).
COMPUTE rel_pct = 100 * (ref_share - cmp_share) / ref_share.
FORMATS ref_share cmp_share diff_pp rel_pct (F8.2).
LIST ref_share cmp_share diff_pp rel_pct.
```

۲. در **Output Viewer** سطر `LIST` را بخوانید. به ترتیب ۰٫۰۴، ۰٫۰۳، ۱ و ۲۵ را می‌بینید. دو مقدار نخست سهم اعشاری‌اند. `diff_pp` واحد درصد و `rel_pct` درصدِ کاهش نسبت به مرجع است.

## کارگاه تکمیلی با دادهٔ دیگر

[فایل فرمان سه تمرین](M02_module.sps) را با File → Open → Syntax باز کنید و Run → All را بزنید. DATA LIST نام ستون‌ها و شکل ورودی را می‌دهد. در COMPUTE، نخست دو خطر را می‌سازیم و سپس تفاضل را در ۱۰۰ ضرب می‌کنیم. `**` علامت توان است و LN لگاریتم طبیعی می‌دهد. نسبت دو لگاریتم طبیعی، پایه را از e به ۲ تبدیل می‌کند.

در LIST، diff_pp=۴، rel_pct≈۳۳٫۳۳، inc100=۵، x_mean=۶، sqsum=۱۳۴ و sumsq=۳۲۴ را پیدا کنید. برای logratio عدد منفی ۳ را وارسی کنید. اگر متغیرها را در Variable View و عبارت‌ها را از Transform → Compute Variable می‌سازید، برای دیدن مثال مرحله‌ای [راهنمای درصد](L01.md) را بخوانید.

<details>
<summary>فیلم و مرجع نوشتاری</summary>

**مقدماتی.** [فیلم Compute Variable در SPSS](https://www.youtube.com/watch?v=FMAIWv6GgEc) · [راهنمای نوشتاری دانشگاه Kent State](https://libguides.library.kent.edu/spss/computevariables). بخش ساخت متغیر از فرمول و خواندن Data View کافی است.

</details>

[درس](../lessons/README.md) · [پاسخ تشریحی](../solutions/module.md)

</div>
