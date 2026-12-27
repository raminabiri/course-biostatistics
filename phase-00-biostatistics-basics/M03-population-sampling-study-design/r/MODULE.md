<div dir="rtl">

# M03 در R

از پوشهٔ ماژول اجرا کنید `Rscript --vanilla r/M03_module.R`. `order(frame$u,frame$id)` شمارهٔ ردیف‌ها را در ترتیب خواسته‌شده می‌دهد. سپس با `head(...,10)` ده ردیف مرتب را می‌گیریم. میانگین htn همین سهم کد ۱ است. در فایل کارآزمایی، نخست از ترتیب اولیه چهار نفر می‌گیریم و بعد همان چهار نفر را مرتب می‌کنیم.

خروجی ۰٫۲۷۵، ۰٫۴ و ۱۲٫۵ و جدول چهارنفرهٔ کارآزمایی است.

## سه خروجی را جداگانه بسازید

از پوشهٔ ماژول، در **Console** این خط‌ها را به‌ترتیب اجرا کنید:

```r
frame <- read.csv("data/M03_frame.csv")
ordered <- frame[order(frame$u, frame$id), ]
sample10 <- head(ordered, 10)
head(sample10$id, 1)
c(realized = sum(sample10$htn), n = nrow(sample10))
mean(sample10$htn)
```

خروجی نخست ۵۵۲ است. خط بعدی ۴ و ۱۰ را کنار هم می‌گذارد و خط آخر ۰٫۴ است. اگر خط نخست پیام نبود فایل می‌دهد، `getwd()` را اجرا کنید. باید پوشهٔ ماژول را ببینید، یعنی همان پوشه‌ای که زیرپوشهٔ `data` در آن است.

<details>
<summary>فیلم و مرجع نوشتاری</summary>

**مقدماتی.** [فیلم مرتب‌سازی داده در R از Statistics Globe](https://www.youtube.com/watch?v=ChgnPOmid5Y) · [مستندات رسمی order](https://stat.ethz.ch/R-manual/R-devel/library/base/html/order.html). بخش `order` در R پایه کافی است.

</details>

[بازگشت به درس](../lessons/README.md) · [پاسخ‌ها](../solutions/module.md)

</div>
