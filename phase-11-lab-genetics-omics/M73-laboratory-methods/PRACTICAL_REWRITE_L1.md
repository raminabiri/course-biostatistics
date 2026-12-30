<div dir="rtl">

# ۷۳.۱ — کارگاه کالیبراسیون در پنج نرم‌افزار

داده [استاندارد](data/M73_L1.csv) شامل x,signal است؛ SD فرضی مستقل پاسخ ۰٫۳ است، نه SD باقیمانده خط بی‌نقص.

**وضعیت اجرا:** اعداد مرجع با Python کنترل می‌شوند؛ اجرای مستقیم رابط Excel، SPSS و Prism و اجرای R در محیط فعلی تأیید نشده است. منوها ممکن است با نسخه فرق کنند؛ داده‌ها مصنوعی‌اند.


## Excel
۱. CSV را وارد کنید؛ A2:A7 غلظت و B2:B7 سیگنال. در D2 بنویسید `=SLOPE(B2:B7,A2:A7)` و E2 `=INTERCEPT(B2:B7,A2:A7)`. پاسخ: ۳ و ۲.
۲. `=(12.5-E2)/D2` پاسخ ۳٫۵؛ کنترل: بین ۳ و ۴.
۳. `=3.3*0.3/D2` و `=10*0.3/D2` پاسخ .33 و 1؛ فقط نظری. برای QC 9.8,10,10.2 در J2:J4 از `=100*STDEV.S(J2:J4)/AVERAGE(J2:J4)` استفاده کنید: ۲٪.

## R
```r
d <- read.csv("data/M73_L1.csv")
f <- lm(signal~x,d)
# تمرین ۱
print(coef(f))
# تمرین ۲
print((12.5-coef(f)[1])/coef(f)[2])
# تمرین ۳
print(c(LOD=3.3*.3/coef(f)[2], LOQ=10*.3/coef(f)[2]))
print(100*sd(c(9.8,10,10.2))/10)
```
پاسخ ۱: عرض ۲ و شیب ۳؛ پاسخ ۲: ۳٫۵؛ پاسخ ۳: .33، 1 و ۲٪. `sigma(f)` تقریباً صفر است؛ SD واقعی ناشناخته است.

## SPSS
۱. CSV را وارد کنید و `REGRESSION /DEPENDENT signal /METHOD=ENTER x.` را اجرا کنید. B ثابت ۲ و x برابر ۳.
۲. در فایل آموزشی یک‌ردیفی با Compute Variable عبارت `(12.5-2)/3` را بسازید؛ پاسخ ۳٫۵. SPSS در این فرمان خودکار غلظت معکوس نمی‌دهد.
۳. در داده جداگانه QC سه ردیفی، Descriptives: میانگین ۱۰ و SD .2؛ CV=۲٪. برای حدها محاسبه دستی لازم است.

## GraphPad Prism
۱. جدول XY: x استاندارد و Y سیگنال؛ Linear regression؛ شیب ۳ و عرض ۲.
۲. در گردش کار standard curve، مجهول Y=12.5 با X خالی؛ interpolation اگر نسخه و تحلیل پشتیبانی کند: ۳٫۵؛ با معادله دستی کنترل کنید.
۳. جدول Column، سه QC؛ Column statistics: میانگین ۱۰، SD .2، CV=۲٪. این فقط دقت درون‌روزی است.
راهنما: https://www.graphpad.com/guides/prism/latest/curve-fitting/reg_interpolating_with_linear_or_n.htm

## Python
```python
import csv, statistics as s
d=list(csv.DictReader(open("data/M73_L1.csv")))
x=[float(r["x"]) for r in d]
y=[float(r["signal"]) for r in d]
b,a=s.linear_regression(x,y)
print(a,b) # ۱
print((12.5-a)/b) # ۲
print(3.3*.3/b,10*.3/b,100*s.stdev([9.8,10,10.2])/10) # ۳
```
پاسخ‌ها: (۲،۳)، سپس ۳٫۵، سپس (.33،1،۲٪). تکرار فنی را با تکرار زیستی اشتباه نگیرید.

</div>
