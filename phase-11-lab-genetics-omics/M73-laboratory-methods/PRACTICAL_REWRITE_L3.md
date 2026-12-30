<div dir="rtl">

# ۷۳.۳ — کارگاه بیان نسبی qPCR در پنج نرم‌افزار

[داده شش نمونه مستقل](data/M73_L3.csv)، هر سطر یک نمونه زیستی. گروه کنترل و مقایسه مستقل، کارایی ۲ فرض شده است.

**وضعیت اجرا:** اعداد مرجع با Python کنترل می‌شوند؛ اجرای مستقیم رابط Excel، SPSS و Prism و اجرای R در محیط فعلی تأیید نشده است. منوها ممکن است با نسخه فرق کنند؛ داده‌ها مصنوعی‌اند.


## Excel
۱. A شناسه، B گروه، C هدف و D مرجع؛ E2=`=C2-D2` تا E7. پاسخ 5,6,4,3,4,2.
۲. G2=`=AVERAGE(E5:E7)-AVERAGE(E2:E4)` و H2=`=2^(-G2)`؛ −۲ و ۴.
۳. `=T.TEST(E2:E4,E5:E7,2,3)` پاسخ .070484؛ SE=`=SQRT(VAR.S(E2:E4)/3+VAR.S(E5:E7)/3)`=.816497، df=4 در همین مثال، `=T.INV.2T(0.05,4)`=2.776445؛ CI اختلاف −4.266958 تا .266958 و CI نسبت .8311 تا 19.2523. df=4 را به داده متفاوت تسری ندهید.

## R
```r
d <- read.csv("data/M73_L3.csv")
d$delta <- d$target-d$reference
print(d$delta) # ۱
b <- subset(d,group=="comparison")$delta
a <- subset(d,group=="control")$delta
print(c(mean(b)-mean(a),2^(-(mean(b)-mean(a))))) # ۲
fit <- t.test(b,a,var.equal=FALSE)
print(fit)
print(2^(-rev(fit$conf.int))) # ۳
```
پاسخ ۱: شش ΔCt فوق؛ ۲: −۲،۴؛ ۳: t=−2.44949، df=4، p=.070484، CI نسبت [.8311,19.2523].

## SPSS
۱. CSV را وارد و `COMPUTE delta=target-reference.` سپس `EXECUTE.`؛ شش مقدار 5,6,4,3,4,2.
۲. Analyze > Compare Means یا Means بر اساس group؛ میانگین کنترل ۵ و مقایسه ۳. اختلاف −۲ و 2²=4.
۳. گروه را در صورت نیاز عددی کنید: کنترل ۰ و مقایسه ۱. Independent-Samples T Test با گروه‌بندی ۱ و ۰ و delta به‌عنوان پاسخ؛ ردیف Equal variances not assumed؛ t≈−2.44949 و p=.070484؛ اگر ترتیب گروه‌ها برعکس باشد علامت و CI را معکوس کنید. CI اثر را دستی تبدیل کنید.

## GraphPad Prism
۱. جدول Column با Control: 5,6,4 و Comparison: 3,4,2 (ابتدا ΔCt را بیرون یا با تبدیل مناسب محاسبه کنید). میانگین‌ها ۵،۳.
۲. اختلاف Comparison−Control=−2؛ نسبت بیان ۴، نه اختلاف ۴ چرخه.
۳. Unpaired t test با Welch correction روی ΔCt؛ p=.070484؛ CI اختلاف با جهت مقایسه منهای شاهد −4.266958 تا .266958. تبدیل دستی CI به [.8311,19.2523]؛ نسخه Prism ممکن است جهت کنتراست را متفاوت نمایش دهد.

## Python (SciPy)
```python
import csv, math, statistics as s
from scipy.stats import ttest_ind, t
d=list(csv.DictReader(open("data/M73_L3.csv")))
for r in d: r["delta"]=float(r["target"])-float(r["reference"])
print([r["delta"] for r in d]) # ۱
a=[r["delta"] for r in d if r["group"]=="control"]
b=[r["delta"] for r in d if r["group"]=="comparison"]
diff=s.mean(b)-s.mean(a)
print(diff,2**(-diff)) # ۲
res=ttest_ind(b,a,equal_var=False)
v=s.variance(a)/len(a); w=s.variance(b)/len(b)
se=math.sqrt(v+w); df=(v+w)**2/(v*v/(len(a)-1)+w*w/(len(b)-1))
margin=t.ppf(.975,df)*se
print(res,df, (diff-margin,diff+margin), (2**(-diff-margin),2**(-diff+margin))) # ۳
```
پاسخ ۱: 5,6,4,3,4,2؛ ۲: −۲ و ۴؛ ۳: p=.070484، df=4، CI نسبت [.8311,19.2523]. عدم معنی‌داری به معنی اثبات نبود اثر نیست. تحلیل مستقیم fold-change با آزمون t جایگزین این تحلیل نیست.

</div>
