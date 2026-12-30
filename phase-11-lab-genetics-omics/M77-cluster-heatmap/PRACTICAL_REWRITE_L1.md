<div dir="rtl">

# ۷۷.۱ — کارگاه ۱۵ تمرینی خوشه‌بندی و Heatmap

داده [چهار نقطه](data/M77_L1.csv) و [۹۰ نمونه مصنوعی](data/M77_panel.csv)؛ id و sim_group هیچ‌گاه در ویژگی‌های مدل وارد نشوند. Python واقعاً اجرا شده؛ اجرای R و رابط‌های تجاری در این نوبت تأیید نشده است.

## Excel
۱. در B2:C5 مختصات ۴ نقطه A–D را وارد کنید. `=SQRT((B2-B3)^2+(C2-C3)^2)` فاصله AB=2؛ برای B4,C4 در برابر B3,C3 فاصله BC=10؛ AD=12.80625. برای complete max و single min چهار فاصله بین گروه‌ها را بگیرید: 12.80625 و 10.
۲. H2=`=AVERAGE(B2:B3)` و I2=`=AVERAGE(C2:C3)`؛ H3,I3 برای C,D؛ مرکزها (0,1),(8,9). محاسبه مربع فاصله هر ردیف از مرکز خود، مجموع ۴. برای Ward افزایش ادغام 2*2/4×128=128.
۳. پنل را وارد کنید؛ C:F نشانگرها، ردیف ۲–۹۱. G2=`=(C2-AVERAGE(C$2:C$91))/STDEV.P(C$2:C$91)` و کپی برای چهار ستون و همه ردیف؛ میانگین z≈0 و SD.P=1. Conditional Formatting > Color Scales را با midpoint صفر به کار برید. C1–F1 برچسب نشانگر بماند. برای ترتیب Ward از خروجی R/Python استفاده کنید؛ Excel پایه در این مسیر Ward و k-means تخصصی اجرا نمی‌کند.

## R
```r
d <- read.csv("data/M77_L1.csv")
x <- as.matrix(d[,c("x","y")]); rownames(x) <- d$id
h <- hclust(dist(x),method="complete")
print(h$height); print(cutree(h,h=3)) # ۱
p <- read.csv("data/M77_panel.csv")
X <- as.matrix(p[,3:6])
z <- scale(X,center=TRUE,scale=sqrt(colMeans(sweep(X,2,colMeans(X))^2)))
set.seed(77)
for(k in 2:6){
 f <- kmeans(z,k,nstart=30,iter.max=100)
 print(c(k,WSS=f$tot.withinss,sil=mean(cluster::silhouette(f$cluster,dist(z))[,3])))
} # ۲
w <- hclust(dist(z),method="ward.D2")
print(table(cutree(w,k=3),p$sim_group))
heatmap(z,Rowv=as.dendrogram(w),Colv=NA,scale="none") # ۳
```
پاسخ ۱: ارتفاع ۲،۲،12.80625، دو گروه AB,CD. پاسخ ۲: انتظار k=3 با WSS≈36.96465 و silhouette≈.68844، تفاوت شروع و الگوریتم ممکن است در سایر k خروجی متفاوت بسازد؛ بسته cluster لازم است. پاسخ ۳: سه گروه ۳۰تایی متناظر با sim_group (شماره‌ها دلخواه) و بلوک‌های رنگی؛ داده از پیش z شده، scale=none. R اجرا نشده است.

## SPSS
۱. داده ۴ نقطه، Analyze > Classify > Hierarchical Cluster، variables x,y، Cluster cases، Furthest neighbor (complete)، Euclidean، dendrogram. انتظار AB,CD و ارتفاع خام نهایی 12.80625؛ محور درخت ممکن است rescaled باشد.
۲. Analyze > Classify > K-Means Cluster، چهار نقطه، k=2 و روش iterate/classify؛ بررسی مرکزها (0,1),(8,9) و عضویت؛ در صورت شروع نامناسب، تنظیم مراکز یا اجرای مجدد. WSS دستی ۴.
۳. پنل ۹۰، ۴ ویژگی را استاندارد کنید و k=2,3,4 را مقایسه؛ انتظار سه گروه ۳۰تایی و نسبت WSS کم‌تر از k=2. استانداردسازی پیش‌فرض SPSS ممکن است SD.S باشد، پس WSS با ضریب 89/90 نسبت به SD.P تغییر می‌کند؛ برای تطبیق دقیق scale را دستی محاسبه کنید. sim_group فقط برای Crosstabs پس از ساخت گروه. Silhouette و پایداری زیرنمونه را با R/Python انجام دهید.

## GraphPad Prism
۱. جدول XY با دو سری AB و CD؛ نمودار نقطه‌ای با محورهای x,y، مراکز را جدا اضافه کنید. پاسخ (0,1),(8,9)، هیچ گروهی در Prism استخراج نشده است.
۲. جدول Column فاصله‌های بین دو گروه 11.31371,12.80625,10,11.31371؛ Min=10, Max=12.80625, Mean≈11.35842. به ترتیب پیوند منفرد، کامل و میانگین.
۳. ماتریس z از R/Python با ترتیب Ward را به نمایش heatmap در نسخه پشتیبان وارد کنید یا از جدول Multiple variables برای نمایش رنگ استفاده کنید. انتظار بلوک‌های سه گروه ۳۰تایی؛ شکل مرجع [SVG](figures/M77_panel_heatmap.svg). حدود رنگ −3,+3 حول صفر. Prism در این راه خوشه‌بندی سلسله‌مراتبی، k-means و پایداری را محاسبه نمی‌کند.

## Python
۱. `python python/M77_L1.py`؛ مرکزها (0,1),(8,9)، WSS=4، ارتفاع complete=12.806248.
۲. `python python/rewrite_checks.py`؛ پنل بازتولید می‌شود؛ k=3 WSS=36.9646517 و silhouette=.6884443؛ در فهرست k=2–6 بیشینه silhouette. کد با n_init=30 شروع‌های مختلف را بررسی می‌کند.
۳. همان کد: Ward cut_tree(k=3)، ARI=1 با k-means و sim_group؛ ۵۰ زیرنمونه و پیش‌بینی به تمام داده، min و median ARI=1؛ فایل heatmap ساخته می‌شود. هیچ یک آزمون نمونه خارجی نیست. کد seed و روش scaling را ثبت می‌کند.

</div>
