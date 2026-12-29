<div dir="rtl">

# M72 / Lesson 72.1 — ۱۵ کارگاه نرم‌افزاری با پاسخ
**SAR, CAR, GWR, Space–Time Counts and Outbreak Alerts**

**منشأ داده:** `../data/M72_L1.csv` (چهار هفته برای EWMA)، `../data/M72_area_month_panel_synthetic.csv` (۱۶ منطقه×۳۶ ماه=۵۷۶ ردیف)، و `../../M71-disease-mapping-spatial-clusters/data/M71_M72_rook_undirected_edges.csv` (همسایگی شبکه مصنوعی). تمرین سه ناحیه برای حل جبری SAR است؛ آن را تخمین آماری SAR از داده واقعی معرفی نکنید. `truth_outbreak` برچسب ناشناخته در دنیای واقعی است و تنها برای کنترل simulator استفاده می‌شود.

## Excel — ۳ تمرین

### XL-01 — حل جبری مکانی
**مسئله:** ۳ ناحیه A–B–C با بردار b=[1,2,3] و rho=0.5. ماتریس W با سطرهای `[0,1,0]`, `[0.5,0,0.5]`, `[0,1,0]` بسازید.
**اجرا:** در یک ناحیه 3×3 مقادیر `I−0.5W` را وارد، در بردار 3×1 مقادیر b را قرار دهید. در نسخه‌ای که array formula را پشتیبانی می‌کند، از `=MMULT(MINVERSE(matrix_range),b_range)` استفاده کنید.
**پاسخ:** y=[3,4,5]. با بازگرداندن به `y−0.5Wy` دقیقاً [1,2,3] بازسازی می‌شود. `MINVERSE` در ماتریس تکین خطا می‌دهد و شرط پایداری rho باید کنترل شود؛ این تخمین maximum likelihood نیست.

### XL-02 — EWMA دستی
**مسئله:** شمار چهار هفته [10,12,16,18] و lambda=0.25؛ z1=10. در B2:B5 داده‌ها را بگذارید و در C2=10 و C3=`=0.25*B3+0.75*C2` تعریف کنید. تا هفته چهارم گسترش دهید.
**پاسخ:** [10,10.5,11.875,13.40625]. مرز تمرینی 13 فقط در هفته چهارم عبور می‌شود؛ بدون کالیبراسیون `false alarm rate` این یک هشدار اپیدمیولوژیک معتبر نیست.

### XL-03 — جدول فضای×زمان
**مسئله:** پنل ۵۷۶ ردیفی را وارد و PivotTable با Rows=month، Columns=area_id و Values=sum(cases) بسازید؛ sum(expected) را نیز جدا ارائه کنید.
**پاسخ:** ۳۶ ماه و ۱۶ ناحیه باید موجود باشد و هیچ زوج area-month تکراری یا missing نباشد. PivotTable نشان می‌دهد چه زمانی موارد بالا رفته‌اند، ولی برآورد CAR یا GWR در Excel استاندارد موجود نیست.

## R — ۳ تمرین

### R-01 — حل SAR معلوم
```r
W <- matrix(c(0,.5,0,1,0,1,0,.5,0),3,3,byrow=TRUE)
# matrix() fills column order unless byrow=TRUE; check rows explicitly:
W <- rbind(c(0,1,0),c(.5,0,.5),c(0,1,0))
b <- c(1,2,3)
y <- solve(diag(3)-.5*W,b)
print(y); print(as.vector(y-.5*W%*%y))
```
**پاسخ:** y=[3,4,5] و معادله بازسازی b=[1,2,3]. `solve` جواب شرطی با rho معلوم می‌دهد؛ خطای مشاهده و تخمین پارامتر را حل نمی‌کند.

