<div dir="rtl">

# M07 در R

از پوشهٔ ماژول بزنید `Rscript --vanilla r/M07_module.R`. در xtabs، سمت چپ count یعنی مقدار شمار هر ردیف جمع شود. مرکز سطر و وضعیت ستون است. `prop.table(valid,1)` سهم‌ها را در هر سطر محاسبه می‌کند. اگر ۲ بدهید سهم‌های هر ستون به دست می‌آید. ستون unknown پیش از محاسبهٔ درصدهای معتبر کنار گذاشته شده است.

<details>
<summary>فیلم و مرجع نوشتاری</summary>

**مقدماتی.** بخش ویدیویی درصدهای سطر و ستون را ببینید. فیلم از tbl_cross بهره می‌گیرد. اسکریپت تمرین با R پایه است. [فیلم و نوشتهٔ دانشگاه ایالتی کلرادو](https://psy652.colostate.edu/pre-study/m05-ps1-descriptive-stats.html) · [مرجع prop.table](https://stat.ethz.ch/R-manual/R-devel/library/base/html/proportions.html)

</details>

[بازگشت به درس](../lessons/README.md) · [پاسخ‌ها](../solutions/module.md)

## یک شمار، سه مخرج

از پوشهٔ ماژول در Console بنویسید `d <- read.csv("data/M07_module.csv")` و سپس `t <- xtabs(count ~ center + status, data = d)`. جدول `t` را چاپ کنید و خانهٔ `t["A", "positive"]` را پیدا کنید. مخرج‌ها را با `sum(t["A", ])`، `sum(t["A", c("positive", "negative")])` و `sum(t[, "positive"])` بسازید. باید ۵۰، ۴۰ و ۲۰ به دست آیند. ۱۲ را جداگانه بر هر کدام تقسیم کنید.

</div>
