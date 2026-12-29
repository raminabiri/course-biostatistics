<div dir="rtl">

# M71 / Lesson 71.1 — ۱۵ کارگاه نرم‌افزاری پاسخ‌دار
**Disease Mapping, SIR, Empirical Bayes, Global/Local Moran and Spatial Scan**

داده‌های پایه: `../data/M71_L1.csv` (چهار مکان A—B—C—D)، `../data/M71_grid16_synthetic.csv` (شبکه مصنوعی ۴×۴ شامل ۱۶ منطقه)، و `../data/M71_M72_rook_undirected_edges.csv` (۲۴ پیوند rook). داده‌ها فاقد موقعیت واقعی بیمار هستند. آزمون مکانی بر ۴ ناحیه برای تفسیر استنباطی معتبر نیست. تمرین‌ها جداگانه طراحی شده‌اند؛ اجرای Microsoft Excel، SPSS، Prism و R در محیط تهیه مستقیماً تأیید نشده است.

## Excel — ۳ تمرین

### XL-01 — محاسبه SIR و کنترل تقسیم بر صفر
**مسئله:** CSV چهارنقطه‌ای را وارد کنید: A=area، B=x، C=observed، D=expected. در E2 از `=IF(D2>0,C2/D2,NA())` استفاده و تا E5 کپی کنید.
**پاسخ:** به ترتیب [۱،۲،۴،۵]. برای expected=0، SIR عدد معناداری ندارد؛ به‌جای صفر یا عدد ساختگی، داده را علامت‌گذاری و علت صفر را بررسی کنید.

### XL-02 — هموارسازی ثابت در برابر EB واقعی
**مسئله:** با prior Gamma(shape=5,rate=5) در F2 بنویسید `=(C2+5)/(D2+5)` و آن را گسترش دهید.
**پاسخ:** [۱،۱٫۵،۱۳/۷≈۱٫۸۵۷۱،۱۰/۶≈۱٫۶۶۶۷]. این **پیشین ثابت** است، نه Empirical Bayes؛ برای EB باید a,b را از مشاهدات مناطق برآورد کرد. workbook تکمیلی ستون EB plug-in با hyperparameter برآوردشده Python دارد.

### XL-03 — کنترل Moran با جدول ۴منطقه‌ای
**مسئله:** از SIR [1,2,4,5] میانگین ۳ و انحراف‌ها [−2,−1,1,2] را در ستون F بسازید؛ پیوندهای A–B، B–C، C–D را ثبت کنید.
**پاسخ تشریحی:** مجموع حاصل‌ضرب‌های روی سه پیوند بی‌جهت ۲−۱+۲=۳؛ با دوبار شمارش یال‌ها (جهت‌دار) برابر ۶. `S0=6`، `sum(z²)=10`، n=4، پس Moran I=(4/6)×(6/10)=0.4. Excel به‌صورت پیش‌فرض آزمون permutation رسمی یا LISA ندارد؛ این تمرین کنترل جبر است، نه p-value.

## R — ۳ تمرین

### R-01 — Global Moran بر شبکه ۱۶ ناحیه‌ای
**مسئله و کد:**
```r
d <- read.csv("data/M71_grid16_synthetic.csv")
d <- d[order(d$grid_row,d$grid_col), ]
d$sir <- d$observed/d$expected
stopifnot(nrow(d)==16, all(d$expected>0))
library(spdep)  # install.packages("spdep") if necessary
xy <- as.matrix(d[,c("grid_col","grid_row")])
nb <- dnearneigh(xy, d1=0, d2=1.01, longlat=FALSE)
lw <- nb2listw(nb, style="B", zero.policy=TRUE)
print(moran.test(d$sir,lw))
print(moran.mc(d$sir,lw,nsim=1999))
```
**پاسخ کنترل:** Moran I محاسبه دستی با وزن دودویی rook تقریباً −0.00394 است. p-value جایگشتی به قرارداد tail و مولد تصادفی وابسته است؛ Python با ۱۹۹۹ جابه‌جایی و seed=20261229 مقدار یک‌طرفه ≈0.379 به دست داده است. انتظار برابری دقیق p بین R و Python بدون یکسان‌سازی permutations نداشته باشید.