### R-02 — SAR lag در برابر SAR error و residual Moran
```r
library(spdep)
library(spatialreg)
p <- read.csv("data/M72_area_month_panel_synthetic.csv")
a <- aggregate(cbind(cases,expected) ~ area_id + grid_row + grid_col, p, sum)
a <- a[order(a$grid_row,a$grid_col), ]
a$log_sir <- log((a$cases+.5)/(a$expected+.5))
nb <- dnearneigh(as.matrix(a[,c("grid_col","grid_row")]),0,1.01,longlat=FALSE)
lw <- nb2listw(nb,style="W")
base <- lm(log_sir ~ grid_row+grid_col,data=a)
print(moran.test(resid(base),lw))
lagfit <- lagsarlm(log_sir ~ grid_row+grid_col,data=a,listw=lw)
errfit <- errorsarlm(log_sir ~ grid_row+grid_col,data=a,listw=lw)
print(c(lag_AIC=AIC(lagfit),error_AIC=AIC(errfit)))
```
**پاسخ و محدودیت:** ۱۶ میانگین منطقه‌ای داده کوچکی برای SAR است. کم بودن AIC در یکی از دو مدل ثابت نمی‌کند مکانیسم انتقال بیماری همان نوع است؛ اثرهای direct/indirect در SAR lag را با `impacts` و مفروضاتش بررسی کنید. اجرای R در محیط تهیه این فصل انجام نشده است؛ نسخه، همگرایی و warnings هنگام اجرای واقعی باید ثبت شوند.

### R-03 — GLM فضای×زمان با offset
```r
p <- read.csv("data/M72_area_month_panel_synthetic.csv")
p$sin12 <- sin(2*pi*p$month/12)
p$cos12 <- cos(2*pi*p$month/12)
fit <- glm(cases ~ factor(area_id)+sin12+cos12+truth_outbreak+
           offset(log(expected)), data=p, family=poisson())
print(exp(coef(fit)["truth_outbreak"]))
print(sum(residuals(fit,type="pearson")^2)/df.residual(fit))
```
**پاسخ کنترل Python:** نسبت نرخ event تقریباً 1.819 و CI95% محاسبه‌شده با مدل GLM حدود [1.665,1.988] است؛ داده شبیه‌سازی شده و `truth_outbreak` یک **oracle feature** است که در پیش‌بینی زودهنگام واقعی در دسترس نیست. این GLM دارای area fixed effects و فصل است، اما CAR random effects و AR1 را هنوز شامل نمی‌شود.

## SPSS — ۳ تمرین

### SP-01 — کلید یکتای پنل
**مسئله:** پنل ۵۷۶ سطری را import کنید؛ برای هر area_id تعداد ماه را بشمارید و duplicate area-month را با دستورهای Data → Identify Duplicate Cases یا مسیر متناظر نسخه کنترل کنید.
**پاسخ:** هر ۱۶ منطقه دقیقاً ۳۶ ماه دارد. سطرهای دارای نام مشابه و زمان یکسان باید بررسی شوند، نه اینکه خودکار جمع شوند؛ واحد تحلیل باید از ابتدا تعریف شود.

### SP-02 — نرخ و نمایش
**مسئله:** در Transform → Compute Variable، `sir=cases/expected` (با شرط expected>0) بسازید و میانگین شمار ماهانه را با Data → Aggregate یا گزارش مناسب محاسبه کنید.
**پاسخ:** ۵۷۶ نرخ منطقه×ماه و ۳۶ مجموع ماهانه قابل استخراج است. میانگین ساده نسبت‌ها معادل نسبت مجموع شمار به مجموع انتظار نیست؛ نسبت کل باید از `sum(cases)/sum(expected)` محاسبه شود.

### SP-03 — مسیر پژوهشی معتبر
**مسئله:** با `GENLIN` یا امکانات نسخه مربوط Poisson با offset را در صورت در دسترس بودن بررسی کنید و داده کامل را به CSV برای R صادر کنید.
**پاسخ:** SPSS به‌صورت پیش‌فرض برازش spatial lag SAR، CAR hierarchical و GWR را در یک منوی استاندارد تضمین نمی‌کند. اگر نسخه/ماژول GLM شما offset را پشتیبانی نکند، ادعای اجرای مدل نکنید و از R/Python استفاده کنید.

## GraphPad Prism — ۳ تمرین

### PR-01 — سری چهار هفته‌ای
**مسئله:** در XY table هفته=1..4 و شمار=[10,12,16,18] را نشان دهید.
**پاسخ:** نمودار صعودی به‌دست می‌آید؛ روند چهار هفته‌ای الزاماً طغیان نیست و در آن فصل/مخرج مشخص نشده است.

