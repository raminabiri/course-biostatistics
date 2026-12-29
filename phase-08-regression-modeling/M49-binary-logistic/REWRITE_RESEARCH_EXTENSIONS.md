# M49 | Research extension: probability, OR, calibration and Firth

**Status:** Supplement to L1–L3.

Binary logistic regression models log[p/(1-p)] = β0+β1x; p=1/(1+exp(-η)). The exponentiated coefficient exp(β1) is a conditional odds ratio; it is not a risk ratio, and the OR is non-collapsible even without confounding. For the existing A (8/20 outcomes) and B (12/20 outcomes), pA=.4, pB=.6, OR=(12×12)/(8×8)=2.25, whereas risk ratio=.6/.4=1.5.

Hosmer–Lemeshow depends on binning and sample size; non-significant test is not proof of good calibration. Show calibration intercept/slope and plot, Brier score and discrimination with internal and external validation. Wald intervals can mislead for rare outcomes or complete/quasi separation. Firth penalized likelihood corrects first-order bias and can provide finite coefficients under separation; record software, CI method and variable coding.

**Worked checks:** β=ln3 gives OR=3; with baseline risk=.1, new risk=.3/(.9+.3)=.25, not .30. At η=0, p=.5. Replacing B with 6/20 successes gives OR=(6×12)/(14×8)=.642857.

**Software:** Excel Solver is a limited workaround, not a native validated binary logistic inferential engine. R glm(...,family=binomial()), predict(...,type="response"), logistf::logistf for Firth. SPSS Binary Logistic for MLE but do not assume Firth built-in. GraphPad Prism dose-response logistic curves are **not** individual-level binary logistic regression; official GraphPad FAQ distinguishes them. Python statsmodels Logit/GLM Binomial, sklearn metrics; a validated implementation is required for Firth, which is not the standard statsmodels Logit option.

**Review questions:** Is OR=2 interpreted as double risk? No. Does HL p>.05 prove calibration? No. Can separation be solved by adding an arbitrary tiny number without caveats? Not as a universal statistically equivalent solution.

References: https://www.graphpad.com/support/faqid/618/ ; https://search.r-project.org/R/refmans/stats/html/family.html