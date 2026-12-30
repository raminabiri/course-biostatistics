<div dir="rtl">

# spss — کارگاه تکمیلی ۱۳٫۳ (داده زوجی دوم و df اعشاری)



داده‌ها و تعریف متغیرها: [راهنما](../data/L03_data_dictionary.md). در تمام تمرین‌ها CI دوطرفه 95% است؛ ترتیب A−B یا before−after را ثابت نگه دارید.

1. **Welch مستقل:** [measurements.csv](../data/measurements.csv)، A و B، Δ میانگین، SE، df، CI و آزمون دوطرفه H0:Δ=0.
2. **t زوجی:** [L03_paired.csv](../data/L03_paired.csv)، شش جفت، Δ=before−after، CI، P و d_z. واحد صحیح جفت است.
3. **RD مستقل:** [L03_binary.csv](../data/L03_binary.csv)، 30/100 و 20/100. Wilson بدون اصلاح در هر گروه و Newcombe بدون اصلاح روی تفاضل؛ Wald برای مقایسه، نه روش اصلی.

### پاسخ مرجع

| شاخص | تمرین ۱ | تمرین ۲ | تمرین ۳ |
|---|---:|---:|---:|
| برآورد | 4 | 2 | .10 |
| SE (خام یا Wald) | 2.683282 | .730297 | .060828 |
| df | 42.998836 | 5 | — |
| CI اصلی | [−1.411357,9.411357] | [.122712,3.877288] | [−.020249,.216734] |
| t | 1.490712 | 2.738613 | — |
| P دوطرفه | .143337 | .040859 | Fisher .141207 |

حل ۱: میانگین‌های 50،46 و SDهای 10،8؛ vA=4،vB=3.2؛ df از Welch؛ نیم‌پهنا 5.411357. نتیجه عدم رد H0 است، نه هم‌ارزی. حل ۲: D=[2,1,3,3,−1,4]، sD=1.788854، d_z=1.118034، نیم‌پهنا 1.877288. تغییر مثبت، بدون کنترل دلیل علیت نیست. حل ۳: Wilson A=[.218949,.395849]، B=[.133367,.288829]؛ Newcombe از ترکیب مربع فاصله هر حد تا نسبت خودش، Wald=[−.019220,.219220]. RD=10 واحد درصد، CI −2.02 تا 21.67 واحد درصد. Fisher در صورت اجرا آزمون جداگانه است و لزوماً CI Newcombe را وارون نمی‌کند. اعداد پس از محاسبه گرد شده‌اند.

### ۱. گروه مستقل

CSV اندازه‌گیری را وارد کنید. Analyze > Compare Means > Independent-Samples T Test؛ Test Variable=value و Grouping Variable=group (A,B)، CI=95%. سطر Equal variances not assumed را از قبل انتخاب کنید، نه بر اساس P آزمون Levene. مقدار t، df اعشاری، CI و ترتیب گروه‌ها را با جدول تطبیق دهید.

### ۲. زوجی

CSV زوجی را وارد کنید، id را بررسی کنید. Analyze > Compare Means > Paired-Samples T Test؛ before با after در همان زوج؛ Options CI=95%. اختلاف، SD اختلاف و SE در خروجی؛ d_z=mean(D)/SD(D). در Syntax پس از ورود داده:
```spss
T-TEST PAIRS=before WITH after (PAIRED) /CRITERIA=CI(.95).
```

### ۳. نسبت مستقل

چهار ردیف با group، event، count بسازید: A,1,30؛ A,0,70؛ B,1,20؛ B,0,80. Data > Weight Cases را با count فعال کنید. در نسخه‌ای دارای Independent-Samples Proportions، از Analyze > Compare Means > Independent-Samples Proportions، event و group را تعیین و success=1، CI Newcombe (بدون Continuity Corrected) را انتخاب کنید. اگر این قابلیت در نسخه شما وجود ندارد یا وزن‌ها توسط رویه پذیرفته نمی‌شوند، چهار ردیف را به 200 ردیف مستقل 0/1 بسط دهید؛ یا محاسبه شفاف Wilson و Newcombe طبق فرمول درس را انجام دهید. از وزن پیمایش پیچیده به‌عنوان frequency استفاده نکنید. بعد از کار Weight Off. برای P سوم Fisher از Crosstabs جداگانه و در صورت دسترسی استفاده می‌شود.

مستند IBM: https://www.ibm.com/docs/en/spss-statistics/31.0.0?topic=proportions-independent-samples-confidence-intervals و https://www.ibm.com/docs/en/spss-statistics/31.0.0?topic=test-independent-samples-t-options . اجرای بومی نشده.

</div>
