# داده و روش اجرای دسته دوم
داده‌ها مصنوعی‌اند، به اشخاص یا مطالعات واقعی تعلق ندارند و ادعای ثبت یا تایید اخلاق ندارند.
- diagnostic.csv: reference=0/1 برچسب مرجع، index=0/1/indeterminate شاخص، n شمار افراد مستقل در سلول؛ نامعین نتیجه مشاهده شده است نه NA.
- review.csv: study شناسه فرضی، event_t,n_t مداخله و event_c,n_c کنترل؛ رویداد نامطلوب، افق یکسان فرضی؛ هر سطر مطالعه مستقل.
- predictions.csv: id شناسه فرد، site=B محیط فرضی، observed=0/1 پیامد، predicted احتمال ثابت پیش‌بینی؛ مدل تولیدکننده در دسترس نیست، ارزیابی تمرینی است نه ارزیابی خارجی واقعی.
از همین پوشه `python analysis.py`؛ numpy 2.3.5، pandas 2.2.3، scipy 1.17.0. output: expected.txt. R: Rscript analysis.R (base R). SPSS: analysis.sps. Excel/Prism مسیر software.md. فقط Python اجرا شده.
