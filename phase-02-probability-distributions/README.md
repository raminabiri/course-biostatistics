<div dir="rtl">

# فاز ۲ — احتمال و توزیع‌های آماری

نسخهٔ توسعه‌یافتهٔ ۱۲ درس با ۳۶۰ تمرین عمومی و ۱۸۰ تمرین عملی پاسخ‌دار جدید. همهٔ سناریوها آموزشی و داده‌ها ساختگی‌اند. برای مطالعه، درس مستقل را باز کنید؛ متن یکپارچهٔ قدیمی در هر ماژول جهت حفظ مسیرهای قبلی باقی مانده و اکنون به درس‌های توسعه‌یافته پیوند دارد.

| ماژول | موضوع | درس‌نامه | تمرین‌ها و راهنمای پنج نرم‌افزار |
|---|---|---|---|
| M09 | احتمال و رویداد | [درس 1](M09-probability-bayes/lessons/L1-events.md) | [۳۰ عمومی + ۱۵ عملی](M09-probability-bayes/exercises/rewrite-L1.md) |
| M09 | احتمال شرطی و استقلال | [درس 2](M09-probability-bayes/lessons/L2-conditional.md) | [۳۰ عمومی + ۱۵ عملی](M09-probability-bayes/exercises/rewrite-L2.md) |
| M09 | قضیه بیز | [درس 3](M09-probability-bayes/lessons/L3-bayes.md) | [۳۰ عمومی + ۱۵ عملی](M09-probability-bayes/exercises/rewrite-L3.md) |
| M10 | دوجمله‌ای | [درس 1](M10-discrete-distributions/lessons/L1-binomial.md) | [۳۰ عمومی + ۱۵ عملی](M10-discrete-distributions/exercises/rewrite-L1.md) |
| M10 | پواسون و دوجمله‌ای منفی | [درس 2](M10-discrete-distributions/lessons/L2-counts.md) | [۳۰ عمومی + ۱۵ عملی](M10-discrete-distributions/exercises/rewrite-L2.md) |
| M10 | فوق‌هندسی | [درس 3](M10-discrete-distributions/lessons/L3-hypergeometric.md) | [۳۰ عمومی + ۱۵ عملی](M10-discrete-distributions/exercises/rewrite-L3.md) |
| M11 | نرمال و z | [درس 1](M11-continuous-distributions-normality/lessons/L1-normal.md) | [۳۰ عمومی + ۱۵ عملی](M11-continuous-distributions-normality/exercises/rewrite-L1.md) |
| M11 | لگ‌نرمال و نمایی | [درس 2](M11-continuous-distributions-normality/lessons/L2-positive.md) | [۳۰ عمومی + ۱۵ عملی](M11-continuous-distributions-normality/exercises/rewrite-L2.md) |
| M11 | t، کای‌دو، F و Q–Q | [درس 3](M11-continuous-distributions-normality/lessons/L3-reference.md) | [۳۰ عمومی + ۱۵ عملی](M11-continuous-distributions-normality/exercises/rewrite-L3.md) |
| M12 | توزیع نمونه‌گیری | [درس 1](M12-sampling-distribution-clt/lessons/L1-sampling.md) | [۳۰ عمومی + ۱۵ عملی](M12-sampling-distribution-clt/exercises/rewrite-L1.md) |
| M12 | خطای استاندارد | [درس 2](M12-sampling-distribution-clt/lessons/L2-standard-error.md) | [۳۰ عمومی + ۱۵ عملی](M12-sampling-distribution-clt/exercises/rewrite-L2.md) |
| M12 | LLN و CLT | [درس 3](M12-sampling-distribution-clt/lessons/L3-clt.md) | [۳۰ عمومی + ۱۵ عملی](M12-sampling-distribution-clt/exercises/rewrite-L3.md) |

## بازتولید محاسبات

- [مرجع فرمول‌ها](DISTRIBUTIONS_REFERENCE_REWRITE.md)
- [اسکریپت M09–M10](validate_m09_m10.py) · [داده‌ها و نمودارها](generated_m09_m10/)
- [اسکریپت M11–M12](validate_m11_m12.py) · [داده‌ها و نمودارها](generated_m11_m12/)
- [گزارش ممیزی اولیه](REWRITE_AUDIT_2026-12-29.md) · [گزارش مرحلهٔ اول](QUALITY_CONTROL_REPORT_2026-12-30.md) · [گزارش تجمیعی جدید](QUALITY_CONTROL_REPORT_PHASE02.md)

برای اجرای Python از این پوشه با NumPy، SciPy و Matplotlib:

```bash
python validate_m09_m10.py --out generated_m09_m10
python validate_m11_m12.py --out generated_m11_m12
```

تعداد تمرین‌ها تأیید شده است، ولی کنترل کیفیت نهایی همهٔ فایل‌های اولیه، تمام راه‌حل‌ها و اجرای پنج نرم‌افزار هنوز تکمیل نشده است.

</div>