### R-02 — EB با برآورد hyperparameter
**مسئله:** به‌جای ثابت فرض کردن prior، از Gamma-Poisson marginal استفاده کنید. اگر `MASS` نصب است:
```r
library(MASS)
fit <- glm.nb(observed ~ 1 + offset(log(expected)), data=d)
rr0 <- exp(coef(fit)[1])
a <- fit$theta
b <- a / rr0
d$eb <- (d$observed+a)/(d$expected+b)
print(c(a=a,b=b)); print(d$eb)
```
**پاسخ:** این روش یک prior مشترک Gamma با پارامترهای تخمین‌زده‌شده می‌سازد؛ مدل `glm.nb` با offset همان مخلوط Gamma-Poisson در ساختار intercept-only است. در n=16 ممکن است `theta` بسیار بزرگ و likelihood تخت باشد؛ همگرایی و SE آن را بررسی کنید. از `(O+5)/(E+5)` با a,b ثابت به‌عنوان EB یاد نکنید.

### R-03 — Local Moran و تعدد آزمون
**مسئله:** روی همان W و همان متغیر، `localmoran_perm` را اجرا کنید:
```r
set.seed(20261229)
loc <- localmoran_perm(d$sir,lw,nsim=999,zero.policy=TRUE)
print(loc)
```
**پاسخ:** برای هر ۱۶ ناحیه آماره محلی و معیار permutation گزارش می‌شود؛ وجود ۱۶ آزمون، احتمال false-positive را زیاد می‌کند. p-value خام را با `p.adjust(...,method="BH")` برای FDR اصلاح کنید؛ نام ستون p شبیه‌سازی را متناسب با نسخه واقعی `spdep` با `colnames(loc)` پیدا کنید. اگر داده کم‌شمار باشد تفسیر LISA روی SIR خام محدود است.

## SPSS — ۳ تمرین

### SP-01 — SIR بر داده واردشده
**مسئله:** چهار ناحیه را با File → Import Data → CSV باز کنید؛ سپس:
```spss
COMPUTE sir=$SYSMIS.
IF (expected > 0) sir=observed/expected.
EXECUTE.
```
**پاسخ:** A=1، B=2، C=4، D=5. مقدار missing برای تقسیم نامعتبر را حفظ کنید؛ SPSS نقشه خوشه مکانی معتبر بدون هندسه و روال تخصصی نمی‌سازد.

### SP-02 — هموارسازی پیشین ثابت
**مسئله:** `COMPUTE fixed_bayes=(observed+5)/(expected+5). EXECUTE.`
**پاسخ:** A=1.000، B=1.500، C≈1.857، D≈1.667. برچسب این تحلیل را fixed-prior Bayesian shrinkage بگذارید، نه Empirical Bayes تخمین‌زده‌شده.

### SP-03 — خروجی استاندارد برای R
**مسئله:** داده ۱۶ ناحیه‌ای را import، متغیرهای `area_id,grid_row,grid_col,observed,expected` را کنترل، و داده پاک‌شده را به CSV export کنید.
**پاسخ:** ۱۶ شناسه یکتا و expected مثبت. از SPSS برای آماده‌سازی/کنترل داده استفاده کنید؛ اجرای `moran.mc` و `localmoran_perm` را در R انجام دهید. هیچ ماژول مخفی SPSS به‌عنوان پیاده‌سازی فرضی LISA معرفی نشده است.

## GraphPad Prism — ۳ تمرین

### PR-01 — SIR در جدول Column
**مسئله:** شناسه چهار ناحیه و نسبت‌ها [1,2,4,5] را در جدول مناسب نمایش گروهی وارد و نمودار bar یا dot ایجاد کنید.
**پاسخ:** D بیشترین SIR=5 را دارد، اما E_D=1 است؛ رنگ/ارتفاع بیشتر بدون CI به معنی بالاترین ریسک با قطعیت کافی نیست.

