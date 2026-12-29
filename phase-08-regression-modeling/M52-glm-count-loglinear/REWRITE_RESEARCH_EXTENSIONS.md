# M52 | Research extension: Poisson, NB, offset, zero processes and loglinear cells

**Status:** Supplement to L1–L3.

For counts Y and positive exposure t, log μ = log t + β0 + xβ; log t is an offset with coefficient fixed at one. exp(β) is an incidence-rate ratio. Existing example: group A 30 events / 300 person-time =.10; group B 70 / 500=.14, giving IRR=1.4, not raw count ratio 70/30. The Poisson distribution assumes conditional variance μ; dispersion diagnostics must also inspect clustering and misspecified functional form.

For NB2, Var(Y|X)=μ+αμ². For zero-inflated Poisson, P(Y=0)=π+(1−π)e^(−μ): the nonstructural component can also generate zero. In hurdle models all zeros come from a binary hurdle component and positive counts follow a zero-truncated distribution. ZIP and hurdle are therefore different data-generating hypotheses; overdispersion is not in itself proof of a structural-zero class. Loglinear table models use log expected cell count with main and interaction terms, imposing conditional-independence restrictions.

**Worked checks:** Rate .14 with exposure 250 implies E[Y]=35. IRR=1.4 implies β=ln1.4≈.336472. For ZIP π=.3 and μ=2, P0=.3+.7exp(−2)=.394735; pure Poisson P0=.135335.

**Software:** Excel hand rates, likelihood and Solver for examples, not native ZIP/ZINB. R glm(...,family=poisson,offset=log(exposure)), MASS::glm.nb, pscl::zeroinfl and pscl::hurdle. SPSS GENLIN for supported count models and offset with version-specific limits. Prism cannot be assumed a complete generalized count-model platform. Python statsmodels GLM Poisson, NegativeBinomial and ZeroInflatedNegativeBinomialP; check exposure, inflation covariates and dispersion parameter conventions.

References: https://www.statsmodels.org/dev/generated/statsmodels.discrete.count_model.ZeroInflatedNegativeBinomialP.html ; https://search.r-project.org/R/refmans/stats/html/family.html