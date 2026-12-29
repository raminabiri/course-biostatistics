# M54 | Research extension: information criteria, CV and regularization

**Status:** Supplement to L1–L3.

AIC=−2 logLik+2k; BIC=−2 logLik+k ln n. The existing example has model A logLik=−120,k=2 and B logLik=−115,k=5 on n=100 observations: AICs 244 and 240 (B preferred) while BICs 249.210 and 253.026 (A preferred). They use different complexity penalties and are not percentages of prediction accuracy. Compare likelihoods only for compatible data, outcomes and likelihood definitions; quasi-Poisson lacks a standard full likelihood suitable for ordinary AIC.

Stepwise searches use the data many times and can inflate apparent significance; explain model-selection uncertainty, confounder preservation and unstable predictors. In K-fold CV, every preprocessing step (imputation, centering, scaling and selection) must be fit only on training folds. Hyperparameter tuning needs inner CV; a separate outer evaluation (nested CV) estimates performance of the whole tuning process. Repeated samples from the same patient or center must not leak across train and test splits.

With standardized predictors and unpenalized intercept, Ridge minimizes SSE+λΣβj² and LASSO minimizes SSE+λΣ|βj|; Ridge shrinks coefficients, LASSO may set some exactly zero. The λ convention differs across glmnet and scikit-learn, so compare fitted predictions and objective definitions rather than unaligned numeric λ values.

**Worked checks:** At logLik=−50,k=3, AIC=106. For n=100 the BIC penalty per extra parameter is ln100≈4.605. Imputing missing data before splitting leaks validation distributions into model training, creating optimistic performance.

**Software:** Excel AIC/BIC arithmetic and small manual CV only; R AIC/BIC, glmnet::cv.glmnet with nested outer loop; SPSS stepwise features and limited penalization depending version; Prism selected nonlinear model comparisons, not general LASSO/Ridge; Python scikit-learn Pipeline, GridSearchCV and cross_validate plus statsmodels likelihood criteria. Record metric, splitting strategy, uncertainty, random state and software versions.

**Review:** Distinguish the inferential estimand from a prediction target; never claim an externally validated clinical model from internal R² alone.