### PR-02 — مقایسه خام با fixed shrinkage
**مسئله:** داده SIR و posterior fixed-prior را در جدول grouped قرار دهید و با دو سری نشان دهید.
**پاسخ:** D از 5 به 1.667 و C از 4 به 1.857 نزدیک‌تر به یک می‌شود، زیرا داده کم‌اطلاع است. این یک illustration prior-dependent است؛ نتایج واقعی می‌تواند به prior حساس باشد.

### PR-03 — انتشار صحیح نقشه/نمودار
**مسئله:** نمودار SIR را با یادداشت `Synthetic areas, expected counts 1–10, no patient coordinates` صادر کنید. آیا امکان استنباط hotspot با Moran در Prism استاندارد وجود دارد؟
**پاسخ:** خیر. Prism برای نمایش این جدول مناسب است، اما GIS polygon، adjacency inferential، local Getis–Ord و spatial scan از توان استاندارد این تمرین نیستند. مسیر صحیح R/Python یا SaTScan است.

## Python — ۳ تمرین

### PY-01 — SIR و Moran دستی
**کد:**
```python
import pandas as pd, numpy as np
d=pd.read_csv("data/M71_grid16_synthetic.csv")
e=pd.read_csv("data/M71_M72_rook_undirected_edges.csv")
ids=d.area_id.tolist(); ix={a:k for k,a in enumerate(ids)}
W=np.zeros((16,16))
for a,b in zip(e.from_area,e.to_area):
 i,j=ix[a],ix[b]; W[i,j]=W[j,i]=1
x=(d.observed/d.expected).to_numpy(); z=x-x.mean()
I=(len(x)/W.sum())*(z@W@z)/(z@z)
print(I)
```
**پاسخ آزموده:** Moran I≈−0.0039438613؛ مقدار نزدیک صفر اثبات استقلال یا نبود خوشه نیست و به W وابسته است. برای permutation باید یک جایگشت مشترک روی هر بردار اعمال شود، نه دو جایگشت جدا در صورت.

### PY-02 — Monte Carlo Moran
**کد:**
```python
rng=np.random.default_rng(20261229)
sims=[]
for _ in range(1999):
 zp=rng.permutation(z)
 sims.append((len(z)/W.sum())*(zp@W@zp)/(zp@zp))
p=(1+sum(v>=I for v in sims))/(len(sims)+1)
print(p)
```
**پاسخ آزموده:** p≈0.379 (آزمون یک‌طرفه نسبت به I مشاهده‌شده با ۱۹۹۹ جایگشت). p-value به‌شکل tail-specific تعریف شده و اندازه نمونه و تعداد permutation محدود است.

### PY-03 — empirical Bayes برآوردی
**کد:**
```python
from scipy.special import gammaln
from scipy.optimize import minimize
o=d.observed.to_numpy(); E=d.expected.to_numpy()
def loss(logab):
 a,b=np.exp(logab)
 return -sum(gammaln(o+a)-gammaln(a)-gammaln(o+1)
             +a*np.log(b/(b+E))+o*np.log(E/(b+E)))
fit=minimize(loss,np.log([5.,5.]),method="L-BFGS-B",bounds=[(-6,8),(-6,8)])
a,b=np.exp(fit.x)
posterior=(o+a)/(E+b)
print(fit.success,a,b,posterior)
```
**پاسخ آزموده با scipy 1.17.0:** fit.success=True؛ a≈2980.96 و b≈2375.50. برآورد نزدیک مرز بزرگ prior و تنها ۱۶ منطقه به معنی حساسیت شدید به داده است؛ اندازه اثر EB و بازه عدم‌قطعیت واقعی باید با مدل و prior تحلیل حساسیت شود. این محاسبه با روش fixed-prior متفاوت است.

## راهنمای مقاله و QA
در گزارش، CRS، واحد مشاهده، زمان، منبع expected count، نوع وزن W، تعداد همسایه، روش آزمون permutation، نوع اصلاح تعدد، تعداد منطقه با داده گمشده، و مرزهای محرمانگی را ذکر کنید. نقشه `grid_row/grid_col` یک شبکه مصنوعی بدون مختصات واقعی است. اجرای R، Excel، SPSS و Prism روی دستگاه تهیه محتوا انجام نشده و اعداد مقایسه‌ای از Python یا محاسبه دستی مستند شده‌اند.

</div>