<div dir="rtl">

# M74 — کارگاه ۱۵ تمرینی پاسخ‌دار

داده اول [چهار مشاهده](data/M74_L1.csv)؛ داده دوم [۱۲ MIC مصنوعی](data/M74_MIC_trend.csv). کد Python درست‌نمایی اجرا شده است؛ R و رابط‌های تجاری در این محیط اجرا نشده‌اند.

## Excel
۱. ستون C و D فایل اول؛ `=AVERAGE(C2:C5)` و `=AVERAGE(D2:D5)`؛ پاسخ ۳٫۵ و ۵٫۵.
۲. `=GEOMEAN(D2:D5)`؛ پاسخ 4.756828؛ این سقف است، نه برآورد GMT.
۳. E2=`=IF(OR(C2>6,AND(C2=6,B2="interval")),1,0)`، F2=`=IF(D2>6,1,0)` تا ردیف ۵؛ میانگین E=.25 و F=.5. Excel پایه مدل بازه‌ای آماده ندارد؛ برآورد روند را با R/Python انجام دهید.

## SPSS
۱. Descriptives روی lower upper؛ میانگین ۳٫۵ و ۵٫۵.
۲. `COMPUTE definitely=(lower>6 OR (lower=6 AND kind="interval")).` و `COMPUTE possible=(upper>6).`؛ Descriptives میانگین .25 و .5.
۳. در داده جداگانه تیترهای مثبت 40,80,160، `COMPUTE lnt=LN(titer).` سپس میانگین lnt و نمای آن؛ GMT=80. این تحلیل برای تیتر دقیق است. SPSS پایه در این مسیر رگرسیون بازه‌ای MIC ندارد؛ تحلیل معمول روی upper نادرست است.

## Prism
۱. XY شناسه در X، دو سری کران؛ شکل نشان می‌دهد فقط نمونه ۴ دقیق است. میانگین سری‌ها ۳٫۵ و ۵٫۵ (با ورود به Column).
۲. خط افقی y=6 رسم کنید؛ تنها ۸ دقیق حتماً بالاتر، بازه (۴،۸] ممکن؛ سهم [.25,.5].
۳. در Column مقادیر ۴۰،۸۰،۱۶۰، تبدیل log و میانگین، بازتبدیل ۸۰. Prism در این راهکار رگرسیون درست‌نمایی بازه‌ای ندارد؛ منحنی بقا یا t-test عادی جانشین آن نیست.

## R
```r
d <- read.csv("data/M74_L1.csv")
print(c(mean(d$lower),mean(d$upper),exp(mean(log(d$upper)))))
print(c(mean(d$lower>6 | (d$lower==6 & d$kind=="interval")),mean(d$upper>6)))
library(survival)
x <- read.csv("data/M74_MIC_trend.csv")
x$L <- ifelse(x$lower==0,NA,log2(x$lower))
x$U <- log2(x$upper)
f <- survreg(Surv(L,U,type="interval2")~period,data=x,dist="gaussian")
print(f)
print(2^coef(f)[2])
```
پاسخ ۱: ۳٫۵،۵٫۵،4.756828. پاسخ ۲: .25 و .5. پاسخ ۳: α≈.9564، β≈1.5744، scale≈1.1737 و نسبت ≈2.9782؛ انتظار تطابق با Python، اما R اجرا نشده است. در R کران گمشده در Surv interval2 نشانگر ±∞ است. مستندات بسته: https://cran.r-project.org/package=survival

## Python
۱. فایل نخست را بخوانید؛ `statistics.mean` روی lower و upper پاسخ ۳٫۵،۵٫۵.
۲. پرچم قطعی `lower>6 or (lower==6 and kind=="interval")` و ممکن `upper>6`؛ میانگین .25 و .5.
۳. از پوشه ماژول اجرا کنید: `python python/mic_interval.py`. در کد، log2 حدها و مدل نرمال روی مقیاس تبدیل‌شده، پارامتر log σ، و CDF پایدار استفاده می‌شوند. خروجی اجراشده:
```text
mu,beta,sigma 0.9563898584860795 1.5744214004600483 1.173732433836519
median0,median1,ratio 1.9404481157966085 5.778965507171913 2.978160281703531
nll_full,null,LR,p 18.16569290083278 20.28070235938986 4.230018917114158 0.03971499794684778
```
نسبت میانه حدود ۲٫۹۸ و p تقریبی .0397. این فقط آزمون آموزشی با داده مصنوعی کوچک است.

</div>
