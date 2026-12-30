# QA تکمیلی درس ۱۴٫۱

کامیت هم‌زمان 21aad55b7b860682a631d73789b97fa1a971acd3 دارای ۳۰ تمرین تازه پاسخ‌دار و ۱۵ کارگاه است و حفظ شد. در این نوبت ۱۳ تمرین تکمیلی، آزمایش‌های جهت با داده Ct و logCFU، محاسبه کران یک‌طرفه، اندازه اثر و توان و راهنمای پنج نرم‌افزار اضافه شد. مثال اصلی مشترک است و دوباره به عنوان تمرین مستقل شمرده نمی‌شود.

```text
1 primary greater t 2.0 df 24 P [np.float64(0.028469924968295864), np.float64(0.9715300750317042), np.float64(0.05693984993659173)] CI ConfidenceInterval(low=np.float64(49.87220287674395), high=np.float64(58.12779712325605))
2 primary two-sided t 1.414213562373095 df 4 P [np.float64(0.11509982054024945), np.float64(0.8849001794597505), np.float64(0.2301996410804989)] CI ConfidenceInterval(low=np.float64(18.073513677044886), high=np.float64(25.926486322955114))
3 primary less t -1.9639610121239313 df 5 P [np.float64(0.9466272388224539), np.float64(0.05337276117754612), np.float64(0.10674552235509224)] CI ConfidenceInterval(low=np.float64(4.536685693019677), high=np.float64(8.463314306980324))
PASS: numerical assertions for directional tests and CI
```

Python اجرا شد؛ R و GUIهای تجاری اجرا نشده‌اند. مراجع رسمی بررسی شدند. این QA تکمیلی مستقل از گزارش قبلی است.
