# M47 | Research extension: confounding, interactions and influence

**Status:** Supplement to existing L1–L3, not certification of exercise completeness.

The estimand must be stated before model fitting. In E(Y|X,Z)=β0+β1X+β2Z, β1 is a conditional mean contrast per X unit, not an automatically identified causal effect. Correlated predictors cause variance inflation but do not by themselves prove confounding. Causal adjustment should consider temporal ordering, DAGs, colliders and mediators; outcome-driven covariate selection is not a substitute.

The repo's M47 sample compares a raw hours slope ≈3.040 with an adjusted slope ≈0.690 after prior achievement and group. Explain this as two different conditional contrasts. With an interaction term X×G, slopes are β1 in G=0 and β1+β3 in G=1; test H0:β3=0 directly instead of comparing two separate p values. Dummy coding sets the reference group.

VIF_j=1/(1-R_j²) quantifies variance inflation; for R_j²=.8, VIF=5. Hat matrix H=X(X'X)^(-1)X'; Cook's D diagnoses how deletion changes fit; no universal cut-off mandates deletion. The existing VALIDATION notes a strongly influential record (id 60), an excellent case for a prespecified sensitivity analysis. HC3 sandwich standard errors address some heteroscedastic inference problems but cannot repair wrong mean form, dependence or causality.

**Worked checks:** (a) For y=2+.5x+3G+.2xG at x=4, predicted A=4 and B=7.8, a contrast of 3.8. (b) If R_j²=.9, VIF=10 and the corresponding SE inflation factor relative to orthogonal predictors is √10≈3.162 under otherwise comparable conditions. (c) In a fitted model with x centered at 9, the group main effect compares groups at x=9, not x=0.

**Software paths:** Excel: ToolPak regression with manually formed dummy and interaction columns; VIF through auxiliary fits and Cook by formulas (partial). R: lm, hatvalues, cooks.distance, car::vif and sandwich::vcovHC type HC3 (full with packages). SPSS: Linear Regression, collinearity diagnostics and Save Cook values (full for standard OLS). Prism: regression and diagnostics depend on product version; do not assume HC3 support (partial). Python: statsmodels.formula.api.ols, get_influence and get_robustcov_results(cov_type="HC3") (full). Cite version and test each path before publication.

**Practice prompts with answers:** P1: Does large VIF bias coefficients? No, it commonly increases uncertainty without automatically biasing unbiased OLS. P2: Can significant vs nonsignificant group slopes prove different effects? No; use interaction test. P3: Should record 60 be deleted because Cook is large? No; inspect provenance and report full-data and sensitivity analyses.