### PR-02 — نمایش EWMA
**مسئله:** همان XY graph را با سری دوم [10,10.5,11.875,13.40625] و خط افقی y=13 تکمیل کنید.
**پاسخ:** EWMA فقط در هفته ۴ از ۱۳ عبور می‌کند. این یک محاسبه externally-derived است، نه الگوریتم کنترل هشدار ویژه بیماری که Prism برازش کرده باشد.

### PR-03 — نشان‌دادن تفاوت مناطق
**مسئله:** از خروجی آماده ۱۶ منطقه، SIR های خلاصه‌شده و CI های معتبر را وارد و برای گزارش توصیفی رسم کنید.
**پاسخ:** نمودار خروجی باید تاریخ، denominator، روش CI و اینکه synthetic است را بنویسد. نمایش Prism جایگزین مدل CAR، Bayesian map یا GWR نیست؛ برچسب «spatially adjusted» به‌صورت ساختگی به چنین نموداری ندهید.

## Python — ۳ تمرین

### PY-01 — حل ماتریس SAR معلوم
```python
import numpy as np
W=np.array([[0,1,0],[.5,0,.5],[0,1,0]],float)
rho=.5; b=np.array([1.,2.,3.])
y=np.linalg.solve(np.eye(3)-rho*W,b)
print(y)
assert np.allclose(y,[3,4,5])
```
**پاسخ:** [3,4,5]. این حل جبر خطی شرطی با rho از پیش‌معلوم است، نه برآورد پارامتر وابستگی.

### PY-02 — EWMA و آستانه
```python
values=[10,12,16,18]; a=.25; z=[values[0]]
for v in values[1:]:
 z.append(a*v+(1-a)*z[-1])
print(z, [i+1 for i,v in enumerate(z) if v>13])
```
**پاسخ:** [10,10.5,11.875,13.40625] و هشدار فقط هفته چهارم. آستانه ۱۳ صرفاً آموزشی است، نه نرخ کاذب کنترل‌شده.

### PY-03 — Poisson پنل و برچسب `oracle`
```python
import pandas as pd, numpy as np
import statsmodels.api as sm
import statsmodels.formula.api as smf
p=pd.read_csv("data/M72_area_month_panel_synthetic.csv")
p["sin12"]=np.sin(2*np.pi*p.month/12)
p["cos12"]=np.cos(2*np.pi*p.month/12)
fit=smf.glm("cases ~ C(area_id) + sin12 + cos12 + truth_outbreak",
            data=p,family=sm.families.Poisson(),
            offset=np.log(p.expected)).fit()
print(np.exp(fit.params["truth_outbreak"]))
print(np.exp(fit.conf_int().loc["truth_outbreak"]))
```
**پاسخ آزموده با statsmodels 0.14.6:** RR=1.8191 و CI95% تقریبی [1.6649,1.9876]. این شبیه‌سازی برچسب `truth_outbreak` را برای کنترل بازیابی اثر در اختیار مدل قرار می‌دهد؛ برای الگوریتم هشدار واقعی باید مدل را **بدون دیدن برچسب دوره آینده** برازش، سپس رویداد را در holdout شناسایی کنید.

## تفسیر تخصصی
**CAR** نیازمند ماتریس مجاورت و prior با قیود/همگرایی قابل بررسی است؛ هیچ یک از کارگاه‌های Excel، SPSS یا Prism در این صفحه برازش CAR انجام نداده‌اند. **GWR** در داده ۱۶ناحیه‌ای با covariate محدود و bandwidth کوچک ممکن است ناپایدار باشد؛ قبل از ادعای برآورد محلی، داده بیشتر و validation مکانی لازم است. برای پیاده‌سازی پژوهشی SAR/GWR/CAR به مستندات `spatialreg`, `GWmodel`, `CARBayesST`, `PySAL` و `PyMC` مراجعه، نسخه‌ها را نصب و آزمون‌های همگرایی و قابلیت بازتولید را گزارش کنید. مقایسه آماری سه نرم‌افزار مالکیتی به‌عنوان پشتیبانی کامل انجام نشده است.

</div>