<div dir="rtl">

# M46-L1 — مسیرهای مستقل پنج نرم‌افزار + ۱۵ تمرین عملی حل‌شده
**دادهٔ مشترک:** [CSV](data/M46_crossplatform.csv)؛ ۸ سطر، متغیرهای `id, x, y, domain`. **نتایج مرجع:** شیب ۰٫۹۵۲۳۸۱، عرض ۱٫۲۱۴۲۸۶، R²=۰٫۹۰۷۰۲۹، SSE=۳٫۹۰۴۷۶۲، t(6)=۷٫۶۵۰۹، p=۰٫۰۰۰۲۶۰۴. داده ساختگی است.

## ۱. Microsoft Excel — پشتیبانی Full برای OLS ساده
Excel 365/2021: File → Open → انتخاب CSV یا Data → From Text/CSV (جداکننده comma). ستون x را در B2:B9 و y را در C2:C9 قرار دهید. ستون domain را در برازش وارد نکنید. اگر import ستون‌ها را در یک ستون قرار داد، delimiter را اصلاح کنید. Data → Data Analysis → Regression در صورت فعال بودن Analysis ToolPak؛ Input Y Range = C1:C9، Input X Range = B1:B9، گزینه Labels را متناسب با عنوان‌ها فعال کنید. در نسخه‌ای که ToolPak نیست: File → Options → Add-ins → Excel Add-ins → Go → Analysis ToolPak. مسیر منو ممکن است در macOS متفاوت باشد.

فرمول‌های قابل‌تکرار:
```excel
=SLOPE(C2:C9,B2:B9)
=INTERCEPT(C2:C9,B2:B9)
=RSQ(C2:C9,B2:B9)
=STEYX(C2:C9,B2:B9)
=FORECAST.LINEAR(5,C2:C9,B2:B9)
=COUNT(B2:B9)
```
برای محاسبه SSE ستون E از `=C2-($H$2+$H$3*B2)` استفاده کنید که H2 عرض و H3 شیب‌اند؛ سپس `=SUMSQ(E2:E9)`. برای CI شیب، SE شیب را با `=STEYX(C2:C9,B2:B9)/SQRT(DEVSQ(B2:B9))` و t بحرانی را با `=T.INV.2T(0.05,6)` بسازید. جداکنندهٔ آرگومان Excel بسته به locale ویرگول یا نقطه‌ویرگول است.

**Excel-01.** با SLOPE و INTERCEPT معادله را بسازید. **پاسخ:** ۰٫۹۵۲۳۸۱ و ۱٫۲۱۴۲۸۶؛ ضریب y به‌ازای واحد x گزارش می‌شود. با فرمول دستی `=SUMPRODUCT(B2:B9-AVERAGE(B2:B9),C2:C9-AVERAGE(C2:C9))/DEVSQ(B2:B9)` در نسخه‌های پشتیبان dynamic array تطبیق دهید.

**Excel-02.** R² و SSE را از دو روش حساب کنید. **پاسخ:** `RSQ` برابر ۰٫۹۰۷۰۲۹؛ SSE برابر ۳٫۹۰۴۷۶۲. `1-SSE/DEVSQ(C2:C9)` همان R² است. اگر مغایرت رخ داد، محدودهٔ سلول‌ها/نوع داده و وجود عرض از مبدأ را بررسی کنید.

**Excel-03.** پیش‌بینی میانگین در x=5 و باقیماندهٔ ردیف x=5 را بسازید. **پاسخ:** FORECAST.LINEAR≈۵٫۹۷۶۱۹؛ مشاهده ۶، پس باقیمانده≈۰٫۰۲۳۸۱. تفاوت residual یک فرد و uncertainty پیش‌بینی میانگین را توضیح دهید.

ذخیره: `M46_excel_practice.xlsx`؛ نمودار Scatter و خط Trendline را درج کنید. **محدودیت:** یک workbook معتبر Excel در این بازنویسی هنوز به GitHub اضافه نشده؛ کاربرگ با فرمول‌های فوق قابل ساخت است.

## ۲. R + RStudio — پشتیبانی Full
در RStudio پروژه/working directory را روی پوشهٔ ماژول قرار دهید و کد زیر را در Script باز کنید:
```r
d <- read.csv("data/M46_crossplatform.csv")
stopifnot(nrow(d)==8, all(complete.cases(d[c("x","y")])))
m <- lm(y ~ x, data=d)
summary(m)
confint(m)
predict(m, data.frame(x=5), interval="confidence")
predict(m, data.frame(x=5), interval="prediction")
plot(m, which=1)
plot(m, which=2)
cooks.distance(m)
```
تابع `lm` مدل خطی را با کمترین مربعات برازش می‌کند؛ `summary` ضریب‌ها، SE، t و R² را می‌دهد؛ `confint` CI پارامتر را و `predict(..., interval=...)` دو هدف متمایز برآورد را گزارش می‌کند. `plot(m, which=1)` residual vs fitted و `which=2` Q–Q plot است. بستهٔ `stats` همراه R نصب است.

