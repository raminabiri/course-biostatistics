<div dir="rtl">

# فاز ۱۰ — Time Series, Spatial Statistics and Health Surveillance
**نسخهٔ مستقل بازنویسی: `rewrite/phase-10`**

> این شاخه بازنویسی فاز ۱۰ را در کنار متن اولیه نگه می‌دارد. `main` تغییر نکرده است. اعتبارسنجی Python انجام شده، اما اجرای مستقیم Excel/SPSS/Prism/R و همه فایل‌های قدیمی هنوز تأیید نشده است. بنابراین این فاز را بدون باقی‌مانده‌های QA «تکمیل و تأیید نهایی» تلقی نکنید.

## مسیر آموزشی: چهار درس موجود، سه ماژول

| درس | درس اصلی و تعمیق علمی | تمرین عمومی با پاسخ | تمرین نرم‌افزاری |
|---|---|---|---|
| 70.1 — Interrupted Time Series | [درس اصلی](M70-time-series/lessons/L1.md) · [درس تعمیقی M70](M70-time-series/lessons/ADVANCED-REWRITE.md) | [۳۰ پرسش](M70-time-series/exercises/L1.md) · [۳۰ پاسخ](M70-time-series/solutions/L1.md) | [۱۵ کارگاه](M70-time-series/exercises/L1-software.md) |
| 70.2 — Trend, Forecasting and ARIMA | [درس اصلی](M70-time-series/lessons/L2.md) · [تعمیق ARIMA](M70-time-series/lessons/ADVANCED-REWRITE.md) | [۳۰ پرسش](M70-time-series/exercises/L2.md) · [۳۰ پاسخ](M70-time-series/solutions/L2.md) | [۱۵ کارگاه](M70-time-series/exercises/L2-software.md) |
| 71.1 — Disease Mapping and Spatial Clusters | [درس اصلی](M71-disease-mapping-spatial-clusters/lessons/README.md) · [تعمیق M71](M71-disease-mapping-spatial-clusters/lessons/ADVANCED-REWRITE.md) | [۳۰ پرسش](M71-disease-mapping-spatial-clusters/exercises/L1.md) · [۳۰ پاسخ](M71-disease-mapping-spatial-clusters/solutions/L1.md) | [۱۵ کارگاه](M71-disease-mapping-spatial-clusters/exercises/L1-software.md) |
| 72.1 — Spatial Regression and Spatiotemporal Detection | [درس اصلی](M72-spatial-regression-spatiotemporal/lessons/README.md) · [تعمیق M72](M72-spatial-regression-spatiotemporal/lessons/ADVANCED-REWRITE.md) | [۳۰ پرسش](M72-spatial-regression-spatiotemporal/exercises/L1.md) · [۳۰ پاسخ](M72-spatial-regression-spatiotemporal/solutions/L1.md) | [۱۵ کارگاه](M72-spatial-regression-spatiotemporal/exercises/L1-software.md) |

جمع استاندارد شمارشی فاز: **۱۲۰ تمرین عمومی و ۱۲۰ پاسخ مرتبط، ۶۰ تمرین نرم‌افزاری پاسخ‌دار** (برای هر یک از چهار درس، سه تمرین از هر پنج ابزار). در برخی تمرین‌های قدیمی توضیح پاسخ‌ها کوتاه است؛ شمارش تعداد به معنی کفایت عمق تمام پاسخ‌ها نیست.

## داده، نقشه و کنترل کیفیت
- [منشأ داده و Codebook کامل](DATA_PROVENANCE.md)
- [مولد قابل بازتولید Python با seed مشخص](scripts/generate_phase10.py)
- [کنترل عددی Python](scripts/validate_phase10.py)
- [گزارش ممیزی اولیه](REWRITE_AUDIT.md)
- [گزارش نهایی کنترل کیفیت، شواهد آزمون و موارد باز (QUALITY_CONTROL_REPORT)](QUALITY_CONTROL_REPORT.md)
- [اجرای آموزشی Gaussian SAR، CAR شرطی و GWR با Python](scripts/advanced_spatial_demo.py)

- [نقشه مصنوعی SIR در M71](M71-disease-mapping-spatial-clusters/figures/synthetic_SIR_grid.svg)
- [نقشه مصنوعی نسبت شمار در ماه‌های ۱۹–۲۴ در M72](M72-spatial-regression-spatiotemporal/figures/synthetic_outbreak_period_grid.svg)

