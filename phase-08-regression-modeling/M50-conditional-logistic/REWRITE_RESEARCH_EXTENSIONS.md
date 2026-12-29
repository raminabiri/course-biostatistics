# M50 | Research extension: matched case-control likelihood

**Status:** Supplement to L1–L2.

Within matched stratum s with exactly one case, the conditional likelihood contribution for case i is exp(x_is β) / Σ_j exp(x_js β). The stratum-specific intercept cancels by conditioning on the total case count. Covariates constant within every stratum cannot have their own coefficients identified. Sampling a fixed case-control ratio does not estimate disease prevalence or absolute risk.

The existing 40-pair sample has 12 case-only exposed and 4 control-only exposed discordant pairs, giving matched OR=12/4=3, logOR=1.098612. Concordant pairs provide no information about this binary within-pair contrast, even though they remain part of the study. A two-sided exact sign/binomial test on 16 discordant pairs has p≈.07681, which need not equal a Wald approximation. With one case and two controls in a stratum, include all three in the denominator rather than discarding a control.

**Worked checks:** Discordants 15 vs 5 give OR=3. If β=ln3 for a discordant pair with predictor 1 vs 0, conditional case probability of the exposed individual =3/(1+3)=.75. In a three-person set with exp scores (2,1,1), probability the first is case =2/4=.5.

**Software:** Excel only hand calculations or custom Solver code; ordinary ToolPak is not conditional likelihood fitting. R survival::clogit(case ~ exposure + strata(set_id), data=d). SPSS possible appropriate stratified Cox implementations depending on version and workflow, but unstratified binary logistic is not equivalent. Prism not supported. Python statsmodels.discrete.conditional_models.ConditionalLogit with explicit groups. Confirm loss of invariant strata and proper matched data coding.

**Review:** Report matching design, stratum IDs, counts of discordant sets, conditional OR with CI, and residual within-stratum confounding limitations.