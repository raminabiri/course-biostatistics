<div dir="rtl">

# prism — کارگاه تکمیلی ۱۳٫۳ (داده زوجی دوم و df اعشاری)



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

جدول Column بسازید، مقادیر A و B در ستون‌های جدا. Analyze > t tests، Unpaired، Gaussian، Welch's t test. در Options جهت A−B، دوطرفه و CI 95%؛ CI و t را با جدول مرجع تطبیق دهید. به جای شبیه‌سازی تابع t در Transform از تحلیل بومی استفاده کنید.

### ۲. زوجی

جدول Column دوم، before و after در دو ستون، هر جفت در یک ردیف به ترتیب id. Analyze > t tests، Paired، Gaussian، Paired t test. جهت before−after، دوطرفه، 95%. از SD اختلاف و میانگین اختلاف d_z را دستی حساب کنید. جابه‌جایی سطرها pairing را نابود می‌کند.

### ۳. نسبت مستقل

جدول Contingency با دو گروه و دو حالت positive/negative؛ A:30,70 و B:20,80. Analyze > Contingency table؛ CI difference between proportions، Newcombe/Wilson **without continuity correction** در تنظیمات؛ جهت را با پستوی جدول کنترل کنید. اگر نسخه/مجوز گزینه را ندارد، فرمول دستی درس را به‌عنوان مسیر مقایسه استفاده کنید. در صورت معکوس بودن جهت، علامت و ترتیب کران‌ها تغییر کند. Fisher دوطرفه را جداگانه انتخاب کنید.

مستند: https://www.graphpad.com/guides/prism/latest/statistics/stat_choosing_a_t_test.htm و https://www.graphpad.com/guides/prism/latest/statistics/stat_howto_contingency_tables.htm . اجرای بومی Prism تأیید نشده.

</div>
