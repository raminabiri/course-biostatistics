# M48 | Research extension: splines, Huber and quantiles

**Status:** Supplement to L1–L3.

Polynomial mean models have derivative β1+2β2x for a quadratic and must be interpreted over the observed domain; a large-degree polynomial can oscillate at boundaries. With the existing equal-spaced knots 4,12,20, one normalized RCS basis is h(x)=[(x−4)_+³−2(x−12)_+³+(x−20)_+³]/256; h(12)=2. This expression is specific to these knots, not a universal formula for arbitrary knots. A natural cubic spline is linear outside boundary knots, but extrapolation may still be inaccurate. Location/number of knots should be decided with clinical plausibility and validation rather than fishing for significance.

Huber loss for standardized residual u with cutoff c is u²/2 when |u|≤c, otherwise c|u|−c²/2. It reduces large-residual leverage in the loss but cannot guarantee robustness to leverage points far in predictor space. Quantile regression minimizes the check loss ρτ(u)=u(τ−I(u<0)); τ=.5 models the conditional median and τ=.9 an upper conditional quantile, not a mean confidence limit. Quantile crossing and dependence within subject must be checked.

**Worked checks:** At u=4,c=1.5, Huber loss=4.875 versus quadratic loss=8. At τ=.8, residual +3 costs 2.4 and −3 costs .6. At knots x=12, only the first truncated cubic contributes: 8³/256=2.

**Software:** Excel polynomial columns/full OLS; spline columns manually, Huber/quantile via Solver are workarounds with challenging uncertainty. R splines::ns, rms::rcs, MASS::rlm and quantreg::rq. SPSS polynomial by COMPUTE, specialized methods depend on version/extensions. Prism nonlinear polynomial curve fit is not a validated substitute for RCS/quantile regression. Python patsy.cr, statsmodels.RLM and QuantReg. Record differing spline-basis parameterizations and knot constraints.

**Review questions:** Why can SSE training decrease with polynomial degree while test error grows? Overfitting. Is conditional median the same as mean for skewed Y? No. Does a natural spline's linear tail prove biological linearity? No.