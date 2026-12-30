<div dir="rtl">

# ۷۳.۲ — کارگاه تحلیل غیرمحفظه‌ای در پنج نرم‌افزار

[داده غلظت–زمان](data/M73_L2.csv) در ساعت و واحد فرضی غلظت. AUC خطی تا ۴، λz و دنباله آموزشی.

**وضعیت اجرا:** اعداد مرجع با Python کنترل می‌شوند؛ اجرای مستقیم رابط Excel، SPSS و Prism و اجرای R در محیط فعلی تأیید نشده است. منوها ممکن است با نسخه فرق کنند؛ داده‌ها مصنوعی‌اند.


## Excel
۱. A2:A6 زمان، B2:B6 غلظت. `=MAX(B2:B6)` و `=INDEX(A2:A6,MATCH(MAX(B2:B6),B2:B6,0))`؛ پاسخ ۸ و ۱ ساعت.
۲. C3=`=(A3-A2)*(B3+B2)/2` تا C6 بکشید؛ SUM(C3:C6)=14.5؛ سهم‌ها ۴،۶،۳،۱٫۵.
۳. D4=`=LN(B4)` تا D6؛ E2=`=-SLOPE(D4:D6,A4:A6)`؛ نیمه‌عمر `=LN(2)/E2` و AUCinf `=SUM(C3:C6)+B6/E2`؛ پاسخ .693147، ۱، 15.942695.

## R
```r
d <- read.csv("data/M73_L2.csv")
t <- d$hour; c <- d$conc
print(c(max(c),t[which.max(c)]))
auc <- sum(diff(t)*(head(c,-1)+tail(c,-1))/2)
print(auc)
lambda <- -coef(lm(log(conc)~hour,data=tail(d,3)))[2]
print(c(lambda,log(2)/lambda,auc+tail(c,1)/lambda))
```
تمرین ۱: قله ۸ در ساعت ۱؛ ۲: AUC=14.5؛ ۳: λ=.693147 و t½=1 و AUCinf=15.942695. برای کاربرد واقعی PKNCA و قواعد پروتکل لازم‌اند؛ این کد بسته تخصصی نیست.

## SPSS
۱. داده را با نام‌های hour و conc وارد کنید؛ مرتب‌سازی hour، Descriptives برای max و مشاهده ردیف متناظر؛ ۸ و ۱.
۲. Syntax بعد از مرتب‌سازی:
```spss
SORT CASES BY hour.
COMPUTE area=(hour-LAG(hour))*(conc+LAG(conc))/2.
EXECUTE.
DESCRIPTIVES VARIABLES=area /STATISTICS=SUM.
```
پاسخ 14.5؛ اولین area گمشده منطقی است.
۳. با کپی داده فقط زمان‌های ۲–۴ را نگاه دارید، Compute lnconc=LN(conc) و Regression وابسته lnconc، مستقل hour. B=−.693147؛ با محاسبه دستی t½=1 و AUCinf=15.942695. SPSS پایه بسته NCA تخصصی نیست.

## GraphPad Prism
۱. XY زمان و غلظت؛ خواندن جدول: Cmax=8 و Tmax=1.
۲. Analyze، Area under curve، baseline صفر و دامنه ۰–۴؛ برای ذوزنقه خطی خروجی 14.5 انتظار می‌رود؛ دستی کنترل شود.
۳. جدول XY جداگانه فقط سه نقطه آخر و Y=ln(C)؛ Linear regression، شیب −.693147. محاسبه دستی نیمه‌عمر ۱ و دنباله 1.442695، AUCinf=15.942695؛ Prism جایگزین NCA تخصصی و قواعد BQL نیست.

## Python
```python
import csv, math, statistics as s
d=list(csv.DictReader(open("data/M73_L2.csv")))
t=[float(r["hour"]) for r in d]; c=[float(r["conc"]) for r in d]
print(max(c),t[c.index(max(c))]) # ۱
auc=sum((b-a)*(u+v)/2 for a,b,u,v in zip(t,t[1:],c,c[1:]))
print(auc) # ۲
lam=-s.linear_regression(t[-3:],[math.log(v) for v in c[-3:]]).slope
print(lam,math.log(2)/lam,auc+c[-1]/lam) # ۳
```
پاسخ ۱: (8,1)؛ ۲: 14.5؛ ۳: (.693147,1,15.942695). صفر فقط در AUC خطی وارد شده است، نه log.

</div>
