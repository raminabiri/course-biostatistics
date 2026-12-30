# آزمایشگاه چندنرم‌افزاری M82.01–03 — ۴۵ تمرین حل‌شده
فایل‌های CSV ساختگی همین پوشه را باز کنید. ستون‌های trial به ترتیب A:G و cohort به ترتیب A:D است. در Excel جداکننده آرگومان ممکن است ; باشد. فرمول‌ها از Excel 365/2021 رایج هستند؛ در SPSS مسیر منو بسته به نسخه/مجوز متفاوت است. Prism ابزار رگرسیون چندمتغیره عمومی یا تحلیل فقدان کامل نیست؛ وقتی پشتیبانی ندارد محاسبه ورودی را مستند کنید و در Prism صرفاً نمایش دهید. فقط Python واقعاً اجرا شده؛ مسیرهای دیگر آموزشی و نیازمند اجرای محلی هستند. اعداد مرجع در expected.txt.

## M82.01 — اندازه اثر، مخرج، عدم‌قطعیت
### Excel
1. خطرهای مشاهده‌شده: در سلول J2 مقدار 1 و J3 مقدار 0 وارد کنید. K2=`COUNTIFS(B2:B17,J2,D2:D17,1)` و L2=`COUNTIFS(B2:B17,J2,D2:D17,1)+COUNTIFS(B2:B17,J2,D2:D17,0)`؛ تا سطر 3 کپی کنید. M2=K2/L2 و M3 مشابه. **حل:** 3/6 و 1/6؛ سلول خالی با صفر ادغام نشود.
2. N2=M2-M3؛ N3=M2/M3؛ N4=(K2*(L3-K3))/((L2-K2)*K3). **حل:** .333333، 3، 5. در جدول RD را 100× و واحد درصد بنویسید.
3. در O2 فرمول `=SQRT(M2*(1-M2)/L2+M3*(1-M3)/L3)`؛ N2±1.96×O2. **حل:** SE=.25459، CI حدود −.166 تا .832. این Wald آموزشی است؛ برای n کوچک CI Newcombe از کد مرجع استفاده شود.
### R
1. `t<-read.csv("trial.csv"); with(t,table(arm,day28))`؛ **حل:** سطر 0=[5,1]، 1=[3,3]؛ NA جدا با useNA="ifany".
2. `p<-with(t,tapply(day28,arm,mean,na.rm=TRUE)); c(p["1"]-p["0"],p["1"]/p["0"])`؛ **حل:** .333333 و 3.
3. `source("analysis.R")` و خروجی CI را بررسی کنید؛ **حل:** −.171704,.674283. Fisher p=.545455؛ OR برآورد مشروط R را با cross-product OR=5 یکسان فرض نکنید.
### SPSS
1. بلوک trial در analysis.sps را اجرا کنید. Analyze > Descriptive Statistics > Crosstabs: arm سطر، day28 ستون، Cells: Count/Row. **حل:** 50% و 16.7% در طبقه 1، شش معتبر در هر بازو.
2. Statistics > Risk؛ جهت گروه و پیامد را کنترل کنید. **حل:** OR از جدول با سطر/ستون افزایشی 5 است، RR برای outcome=1 ممکن است معکوس 1/3 ظاهر شود؛ بر اساس عنوان خروجی جهت را ثبت کنید.
3. Statistics > Chi-square؛ در صورت نمایش Fisher دوطرفه عدد را بردارید. **حل:** .545455؛ CI Newcombe پیش‌فرض نیست، از کد مرجع بیاورید و روش جداگانه را اعلام کنید.
### GraphPad Prism
1. New Table & Graph > Contingency؛ سطر A/control، ستون بهبود/عدم بهبود، 3,3 و 1,5. **حل:** N کل مشاهده‌شده=12، درصد 50 و 16.7؛ مخرج تصادفی‌شده جدا.
2. Analyze > Contingency table > Fisher exact دوطرفه. **حل:** p=.545455؛ جهت OR را با تعریف گروه و پیامد تطبیق دهید.
3. جدول Column با دو ستون، 6 مقدار روز ۲۸ هر گروه (0/1) و missing خالی؛ Analyze > Column statistics برای mean. **حل:** .50 و .1667؛ میانگین 0/1 خطر است. برای CI نسبت از روش مخصوص دوجمله‌ای استفاده کنید نه t CI میانگین.
### Python
1. `pd.read_csv("trial.csv").groupby("arm").day28.agg(["size","count","sum"])` با import pandas as pd. **حل:** هر بازو 8 تخصیص،6 معتبر؛ جمع 1 و3.
2. `from scipy.stats import fisher_exact; fisher_exact([[3,3],[1,5]])`. **حل:** statistic=5، p=.545455.
3. `python analysis.py`؛ تابع wilson و newcombe تعریف‌شده را بررسی کنید. **حل:** CI −.171704 تا .674283 و RD=.333333. تفاوت CI با Wald را توضیح دهید.