### مجموعه‌های داده جدید
- [M70 ماهانه، ۷۲ ماه](M70-time-series/data/M70_monthly72_synthetic.csv)
- [M71 شبکه ۱۶ منطقه](M71-disease-mapping-spatial-clusters/data/M71_grid16_synthetic.csv)
- [مجاورت rook در ۲۴ یال](M71-disease-mapping-spatial-clusters/data/M71_M72_rook_undirected_edges.csv)
- [M72 پنل ۵۷۶ منطقه-ماه](M72-spatial-regression-spatiotemporal/data/M72_area_month_panel_synthetic.csv)

## چگونه اجرا کنیم؟
در پوشه `phase-10-time-series-spatial`:
```bash
python3 scripts/generate_phase10.py
python3 -m pip install numpy pandas scipy statsmodels patsy
python3 scripts/validate_phase10.py
```
**توجه:** اجرای مجدد generator فایل‌های CSV مربوط به داده مصنوعی جدید را بازنویسی می‌کند؛ برای کنترل بدون تغییر داده، ابتدا checker را اجرا کنید. در کار پژوهشی از virtualenv و نسخه‌های pin شده استفاده کنید. کتابخانه‌های `libpysal`, `esda`, `spreg`, `sf`, `spdep`, `spatialreg` ابزارهای تخصصی مکمل‌اند و باید جداگانه نصب شوند.

## خطرات علمی که باید پیش از انتشار حل شوند
- مثال‌های کاملاً قطعی legacy برای محاسبه دستی خوب‌اند ولی برای استنباط autocorrelation یا مدل چندسطحی کافی نیستند.
- پارامترهای EB باید از داده برآورد شوند؛ prior ثابت را به‌عنوان empirical Bayes معرفی نکنید.
- یک شبکه مصنوعی مربعی، نقشه جغرافیایی واقعی و CRS ندارد.
- `truth_outbreak` فقط برای ارزیابی بازسازی مدل مولد است و در تشخیص آینده نباید وارد ورودی مدل شود.
- روی داده‌های کم‌شمار و ۱۶ ناحیه، آزمون‌های LISA و CAR نیازمند تحلیل حساسیت و uncertainty هستند.
- سلامت محاسبات Python اثبات پشتیبانی بومی روش‌ها در Excel/SPSS/Prism نیست.
- پیوند ویدئوهای قدیمی صرفاً عنوان ناشر و URL ثبت‌شده دارند؛ تأیید مشاهده محتوا نیاز به بازبینی مستقل دارد.


## تکمیل مرحله دوم بازنویسی (۳۰ دسامبر ۲۰۲۶)

- [کارگاه پژوهشی M71](M71-disease-mapping-spatial-clusters/lessons/RESEARCH-LAB.md) · [کارگاه پژوهشی M72](M72-spatial-regression-spatiotemporal/lessons/RESEARCH-LAB.md)
- ۶۰ پاسخ M71/M72 بازنویسی و گسترش یافتند؛ ۱۸ تمرین پژوهشی اضافه با حل در همین دو درس.
- [M71 Python](scripts/m71_mapping_lab.py) · [M72 Python](scripts/phase10_advanced_lab.py) · [R (اجرا نشده)](scripts/phase10_advanced_lab.R)
- [فهرست ممیزی ۱۰۲ فایل اصلی](references/ORIGINAL_SOURCE_INVENTORY.tsv) · [گزارش QA به‌روزشده](QUALITY_CONTROL_REPORT.md)
- [نقشه هشدار ماه ۱۹](M72-spatial-regression-spatiotemporal/figures/prospective_month19.svg)؛ شبکه مصنوعی، نه نقشه جغرافیایی واقعی.


## مرحله سوم: اعتبارسنجی پیشرفته و استنباط

- [کارگاه M70: HAC، GLS، Poisson ITS و rolling forecasts](M70-time-series/lessons/RESEARCH-LAB.md) (۱۲ تمرین تکمیلی پاسخ‌دار).
- [کارگاه M72: BYM2 MCMC، GWR بلوکی و Scan چندسناریویی](M72-spatial-regression-spatiotemporal/lessons/VALIDATION-LAB.md) (۱۰ تمرین تکمیلی پاسخ‌دار).
- [همراه R پایه؛ هنوز اجرا نشده](scripts/phase10_validation_companion.R).
- مجموع چهار درس: ۱۲۰ تمرین عمومی اصلی + ۴۰ تمرین عمومی تکمیلی + ۶۰ تمرین نرم‌افزاری = ۲۲۰. گزارش QA وضعیت واقعی بازآزمایی را ثبت می‌کند.

</div>
