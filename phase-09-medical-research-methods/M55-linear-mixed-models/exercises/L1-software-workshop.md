<div dir="rtl">

# M55.01 — کارگاه تکمیلی پنج نرم‌افزار

داده [M55_repeated.csv](../data/M55_repeated.csv) ساختگی است؛ شش فرد مستقل و ۱۸ مشاهده. پاسخ‌ها مقادیر مرجع محاسباتی هستند، نه ادعای اجرای جدید نرم‌افزار. مدل هدف: y = beta0 + beta1*time + b_id + error، با REML و عرض تصادفی. زمان عددی است.

## Excel

### E1 — شیب درون فردی
CSV را در A1:C19 وارد کنید. در D2 فرمول `=AVERAGEIF($A$2:$A$19,A2,$C$2:$C$19)`، در E2 فرمول `=C2-D2` و در F2 فرمول `=B2-1` را وارد و تا سطر ۱۹ تکثیر کنید. در J2 بنویسید `=SUMPRODUCT(E2:E19,F2:F19)/SUMSQ(F2:F19)`.
**پاسخ:** 23/12 = 1.916667؛ اثر تغییر زمان درون فرد، نه اختلاف سطح بین افراد.

### E2 — واریانس و ICC
در G2 بنویسید `=E2-$J$2*F2` و تکثیر کنید. در J3 بنویسید `=SUMSQ(G2:G19)/11`. میانگین شش فرد را از D2,D5,D8,D11,D14,D17 در H2:H7 کپی کنید. J4: `=VAR.S(H2:H7)-J3/3`. J5: `=J4/(J4+J3)`.
**پاسخ:** واریانس خطا 0.356061، واریانس عرض 353.514626، ICC=0.998994. این روش مختص طرح متوازن حاضر است و جایگزین عمومی REML نیست.

### E3 — پیش‌بینی
J6: `=AVERAGE(C2:C19)-J2`. J7: `=J4/(J4+J3/3)`. J8: `=J6+J2`. J9: `=J8+J7*(D2-J8)`.
**پاسخ:** پیش‌بینی جمعیتی زمان یک 36.5، فرد اول حدود 11.675. برای فرد جدید انحراف فرد اول را استفاده نکنید.

## R

از پوشه ماژول اجرا کنید.

```r
d <- read.csv("data/M55_repeated.csv")
d$id <- factor(d$id)
m <- nlme::lme(y~time,random=~1|id,data=d,method="REML")
```

### R1 — ضرایب و عدم قطعیت
```r
summary(m)$tTable
intervals(m,which="fixed")
```
**پاسخ:** عرض 34.583333، شیب 1.916667. جدول شامل SE و آزمون t است؛ فاصله اطمینان را از خروجی بخوانید، نه از پراکندگی خام پاسخ‌ها.

### R2 — ICC و پیش‌بینی
```r
v <- as.numeric(nlme::VarCorr(m)[,"Variance"])
v[1]/sum(v)
head(data.frame(d,pop=predict(m,level=0),individual=predict(m,level=1)))
```
**پاسخ:** ICC حدود 0.998994؛ برای فرد اول زمان یک، pop=36.5 و individual≈11.675.

### R3 — تغییر مبدأ زمان
```r
d$tc <- d$time-1
mc <- nlme::lme(y~tc,random=~1|id,data=d,method="REML")
nlme::fixef(mc)
stopifnot(max(abs(fitted(m)-fitted(mc)))<1e-5)
```
**پاسخ:** عرض 36.5، شیب بدون تغییر. مرکز کردن زمان تفسیر عرض را تغییر می‌دهد، نه پیش‌بینی مدل.

## SPSS

CSV را وارد کنید؛ id شناسه و time متغیر عددی باشد. مسیر منو بسته به نسخه متفاوت است.

### S1 — برازش مدل
```spss
MIXED y WITH time
 /FIXED=INTERCEPT time | SSTYPE(3)
 /METHOD=REML
 /RANDOM=INTERCEPT | SUBJECT(id) COVTYPE(VC)
 /PRINT=SOLUTION TESTCOV.
```
**پاسخ مرجع:** شیب 1.916667 و عرض 34.583333. جدول Estimates of Fixed Effects را بخوانید.