**R-01.** ضرایب را با `coef(m)` و فرمول مرکزی بازسازی کنید. **پاسخ:** intercept=۱٫۲۱۴۲۸۶، slope=۰٫۹۵۲۳۸۱؛ `sum((d$x-mean(d$x))*(d$y-mean(d$y)))/sum((d$x-mean(d$x))^2)` همان شیب است.

**R-02.** CI 95% شیب و p مقدار را گزارش کنید. **پاسخ:** CI [۰٫۶۴۷۷۹۱،۱٫۲۵۶۹۷۱]؛ p≈۰٫۰۰۰۲۶۰۴. از `coef(summary(m))["x","Pr(>|t|)"]` بخوانید؛ نتیجه دربارهٔ فرض مدل است.

**R-03.** در x=5 فاصلهٔ میانگین و فردی را مقایسه کنید. **پاسخ:** CI میانگین [۵٫۲۶۱۸۶،۶٫۶۹۰۵۲] و PI فردی [۳٫۸۷۶۹۵،۸٫۰۷۵۴۳]. PI به‌دلیل پراکندگی فردی وسیع‌تر است.

اجرای یک‌مرحله‌ای: از داخل پوشه ماژول، `Rscript r/M46_crossplatform_validation.R`. [کد](r/M46_crossplatform_validation.R). `sessionInfo()` را در گزارش اجرا ثبت کنید.

## ۳. IBM SPSS Statistics — پشتیبانی Full
CSV را با File → Import Data → CSV یا File → Open → Data وارد کنید؛ در Variable View، `x` و `y` را Numeric با Measure=Scale تنظیم و id را شناسه قرار دهید. Analyze → Regression → Linear؛ Dependent=`y`، Independent=`x`، Method=Enter. از Statistics گزینه Estimates و Confidence intervals، از Plots نمودار ZPRED در برابر ZRESID و از Save مقادیر Predicted Values و Residuals را انتخاب کنید. اگر نام گزینه در نسخهٔ شما متفاوت است، Syntax زیر معادل قابل‌تکرار را فراهم می‌کند.

```spss
GET DATA
 /TYPE=TXT
 /FILE='data/M46_crossplatform.csv'
 /DELCASE=LINE
 /DELIMITERS=","
 /QUALIFIER='"'
 /ARRANGEMENT=DELIMITED
 /FIRSTCASE=2
 /VARIABLES=id F8.0 x F8.0 y F8.0 domain A32.
EXECUTE.
REGRESSION
 /DEPENDENT y
 /METHOD=ENTER x
 /STATISTICS COEFF R ANOVA CI(95)
 /SAVE PRED RESID.
```
اگر نسخهٔ SPSS در `GET DATA` مسیر relative را نپذیرد، مسیر کامل فایل را درج کنید. `REGRESSION` مدل OLS و جدول Model Summary، ANOVA، Coefficients تولید می‌کند. نمودار residual را از Graphs → Chart Builder بسازید. Syntax و Output را جدا ذخیره کنید.

**SPSS-01.** Coefficients را بازخوانی کنید. **پاسخ:** Constant≈۱٫۲۱۴۳ و x≈۰٫۹۵۲۴؛ Unstandardized B را گزارش کنید، نه صرفاً Beta استانداردشده.

**SPSS-02.** در Model Summary چه انتظاری دارید؟ **پاسخ:** R Square≈۰٫۹۰۷۰؛ Std. Error of Estimate≈\(\sqrt{0.650794}=0.806717\). R² بیانگر برازش درون نمونه است.

**SPSS-03.** Saved residual برای سطر x=5 چیست؟ **پاسخ:** ≈۰٫۰۲۳۸۱، چون مشاهده ۶ و پیش‌بینی≈۵٫۹۷۶۱۹ است. عدد با `PRED` و `RESID` ساخته‌شده کنترل شود.

**هشدار اجرا:** مراحل SPSS در محیط دارای نرم‌افزار در این نوبت اجرا نشده‌اند و خروجی واقعی Viewer تولید نشده است.

## ۴. GraphPad Prism — پشتیبانی Full برای رگرسیون خطی ساده
در Prism یک **XY table** بسازید. `x` را در ستون X و `y` را در ستون Y وارد کنید (هر نقطه یک جفت، بدون averaging خودکار). Analyze → XY analyses → Linear regression را انتخاب کنید؛ intercept را آزاد بگذارید، از گزینهٔ برازش خط مستقیم استفاده کنید و نتایج slope, intercept, goodness-of-fit و confidence bands را بررسی کنید. اگر نسخه، نوع confidence/prediction bands را جدا ارائه می‌دهد، آن دو را اشتباه نگیرید. جدول و Graph را ذخیره و نتیجه را با دادهٔ کامل export کنید.

