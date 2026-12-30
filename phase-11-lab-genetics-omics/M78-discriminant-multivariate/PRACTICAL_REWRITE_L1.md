<div dir="rtl">

# ۷۸.۱ — کارگاه ۱۵ تمرینی LDA، CCA و CA

[داده اصلی](data/M78_L1.csv)، [پنل مصنوعی ۱۸۰](data/M78_panel.csv)، [تقسیم آموزش/آزمون ثابت](data/M78_split.csv)، [جدول CA](data/M78_CA.csv). Python اجرا شده؛ مسیر R و رابط‌های تجاری در این نوبت اجرا نشده‌اند.

## Excel
۱. در A2:B7، group و score؛ `=AVERAGEIF(A2:A7,"A",B2:B7)`=2 و برای B=6؛ واریانس نمونه‌ای هر گروه ۱. مرز prior برابر ۴، اگر prior B=.2 و A=.8، `=4-LN(0.2/0.8)/4`=4.34657.
۲. برای جفت‌های X=1,2,3 و Y=9,6,3، `=ABS(CORREL(...))`=1؛ برای دو ستون چندمتغیره CCA این فرمول کافی نیست. با ρهای .53162347,.40301415، `=(1-0.53162347^2)*(1-0.40301415^2)`≈.6009.
۳. جدول CA را در B2:D4 وارد، جمع سطر در E2:E4 و ستون B5:D5، کل E5=135. G2=`=$E2*B$5/$E$5` کپی ۳×۳ برای انتظار، سپس J2=`=(B2-G2)^2/G2` کپی. SUM(J2:L4)=52.43714؛ تقسیم بر 135=.388423؛ df=4. Excel پایه در این مسیر استخراج مختصات CA/CCA عمومی آماده ندارد.

## R
```r
d <- read.csv("data/M78_panel.csv")
spl <- read.csv("data/M78_split.csv")
tr <- match(spl$id[spl$split=="train"],d$id)
te <- match(spl$id[spl$split=="test"],d$id)
f <- MASS::lda(factor(group)~CRP+IL6,data=d[tr,],prior=c(.5,.5))
pred <- predict(f,newdata=d[te,])
print(table(d$group[te],pred$class)) # ۱
X <- as.matrix(d[,c("CRP","IL6")]); Y <- as.matrix(d[,c("IgG","IgA")])
c <- cancor(X[tr,],Y[tr,])
print(c$cor)
a <- sweep(X[te,],2,c$xcenter)%*%c$xcoef
b <- sweep(Y[te,],2,c$ycenter)%*%c$ycoef
print(diag(cor(a,b))) # ۲
N <- as.matrix(read.csv("data/M78_CA.csv"))
P <- N/sum(N); r <- rowSums(P); c <- colSums(P)
sv <- svd((P-outer(r,c))/sqrt(outer(r,c)))
print(sv$d^2); print(chisq.test(N,correct=FALSE)) # ۳
print(sweep(sv$u[,1:2]%*%diag(sv$d[1:2]),1,sqrt(r),"/"))
```
پاسخ ۱: انتظار ماتریس نزدیک [[18,9],[10,17]]؛ اختلاف قرارداد کوواریانس pooled بین پیاده‌سازی‌ها را بررسی کنید. پاسخ ۲: .53162,.40301 (آموزش) و .41246,.39530 (آزمون)، با امکان تغییر همزمان علامت وزن‌ها. پاسخ ۳: χ²=52.43714، df=4، اینرسی .388423، λ=.298063,.090360؛ مختصات با علامت دلخواه. R اجرا نشده است.

## SPSS
۱. داده اصلی گروه A/B را بازکد ۰/۱؛ Analyze > Classify > Discriminant با predictor score، equal priors؛ میانگین ۲،۶ و مرز ۴. طبقه‌بندی شش نمونه آموزش ارزیابی خارجی نیست.
۲. پنل را با فایل split بر اساس id ادغام کنید؛ در Discriminant از Selection Variable برای انتخاب train (کد عددی ۱ train، ۰ test) و predictors CRP,IL6 استفاده کنید؛ خروجی گروه واقعی/پیش‌بینی test را جدا بررسی کنید. انتظار دقت حدود .648 با prior برابر و قرارداد مشابه؛ از test برای انتخاب ویژگی استفاده نکنید. CCA در SPSS مسیر آماده عمومی نسخه پایه تضمین‌شده ندارد؛ دو تک‌ستون Pearson فقط مورد خاص را بازسازی می‌کند.
۳. جدول CA به صورت ۹ سطر گونه، منبع، n وارد؛ Weight Cases by n، Crosstabs Pearson χ²=52.43714 و df=4. اگر ماژول Correspondence Analysis/Categories در نسخه نصب شده است، CA روی همان فراوانی‌ها؛ اینرسی .388423 و سهم محور اول 76.74٪؛ در غیراین صورت از R/Python. Weight را پس از تحلیل خاموش کنید.

## GraphPad Prism
۱. Column دو گروه A=(1,2,3),B=(5,6,7)؛ میانگین ۲ و۶؛ خط مرجع ۴ و داده نقاط. Prism در این مسیر LDA برازش نمی‌کند.
۲. XY سه جفت (1,9),(2,6),(3,3)؛ Pearson r=−1، CCA تک‌ستونی |r|=1. برای دو بلوک چندمتغیره CCA با R/Python لازم است.
۳. جدول contingency ۳×۳ از CA؛ Pearson chi-square بدون اصلاح پیوستگی، χ²=52.43714، df=4. اینرسی با تقسیم 135=.388423؛ مختصات اصلی محاسبه‌شده در Python را در XY جداگانه رسم کنید؛ Prism تحلیل تناظر SVD عمومی را در این مسیر اجرا نمی‌کند.

## Python
۱. `python python/M78_L1.py`؛ مرز۴، canonical=1 و اینرسی .25 در مثال پایه.
۲. `python python/rewrite_checks.py`؛ LDA با train=126/test=54؛ ماتریس خطا [[18,9],[10,17]]، accuracy=.648148 و AUC=.77915. مقایسه accuracy با AUC: اولی وابسته به تصمیم آستانه و دومی رتبه‌بندی است.
۳. همان کد: CCA سفیدسازی + SVD روی train و projection test؛ ρ train .53162,.40301، test .41246,.39530؛ CA با SVD و assertion انطباق مجموع inertia با χ²/n، نتیجه .388423. خروجی و کد قابل بازتولیدند؛ این داده کوچک مصنوعی ابزار تشخیص واقعی نیست.

</div>