### S2 — اجزای واریانس
در Covariance Parameters مقدار Intercept و Residual را استخراج کنید. در Transform > Compute Variable نسبت 353.514626/(353.514626+0.356061) را محاسبه کنید.
**پاسخ:** ICC≈0.998994؛ همبستگی مدل‌محور دو نوبت از یک فرد.

### S3 — مرکز کردن زمان
```spss
COMPUTE tc=time-1.
EXECUTE.
MIXED y WITH tc
 /FIXED=INTERCEPT tc | SSTYPE(3)
 /METHOD=REML
 /RANDOM=INTERCEPT | SUBJECT(id) COVTYPE(VC)
 /PRINT=SOLUTION.
```
**پاسخ:** عرض 36.5 و شیب 1.916667. اختلاف جزئی گردکردن مجاز است. اجرای SPSS هنوز تأیید نشده است.

## GraphPad Prism

### G1 — نمودار مسیر افراد
جدول XY با X=0,1,2 و شش سری Y بسازید؛ نقاط هر فرد را متصل کنید.
**پاسخ:** مسیرها صعودی و سطح اولیه متفاوت است. ۱۸ نقطه به معنی ۱۸ فرد مستقل نیست.

### G2 — مرکز کردن پاسخ
برای هر فرد میانگین سه پاسخ را کم کنید و جدول XY دوم بسازید. برای فرد اول میانگین 35/3 است.
**پاسخ:** مقادیر فرد اول −1.666667، 0.333333، 1.333333. تفاوت سطح حذف می‌شود، اما روند زمانی باقی می‌ماند.

### G3 — مقایسه تغییر فردی
برای هر فرد (y2−y0)/2 را در جدول Column وارد کنید: 1.5,2,2,2,1.5,2.5. میانگین را با Column statistics محاسبه کنید.
**پاسخ:** 1.916667. برابری با شیب مدل ناشی از طرح متوازن سه زمان حاضر است. SE این شش شیب لزوماً SE مدل مختلط نیست. برای برازش دقیق مدل هدف از R یا SPSS استفاده کنید؛ تحلیل repeated-measures با زمان طبقه‌ای همان مدل نیست. اجرای Prism تأیید نشده است.

## Python

```python
import pandas as pd
import statsmodels.formula.api as smf
d = pd.read_csv("data/M55_repeated.csv")
m = smf.mixedlm("y ~ time", d, groups=d["id"]).fit(reml=True)
```

### P1 — ضرایب
```python
print(m.summary())
print(m.converged)
print(m.fe_params)
```
**پاسخ مرجع:** عرض 34.583333 و شیب 1.916667. همگرایی و هشدارهای بهینه‌ساز را بررسی کنید؛ خروجی نامتقارب را معتبر گزارش نکنید.

### P2 — واریانس و ICC
```python
tau2 = m.cov_re.iloc[0,0]
sigma2 = m.scale
print(tau2, sigma2, tau2/(tau2+sigma2))
```
**پاسخ مرجع:** 353.514626، 0.356061، 0.998994؛ اختلاف عددی بهینه‌ساز ممکن است.

### P3 — پیش‌بینی شرطی
```python
new = pd.DataFrame({"time":[1]})
pop = float(m.predict(new).iloc[0])
individual = pop + float(m.random_effects[1].iloc[0])
print(pop, individual)
```
**پاسخ مرجع:** 36.5 و حدود 11.675. برای شناسه جدید random_effects شناسه دیگری را اضافه نکنید.

## کنترل کیفیت و مستندات

- داده اصلی تغییر نکرده است. تمرین‌ها آموزشی و پاسخ‌ها مرجع هستند.
- اجرای جدید R، Python، Excel، SPSS و Prism در این کارگاه انجام نشده است.
- مستندات: [nlme lme](https://stat.ethz.ch/R-manual/R-devel/library/nlme/html/lme.html)، [statsmodels MixedLM](https://www.statsmodels.org/stable/generated/statsmodels.regression.mixed_linear_model.MixedLM.html). پیوند دوم در این نوبت مستقلاً بازبینی نشده است.
- [تمرین‌های تکمیلی نظری](L1-extension.md) و [پاسخ‌ها](../solutions/L1-extension.md).

</div>
