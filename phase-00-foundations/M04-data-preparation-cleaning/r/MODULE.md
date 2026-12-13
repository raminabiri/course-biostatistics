<div dir="rtl">

# M04 در R

از پوشهٔ ماژول اجرا کنید `Rscript --vanilla r/M04_module.R`. `ifelse` تبدیل قد را فقط برای شناسهٔ تأییدشده اجرا می‌کند. `replace` کد −۹۹ را در ستون نتیجه با NA عوض می‌کند. فرمول `ldl~pid` در aggregate یعنی LDL را برای هر شناسه خلاصه کن. `all.x=TRUE` در merge یعنی همهٔ افراد فایل نخست بمانند. خروجی سه سطر است و نفر سوم LDL ندارد.

## پیش و پس را برای دو شناسه کنار هم بگذارید

دستورهای زیر را از پوشهٔ ماژول در **Console** اجرا کنید. `ifelse` برای هر سطر شرط را وارسی می‌کند و مقدار ستون تازه را می‌سازد.

```r
d <- read.csv("data/M04_module_registry.csv")
d$height_cm <- ifelse(d$pid == 2, 100 * d$height_raw, d$height_raw)
d$sbp <- ifelse(d$sbp_raw == -99, NA, d$sbp_raw)
d[d$pid %in% c(2, 3), c("pid", "height_raw", "height_cm", "sbp_raw", "sbp")]
sum(!is.na(d$sbp))
```

برای شناسهٔ ۲ باید ۱٫۶۸ و ۱۶۸ را کنار هم ببینید. برای شناسهٔ ۳ مقدار فشار خام −۹۹ و فشار تحلیل `NA` است. خط آخر شمار فشارهای موجود را می‌دهد و باید ۲ باشد. هنوز ستون‌های ورودی را در همان جدول نگه داشته‌اید.

<details>
<summary>فیلم و مرجع نوشتاری</summary>

**متوسط.** پس از شناخت کلید، بخش merge و نگه‌داشتن ردیف‌های سمت چپ را ببینید. [فیلم پیوند داده در R پایه](https://www.youtube.com/watch?v=MLihEVEpJBg) · [مرجع رسمی merge](https://www.stat.ethz.ch/R-manual/R-patched/RHOME/library/base/html/merge.html)

</details>

[بازگشت به درس](../lessons/README.md) · [پاسخ‌ها](../solutions/module.md)

</div>