## M82.02 — جریان RCT و تحلیل حساسیت
### Excel
1. با همان J2/J3، `COUNTIF(B2:B17,J2)` و `COUNTIFS(B2:B17,J2,D2:D17,"")`؛ **حل:** 8 و 2 در هر بازو.
2. ستون H، H2=`=--(B2<>C2)` تا H17؛ SUMIFS(H2:H17,B2:B17,J2). **حل:** یک crossover در هر بازو؛ ۷ مطابق تخصیص.
3. با جدول شمار successes و missing، حد پایین `=(3-(1+2))/8`، بالا `=((3+2)-1)/8`. **حل:** [0,.5]؛ نمودار نقطه‌ای RD مشاهده‌شده .333 و بازه حساسیت برچسب جدا.
### R
1. `t<-read.csv("trial.csv"); with(t,table(arm,is.na(day28)))`؛ **حل:** 6 FALSE و 2 TRUE در هر بازو.
2. `with(t,table(arm,received))` و `aggregate(adverse~arm,t,sum)`؛ **حل:** جدول تخصیص/دریافت 7,1 و1,7؛ آسیب 1 و2.
3. `c((3-3)/8,(5-1)/8)`؛ **حل:** 0,.5؛ اگر همه نامعلوم شکست فرض شوند RD=.25، با نام سناریو نه ITT بدون فرض.
### SPSS
1. syntax COMPUTE missing28=MISSING(day28). سپس CROSSTABS arm BY missing28. **حل:** 2/8 در هر بازو.
2. COMPUTE crossover=(arm NE received). سپس CROSSTABS arm BY crossover. **حل:** 1/8 در هر بازو.
3. CROSSTABS arm BY adverse، row percentages؛ **حل:** 25% A و12.5% کنترل. 12.5 واحد درصد تفاوت؛ علت علی از این داده قابل اثبات نیست.
### GraphPad Prism
1. جدول contingency با سطر 1,0 و ستون outcome available/missing، 6,2 در هر سطر. **حل:** 25% فقدان هر بازو.
2. جدول contingency سطر arm و ستون received as assigned/not؛ 7,1 در هر سطر. **حل:** 87.5% دریافت مطابق تخصیص.
3. جدول contingency با 2,6 و 1,7 برای آسیب/بدون آسیب؛ نمودار درصدهای سطری. **حل:** 25 و12.5%؛ مقایسه اکتشافی، اندازه کوچک. bounds گمشده را با محاسبه دستی جدا از CI ترسیم کنید.
### Python
1. `pd.crosstab(t.arm,t.day28.isna())` پس از read_csv. **حل:** 6/2 برای هر بازو.
2. `t.assign(cross=t.arm.ne(t.received)).groupby("arm")[["cross","adverse"]].sum()`؛ **حل:** crossover 1,1 و adverse 1,2.
3. `[(3-(1+2))/8,((3+2)-1)/8]`؛ **حل:** [0,.5]؛ تحلیل حساسیت بین دو سناریو، نه CI.

## M82.03 — کوهورت و تعدیل سن
### Excel
1. cohort: E2=`=D2/C2` تا E5؛ **حل:** .6667,.75,.25,.30.
2. G2=1,G3=0؛ H2=`=SUMIF(B2:B5,G2,D2:D5)/SUMIF(B2:B5,G2,C2:C5)` تا H3؛ **حل:** .5625,.375، RR=H2/H3=1.5.
3. F2=`=SUMIF(A2:A5,A2,C2:C5)/SUM(C2:C5)` تا F5 (برای کپی، محدوده‌های A و C را به $A$2:$A$5 و $C$2:$C$5 قفل کنید). I2=`=SUMPRODUCT(--($B$2:$B$5=G2),$E$2:$E$5,$F$2:$F$5)` تا I3. **حل:** .416667,.48؛ RR=.868056.
### R
1. `c<-read.csv("cohort.csv"); transform(c,risk=events/n)`؛ **حل:** چهار خطر جدول درس.
2. `a<-aggregate(cbind(events,n)~exposed,c,sum); a$events/a$n`؛ **حل:** .375,.5625؛ RR=1.5.
3. `source("analysis.R")`؛ بررسی merge وزن‌ها و aggregate weighted. **حل:** .48,.416667، RR=.868056؛ تغییر جهت را با سن شرح دهید.
### SPSS
1. بخش cohort analysis.sps را تا COMPUTE risk اجرا کنید؛ LIST. **حل:** .6667,.75,.25,.30.
2. AGGREGATE با BREAK=exposed و مجموع events,n. **حل:** 9/24 و9/16؛ پس از محاسبه crude نسبت خام 1.5.
3. داده خام cohort را مجدداً خوانده، w و wrisk و AGGREGATE کامل را اجرا کنید. **حل:** ستون std .48,.416667 به ترتیب exposed=0,1. برای CI استانداردسازی روش پیشرفته جدا لازم است.
### GraphPad Prism
1. Contingency سطر exposed/unexposed، ستون event/no event: 9,7 و9,15. **حل:** خطر .5625,.375؛ RR خام=1.5.
2. برای old و young دو جدول جدا بسازید: old 8,4 و3,1؛ young 1,3 و6,14؛ **حل:** RR لایه‌ها .8889 و.8333. مقایسه معنی‌داری دو جدول آزمون تعامل نیست.
3. در Prism استانداردسازی بر مبنای وزن جمعیت را با محاسبه خارجی صریح .4×risk_old+.6×risk_young انجام دهید؛ دو عدد در جدول Column به صورت summary وارد و رسم کنید. **حل:** .416667 و.48، RR=.868056؛ CI یا p از داده دو عددی نسازید.
### Python
1. `c=pd.read_csv("cohort.csv"); c.assign(risk=c.events/c.n)`؛ **حل:** چهار خطر از .25 تا .75.
2. `a=c.groupby("exposed")[["events","n"]].sum(); p=a.events/a.n; p[1]/p[0]`؛ **حل:** 1.5.
3. `python analysis.py` و بررسی وزن‌ها؛ **حل:** std risks .416667 و .48، RR=.868056، RD=−.063333. این استانداردسازی نقطه‌ای است و فاقد CI تعدیل‌شده.
