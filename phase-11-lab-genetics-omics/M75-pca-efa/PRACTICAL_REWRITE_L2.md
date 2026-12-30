<div dir="rtl">

# ۷۵.۲ — کارگاه EFA (۱۵ تمرین پاسخ‌دار)

داده [سه گویه](data/M75_L2.csv) و [پنل نشانگر](data/M75_biomarker_panel.csv) مصنوعی. اصل مدل عامل مشترک، نه PCA. Python اجرا شده؛ R و رابط‌های تجاری در این نوبت اجرا نشده‌اند.

## Excel
۱. برای داده سه گویه A2:C17، E2=`=CORREL(A2:A17,B2:B17)`، F2 مشابه A,C و G2 مشابه B,C. پاسخ .56,.48,.42.
۲. H2=`=SQRT(E2*F2/G2)`، I2=`=E2/H2` و J2=`=F2/H2`؛ بارها .8,.7,.6. برای هرکدام `=1-H2^2` (یا ستون متناظر)؛ .36,.51,.64.
۳. در K2,L2 بارهای فرضی .6,.3 و M2=.5 (همبستگی عامل‌ها)؛ `=K2^2+L2^2+2*K2*L2*M2`=.63. در حالت متعامد .45. Excel پایه در این مسیر EFA چندعاملی/چرخش آماده ندارد؛ از R/Python استفاده کنید.

## R
```r
d <- read.csv("data/M75_L2.csv")
f <- factanal(d,1,rotation="none")
print(abs(f$loadings[,1])); print(f$uniquenesses) # ۱
x <- read.csv("data/M75_biomarker_panel.csv")[,-1]
R <- cor(x); p <- ncol(x); n <- nrow(x)
Q <- -cov2cor(solve(R)); diag(Q) <- 0; A <- R-diag(p)
kmo <- sum(A^2)/(sum(A^2)+sum(Q^2))
b <- -(n-1-(2*p+5)/6)*as.numeric(determinant(R,logarithm=TRUE)$modulus)
print(c(kmo,b,pchisq(b,p*(p-1)/2,lower.tail=FALSE))) # ۲
m <- factanal(x,2,rotation="varimax")
print(m$loadings,cutoff=0); print(m$uniquenesses) # ۳
# حساسیت: چرخش مایل
print(factanal(x,2,rotation="promax")$loadings,cutoff=0)
```
پاسخ ۱: .8,.7,.6 و .36,.51,.64؛ ۲: KMO=.753948، χ²=688.9876، p≈4.13e−137؛ ۳: انتظار دو بلوک سه‌تایی بار غالب، IL6/CRP/TNF و IgG/IgA/IgM؛ اختلاف مقیاس ML و قرارداد varimax بین R و sklearn مجاز است. برای تعداد عوامل، `psych::fa.parallel(x,fa="fa",fm="minres",n.iter=500)` پس از نصب بسته؛ نتیجه این فرمان تازه اجرا نشده و عدد قطعی ادعا نمی‌شود.

## SPSS
۱. روی سه گویه Factor > Extraction=Maximum likelihood، fixed=1، Rotation=None. قدرمطلق بارها .8,.7,.6، communalities .64,.49,.36؛ df=0.
۲. پنل شش نشانگر؛ Descriptives گزینه KMO/Bartlett؛ پاسخ .754، χ²≈688.99 و df=15؛ p بسیار کوچک. Significant بودن به معنای اثبات دو عامل نیست.
۳. Extraction ML دو عامل و Rotation Varimax، ماتریس Rotated Factor Matrix را بخوانید؛ انتظار دو بلوک نشانگرهای التهابی و ایمنی، با علامت یا ترتیب ممکن متفاوت. بارهای دقیق مرجع Python در درس و کد ثبت شده‌اند؛ در SPSS به سبب قرارداد نرمال‌سازی امکان اختلاف جزئی هست. برای عامل‌های مرتبط Direct Oblimin و Pattern/Structure/Factor Correlation را بررسی کنید.

## GraphPad Prism
۱. سه جفت XY از داده سه گویه و correlation: .56,.48,.42.
۲. با همین اعداد معادله دستی بار اول sqrt(.56×.48/.42)=.8، دو بار دیگر .7,.6 و ویژه‌ها .36,.51,.64. این مدل خاص، نه برازش EFA در Prism.
۳. جدول Grouped بارهای Varimax واردشده از Python: IL6 (.89366,.13891)، CRP (.75222,.17111)، TNF (.71476,.08368)، IgG (.19803,.85748)، IgA (.07882,.82133)، IgM (.09725,.80002). نمودار گروهی بسازید؛ سه نشانگر نخست عامل ۱ و سه بعد عامل ۲ غالب دارند. Prism برای نمایش این مسیر است و استخراج و چرخش عامل مشترک را در این مسیر انجام نمی‌دهد.

## Python
```bash
python python/rewrite_checks.py
```
۱. محاسبه جبری مدل سه گویه: λ=.8,.7,.6؛ uniqueness=.36,.51,.64؛ assert.
۲. KMO از همبستگی جزئی و Bartlett با chi2.sf؛ .753948، 688.9876 و p≈4.13e−137. هدف فقط بررسی اولیه است.
۳. `FactorAnalysis(n_components=2,rotation="varimax",svd_method="lapack")` با تنظیم tol و max_iter ثبت‌شده در کد. ماتریس بارهای مرجع در درس؛ RMS خارج قطر .004157329 هم برای بدون چرخش و هم Varimax. assert روی برابری کوواریانس بازسازی‌شده؛ ۶۷ تکرار. این مدل متعامد است و جایگزین EFA مایل نیست.

</div>
