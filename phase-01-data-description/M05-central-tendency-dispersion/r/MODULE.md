<div dir="rtl">

# M05 در R

در پوشهٔ ماژول اجرا کنید `Rscript --vanilla r/M05_module.R`. mean و median مرکز را می‌دهند. range دو عدد کمینه و بیشینه برمی‌گرداند. diff عدد دوم منهای اول را می‌دهد. var و sd از تعریف نمونه‌ای بهره می‌گیرند. طول بردار با length وارد مخرج SE می‌شود. خروجی نام‌گذاری‌شده را با پاسخ تشریحی مقایسه کنید.

## خروجی را با نشانه‌های روشن چاپ کنید

در پوشهٔ ماژول، این خط‌ها را در **Console** اجرا کنید:

```r
d <- read.csv("data/M05_module.csv")
c(before = mean(d$wait), after = mean(d$replacement))
c(before = median(d$wait), after = median(d$replacement))
c(SD = sd(d$wait), SEM = sd(d$wait) / sqrt(length(d$wait)))
```

خط اول جدول را باز می‌کند. سه خط بعدی به‌ترتیب میانگین‌های ۱۴ و ۱۸، میانه‌های ۱۴ و ۱۴، و مقدارهای حدود ۳٫۱۶ و ۱٫۴۱ را می‌دهند. `length` در این فایل پنج مقدار را می‌شمارد، چون در ستون زمان اولیه گمشدگی نداریم.

<details>
<summary>فیلم و مرجع نوشتاری</summary>

**مقدماتی.** نمونهٔ کاربرد sd را ببینید. دادهٔ این تمرین مقدار گمشده ندارد. [ویدیوی sd در R و متن همراه](https://statisticsglobe.com/standard-deviation-in-r-sd-function) · [مرجع رسمی sd](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/sd.html)

</details>

[بازگشت به درس](../lessons/README.md) · [پاسخ‌ها](../solutions/module.md)

</div>