**Prism-01.** آیا intercept باید به صفر constrain شود؟ **پاسخ:** خیر؛ مدل مبنا intercept آزاد دارد. برآورد x=0 خارج دامنه است ولی قید صفر بدون توجیه علمی، مدل را تغییر می‌دهد.

**Prism-02.** slope و R² چه باید باشند؟ **پاسخ:** slope≈۰٫۹۵۲۳۸، R²≈۰٫۹۰۷۰۳. اگر متفاوت شد، مطمئن شوید داده‌ها درست جفت شده و به‌جای regression از correlation یا nonlinear fit استفاده نشده است.

**Prism-03.** نقطهٔ x=5 را بررسی کنید. **پاسخ:** مقدار fitted≈۵٫۹۷۶۱۹ در برابر measured=۶؛ residual≈۰٫۰۲۳۸۱. روی نمودار scatter مقدار observed و fitted را تمایز دهید.

**هشدار:** مسیر و خروجی در نسخهٔ نصب‌شدهٔ Prism به‌صورت عملی وارسی نشده؛ این تمرین روش مستند را توصیف می‌کند. فایل بومی `.pzfx` ساخته/تأیید نشده است.

## ۵. Python / Jupyter — پشتیبانی Full
با Python 3 و نصب `pandas`، `numpy`، `scipy` و `statsmodels` از مسیر زیر اجرا کنید:
```python
import pandas as pd
import statsmodels.api as sm
d = pd.read_csv("data/M46_crossplatform.csv")
X = sm.add_constant(d[["x"]])
fit = sm.OLS(d["y"], X).fit()
print(fit.summary())
print(fit.conf_int())
print(fit.get_prediction(pd.DataFrame({"const":[1.0], "x":[5.0]})).summary_frame(alpha=.05))
influence = fit.get_influence()
print(influence.cooks_distance[0])
```
`add_constant` عرض از مبدأ را وارد طرح می‌کند؛ `OLS.fit` ضریب‌های کمترین مربعات را برآورد می‌کند؛ `get_prediction` CI و PI را گزارش می‌کند. `cooks_distance` میزان نفوذ را می‌دهد، نه یک ملاک حذف خودکار. [اسکریپت مستقل دارای assert](python/M46_crossplatform_validation.py) نیز آماده است.

**Python-01.** دو ضریب و R² را با فرمول دستی بسنجید. **پاسخ:** const≈۱٫۲۱۴۲۸۶، x≈۰٫۹۵۲۳۸۱، R²≈۰٫۹۰۷۰۲۹؛ `numpy.polyfit(d.x,d.y,1)` نیز شیب و عرض را به همین ترتیب برمی‌گرداند.

**Python-02.** CI 95% شیب را بازسازی کنید. **پاسخ:** `fit.conf_int().loc["x"]` تقریباً [۰٫۶۴۷۷۹،۱٫۲۵۶۹۷] است. در صورت استفاده از ndarray به‌جای DataFrame اندیس سطر عددی می‌شود.

**Python-03.** برای x=5، `mean_ci_lower` و `obs_ci_lower` را مقایسه کنید. **پاسخ:** ۵٫۲۶۱۸۶ در برابر ۳٫۸۷۶۹۵. بازهٔ فردی گسترده‌تر است؛ `mean_ci_upper`≈۶٫۶۹۰۵۲ و `obs_ci_upper`≈۸٫۰۷۵۴۳.

برای خروجی و بازتولید، نام و نسخهٔ بسته‌ها، seed در داده‌های تصادفی (این دادهٔ ثابت seed ندارد)، مسیر فایل و خطاهای اجرا را ثبت کنید. هیچ خروجی GUI در این سند به‌عنوان خروجی واقعاً اجراشده معرفی نشده است.

## جمع‌بندی کنترل میان نرم‌افزارها
مقایسه باید بر یک فایل، intercept آزاد، داده‌های کامل یکسان و مدل OLS انجام شود. اختلاف ناشی از گردکردن قابل پذیرش است؛ اختلاف در مدل، حذف داده، وزن و قیود پذیرفتنی نیست. **۳ تمرین کاربردی برای هر یک از پنج نرم‌افزار** این درس تدوین شد. معیار کل فاز هنوز تحقق نیافته است.

## پیوندهای مرجع واقعی
- [R lm](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/lm.html)
- [Statsmodels OLS](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html)
- [GraphPad linear regression](https://www.graphpad.com/guides/prism/latest/curve-fitting/reg_linear_regression.htm)
- [IBM SPSS Linear Regression documentation](https://www.ibm.com/docs/en/spss-statistics/cd?topic=regression-linear)

</div>
