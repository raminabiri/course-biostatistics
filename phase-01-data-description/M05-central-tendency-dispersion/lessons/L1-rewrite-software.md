<div dir="rtl">

# M05 / درس ۱ — کارگاه پنج نرم‌افزار با ۱۵ تمرین و حل

[درس نظری](L1-comprehensive-rewrite.md) · [۳۰ تمرین عمومی](L1-rewrite-exercises.md)

## دادهٔ مشترک و تعریف پاسخ

فایل مرجع کوچک موجود در مخزن: [M05_module.csv](../data/M05_module.csv) با ستون‌های \`id,wait,replacement\` و پنج سطر بیمار فرضی. مقادیر \`wait\` عبارت‌اند از ۱۰،۱۲،۱۴،۱۶،۱۸ و \`replacement\` عبارت‌اند از ۱۰،۱۲،۱۴،۱۶،۳۸. هر ردیف در این مثال یک فرد مستقل **فرضی** است.

| شاخص | wait | replacement |
|---|---:|---:|
| n | ۵ | ۵ |
| Arithmetic mean | ۱۴ | ۱۸ |
| Median | ۱۴ | ۱۴ |
| Sample SD | ۳٫۱۶۲۲۸ | ۱۱٫۴۰۱۷۵ |
| Geometric mean | ۱۳٫۷۰۶۹۴ | — |
| Harmonic mean | ۱۳٫۴۱۱۳۹ | — |

مقادیر هندسی و هارمونیک برای \`wait\` اند و مبتنی بر پنج مقدار مثبت هستند. از \`replacement\` برای اندازه‌گیری حساسیت استفاده می‌کنیم. اگر برنامه خروجی متفاوت داد، نخست Import، ترتیب ستون‌ها و روش محاسبه را بررسی کنید.

## مسیر Excel

**ورود داده:** Excel → Data → From Text/CSV → انتخاب فایل → Delimiter: Comma → Load. در نخستین برگه، ستون A= id، B=wait، C=replacement و سطر اول Header باشد. عددهای B2:B6 و C2:C6 را با نگاه به جدول خام وارسی کنید. فایل را با نام \`M05_L1_practice.xlsx\` ذخیره کنید.

**محاسبهٔ دستی با سلول:** در E2 بنویسید \`=AVERAGE(B2:B6)\`، در E3 \`=MEDIAN(B2:B6)\`، در E4 \`=GEOMEAN(B2:B6)\`، در E5 \`=HARMEAN(B2:B6)\`، در E6 \`=STDEV.S(B2:B6)\`، و در E7 \`=AVERAGE(C2:C6)\`. تابع \`MODE.SNGL\` برای \`wait\` با همهٔ مقادیر یکتا \`#N/A\` می‌دهد، که اینجا نشانهٔ نبود نمای تکرارشونده است، نه خرابی داده.

**تمرین E1:** میانگین، میانه و SD نمونهٔ \`wait\` را بسازید. **حل:** E2=۱۴، E3=۱۴ و E6≈۳٫۱۶۲۳؛ \`STDEV.S\` مخرج n−1 دارد.

**تمرین E2:** شاخص‌های هندسی و هارمونیک را محاسبه کنید. **حل:** E4≈۱۳٫۷۰۶۹ و E5≈۱۳٫۴۱۱۴؛ شرط مثبت‌بودن همهٔ مقدارها رعایت شده است.

**تمرین E3:** ستون \`replacement\` را با \`wait\` مقایسه کنید. **حل:** \`=AVERAGE(C2:C6)\` برابر ۱۸ و \`=MEDIAN(C2:C6)\` برابر ۱۴ است؛ افزایش یک مقدار، میانگین را ۴ دقیقه تغییر می‌دهد ولی میانه ثابت می‌ماند.

## مسیر R / RStudio

**ورود داده:** RStudio → File → New File → R Script. فایل را به نام \`M05_L1.R\` ذخیره کنید. مسیر کاری را با \`setwd()\` یا Session → Set Working Directory به پوشهٔ ماژول ببرید. پس از آن:

\`\`\`r
d <- read.csv("data/M05_module.csv", stringsAsFactors=FALSE)  # خواندن پنج سطر
stopifnot(nrow(d)==5, identical(d$wait,c(10L,12L,14L,16L,18L)))
mean(d$wait)                   # 14؛ میانگین حسابی
median(d$wait)                 # 14؛ میانه
sd(d$wait)                     # 3.16227766؛ SD نمونه
exp(mean(log(d$wait)))         # 13.706935؛ میانگین هندسی
length(d$wait)/sum(1/d$wait)   # 13.411389؛ میانگین هارمونیک
mean(d$replacement)            # 18
median(d$replacement)          # 14
\`\`\`

**تمرین R1:** داده را Import و \`stopifnot\` را اجرا کنید. **حل:** پنج سطر با wait صعودی و میانگین ۱۴ دیده می‌شود؛ اگر خطا رخ دهد، مسیر، نوع عدد یا Header را وارسی کنید.

**تمرین R2:** \`mean\`، \`exp(mean(log(x)))\` و \`length(x)/sum(1/x)\` را مقایسه کنید. **حل:** تقریباً ۱۴، ۱۳٫۷۰۶۹، ۱۳٫۴۱۱۴؛ نامساوی H≤G≤A برقرار است.

**تمرین R3:** mean و median روی \`replacement\` را با مقدار اولیه مقایسه کنید. **حل:** ۱۸ در مقابل ۱۴ برای میانگین، و ۱۴ در هر دو برای میانه. مقدار دور باید پیش از حذف بررسی شود.

## مسیر IBM SPSS Statistics

**ورود داده:** File → Import Data → CSV؛ سطر اول را نام متغیرها انتخاب کنید؛ \`id\` را شناسه و \`wait\` و \`replacement\` را Scale تعریف کنید. پیش از اجرای Syntax، Data → Weight Cases را روی Do not weight cases و Split File را خاموش بگذارید.

برای مثال پس از Import:

\`\`\`spss
FREQUENCIES VARIABLES=wait replacement
 /FORMAT=NOTABLE
 /STATISTICS=MEAN MEDIAN STDDEV MINIMUM MAXIMUM.
\`\`\`

**تمرین S1:** میانگین و میانهٔ \`wait\` را با مسیر Analyze → Descriptive Statistics → Frequencies و Statistics محاسبه کنید. **حل مورد انتظار:** هر دو ۱۴؛ n معتبر ۵.

**تمرین S2:** SD نمونه و بازهٔ مقادیر را محاسبه کنید. **حل مورد انتظار:** SD≈۳٫۱۶۲۳، کمینه=۱۰ و بیشینه=۱۸. این اعداد محاسبهٔ مستقل‌اند؛ اجرای واقعی SPSS روی این محیط انجام نشده است.

**تمرین S3:** \`replacement\` را نیز در Frequencies قرار دهید. **حل مورد انتظار:** میانگین=۱۸، میانه=۱۴ و SD≈۱۱٫۴۰۱۸. در نسخه‌ای که GEOMEAN از مسیر اصلی در دسترس نیست، آن را با Transform → Compute Variable روی log مثبت‌ها و خلاصهٔ میانگین log انجام دهید؛ اگر راه‌اندازی معتبر ندارید، به R/Python ارجاع دهید. هیچ فرمان ساختگی SPSS برای میانگین هارمونیک معرفی نشده است.

## مسیر GraphPad Prism

**ورود داده:** New Project → Column table → دو ستون \`wait\` و \`replacement\` بسازید و مقادیر CSV را بدون شناسه در سطرهای هم‌تراز وارد کنید. برای هر ستون پنج مشاهدهٔ عددی وجود دارد؛ ستون‌ها گروه‌های بیولوژیکی واقعی نیستند، بلکه دو نسخهٔ یک دادهٔ نمایشی‌اند.

در Prism 11 راهنمای رسمی، تحلیل **Descriptive statistics** برای خلاصهٔ ستونی معرفی شده است. از Analyze → Column analyses → Descriptive statistics استفاده کنید؛ نام دقیق گزینه ممکن است بین نسخه‌ها فرق کند. برای شاخصی که نسخهٔ نصب‌شده پشتیبانی مستقیم ندارد، نتیجه را با دادهٔ خروجی در Excel/R بازتولید کنید، نه اینکه گزینهٔ فرضی بسازید.

**تمرین P1:** دو ستون را بسازید و شمار اندازه‌گیری‌ها را کنترل کنید. **حل:** در هر ستون n=۵ است.

**تمرین P2:** Descriptive statistics شامل mean/median/SD را دریافت کنید. **حل مورد انتظار:** \`wait\`: ۱۴، ۱۴، ۳٫۱۶۲۳؛ این مقادیر از محاسبهٔ مستقل آمده‌اند و اجرای واقعی Prism تأیید نشده است.

**تمرین P3:** خلاصهٔ \`replacement\` و پراکندگی افراد را با scatter plot نشان دهید. **حل:** میانگین=۱۸، میانه=۱۴، SD≈۱۱٫۴۰۱۸. هنگام export محور زمان (دقیقه) و نوع آمار را درج کنید. فایل بومی \`.pzfx\` ساخته نشده است.

## مسیر Python / Jupyter

**آماده‌سازی:** Jupyter Notebook یا VS Code، همراه NumPy و pandas. فایل CSV را نسبت به مسیر جاری صریح تعیین کنید. در سلول نخست:

\`\`\`python
import numpy as np
import pandas as pd
d = pd.read_csv("data/M05_module.csv")
assert list(d["wait"]) == [10,12,14,16,18]
x = d["wait"].to_numpy(dtype=float)
print("A", np.mean(x))
print("Median", np.median(x))
print("G", np.exp(np.mean(np.log(x))))
print("H", len(x)/np.sum(1/x))
print("SD sample", np.std(x, ddof=1))
print("Replacement", d["replacement"].mean(), d["replacement"].median())
\`\`\`

**تمرین Y1:** پنج شاخص بالا را محاسبه و با نتایج مرجع مقایسه کنید. **حل:** ۱۴، ۱۴، ۱۳٫۷۰۶۹، ۱۳٫۴۱۱۴، ۳٫۱۶۲۳.

**تمرین Y2:** \`np.std(x)\` را با \`np.std(x,ddof=1)\` مقایسه کنید. **حل:** مقدار اول $\sqrt{8}=۲٫۸۲۸۴$ (مخرج n)، مقدار دوم $\sqrt{10}=۳٫۱۶۲۳$ (مخرج n−1) است. تفاوت از تعریف واریانس ناشی می‌شود.

**تمرین Y3:** اثر مقدار دور را در \`replacement\` بسنجید. **حل:** میانگین ۱۸، میانه ۱۴، SD نمونه≈۱۱٫۴۰۱۸. اگر دادهٔ بیمار واقعی بود، بررسی اعتبار اندازه‌گیری مقدم بر حذف می‌شد.

## هم‌ارزی، خطاهای مشترک و کیفیت

- Excel \`STDEV.S\`، R \`sd\`، pandas \`Series.std()\` و NumPy با \`ddof=1\` واریانس نمونه‌ای می‌دهند. \`np.std\` به‌صورت پیش‌فرض \`ddof=0\` دارد.
- تمایز دادهٔ کیفی از کمی، دادهٔ گمشده از صفر، و تکرار فنی از تکرار زیستی باید در هر ابزار حفظ شود.
- این کارگاه **۳ تمرین کاربردی در هر نرم‌افزار** دارد. اجرای Python/NumPy به‌صورت مستقل آزموده شده، اما اجرای Excel، SPSS، R و Prism با برنامهٔ اصلی در محیط حاضر انجام نشده است. مقادیر «مورد انتظار» را نباید به‌عنوان اسکرین‌شات یا گزارش اجرای واقعی معرفی کرد.

## مستندات رسمی

- Excel: https://support.microsoft.com/en-us/excel
- R: https://stat.ethz.ch/R-manual/R-devel/library/base/html/mean.html
- IBM: https://www.ibm.com/docs/en/spss-statistics/32.0.0?topic=features-frequencies
- Prism: https://www.graphpad.com/guides/prism/latest/statistics/stat_howto_columnstatistics.htm
- NumPy: https://numpy.org/doc/stable/reference/generated/numpy.std.html
- Python statistics: https://docs.python.org/3/library/statistics.html

</div>