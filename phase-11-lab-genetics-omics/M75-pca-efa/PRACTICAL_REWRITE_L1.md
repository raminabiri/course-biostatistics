<div dir="rtl">

# ۷۵.۱ — کارگاه PCA (۱۵ تمرین پاسخ‌دار)

فایل [چهار نفر مصنوعی](data/M75_L1.csv) و [پنل نشانگر](data/M75_biomarker_panel.csv). id متغیر تحلیل نیست؛ نمرات استاندارد با SD نمونه‌ای محاسبه می‌شوند. اجرای Python تأیید شده؛ اجرای R و رابط‌های تجاری در این نوبت انجام نشده است.

## Excel
۱. CSV چهار نفر را با id در A، fatigue در B و activity در C وارد کنید؛ `=CORREL(B2:B5,C2:C5)` در E2 و `=1+E2` و `=1-E2`. پاسخ: r=.707107 و λ=1.707107,.292893؛ با تقسیم اول بر ۲ سهم 85.3553٪.
۲. D2=`=STANDARDIZE(B2,AVERAGE($B$2:$B$5),STDEV.S($B$2:$B$5))` و ستون مشابه برای activity (مثلاً در F2)، تا ردیف ۵. G2=`=(D2+F2)/SQRT(2)` و H2=`=(D2-F2)/SQRT(2)`. پاسخ سطر نخست −1.478398 و .253653.
۳. I2=`=G2/SQRT(2)`، در J2=`=(D2-I2)^2+(F2-I2)^2` تا ردیف ۵؛ SUM(J2:J5)=.878680. این کالیبره به دو ستون و وزن برابر است؛ Excel پایه گردش کار PCA عمومی با استخراج/تحلیل موازی آماده ندارد.

## R
```r
d <- read.csv("data/M75_L1.csv")
fit <- prcomp(d[,c("fatigue","activity")],scale.=TRUE)
print(fit$sdev^2); print(fit$sdev^2/sum(fit$sdev^2)) # ۱
v <- fit$rotation; v <- sweep(v,2,sign(v[1,]),"*")
z <- scale(d[,c("fatigue","activity")])
t <- z%*%v
print(t); print(sum((z-t[,1,drop=FALSE]%*%t(v[,1,drop=FALSE]))^2)) # ۲
x <- read.csv("data/M75_biomarker_panel.csv")[,-1]
f <- prcomp(x,scale.=TRUE)
print(f$sdev^2); print(sum(f$sdev[1:2]^2)/sum(f$sdev^2)) # ۳
```
پاسخ ۱: 1.707107,.292893 و .853553,.146447؛ ۲: سطر اول −1.478398,.253653 و SSE=.878680؛ ۳: λهای اول 2.96889,1.71685 و سهم تجمعی .780957. نمودار `screeplot(f,type="lines")` برای نمایش.

## SPSS
۱. Analyze > Dimension Reduction > Factor؛ دو متغیر، Extraction=Principal components/Correlation، Fixed number=2؛ Rotation=None. Total Variance Explained=85.355٪ و 14.645٪.
۲. Component Matrix بارها: قدر مطلق عامل اول هر دو .92388؛ عامل دوم .38268 با علامت مخالف. Loadings را وزن ننامید. برای نمره غیر استانداردشده مؤلفه، ابتدا با Descriptives گزینه Save standardized values (یا Compute) Z بسازید و فرمول جمع/تفاضل بر √۲؛ سطر اول −1.4784,.25365؛ نمره استاندارد Factor Score ممکن است مقیاس دیگری داشته باشد.
۳. روی پنل، id را خارج، ۶ متغیر و دو PC با استخراج غیرچرخیده؛ درصد تجمعی 78.10٪. نمودار scree را با نتیجه مقایسه کنید؛ صرف Kaiser اثبات تعداد مؤلفه نیست.

## GraphPad Prism
۱. XY با fatigue و activity؛ correlation پیرسون=.707107.
۲. از مقادیر استاندارد و نمرات محاسبه‌شده Excel/R جدول XY از PC1 و PC2 رسم کنید: سطر اول (−1.4784,.25365)، آخر (1.4784,−.25365). علامت محور می‌تواند برعکس باشد.
۳. چهار PC1 و PC2 را در Column و SD را محاسبه، سپس مربع کنید: 1.707107,.292893. این مسیر نمایش و کنترل دستی است؛ نه ادعای اجرای تحلیل موازی یا PCA عمومی در همه نسخه‌ها. در صورت وجود قابلیت PCA نسخه نصب‌شده، تنظیم scaling و تعریف loadings را کنترل کنید.

## Python
از پوشه ماژول اجرا کنید:
```bash
python python/rewrite_checks.py
```
۱. بخش اول SVD: λهای 1.707107,.292893 و سهم .853553. SVD بر Z و تقسیم s² بر n−1 انجام می‌شود.
۲. ماتریس scores و loadings؛ بار PC1=.92388 و SSE=.878680. در کد علامت محور همسو شده و محاسبه بازسازی assertion دارد.
۳. پنل ۶ نشانگر: λ1=2.96889، λ2=1.71685؛ مقایسه با صدک ۹۵ تحلیل موازی 1.29919 و 1.17084؛ λ3=.44543 در برابر 1.08620. دو محور حفظ‌شده؛ کد random seed ثابت و ۵۰۰ تکرار دارد. خروجی توصیفی است نه آزمون پیش‌بینی.

</div>
