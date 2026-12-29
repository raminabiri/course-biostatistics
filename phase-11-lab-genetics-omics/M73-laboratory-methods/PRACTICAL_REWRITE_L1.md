# M73-L1 practical work across five platforms

## Reference toy dataset and checked calculations
Read `data/M73_L1.csv` with columns `x,signal`. Input pairs (0,2),(1,5),(2,8),(3,11),(4,14),(5,17) are **synthetic and perfectly collinear**. Expected OLS estimates: intercept=2, slope=3, inverse concentration of signal 12.5 =3.5. Hypothetical independently obtained response SD=.3 gives *illustrative* LOD=.33 and LOQ=1 by 3.3σ/b and 10σ/b; neither estimate is validated. True analytical uncertainty cannot be estimated from zero residual variance here.

**Support:** Excel (linear regression/calculation, partial uncertainty), R (full), IBM SPSS (linear regression and manual inverse), GraphPad Prism (linear standard curve/interpolation), Python (full). SPSS and Prism proprietary GUI execution: **not tested in this environment**. The below tasks include independently checkable expected results and do not claim GUI execution.

## Excel (3 distinct exercises, with worked answers)
1. Import CSV via Data > From Text/CSV. Assume header row 1 and values A2:B7. In D2 enter `=SLOPE(B2:B7,A2:A7)`; E2 `=INTERCEPT(B2:B7,A2:A7)`. **Answer:** D2=3; E2=2, because every pair lies on y=2+3x. Ensure x and signal are not swapped.
2. In F2 enter `=(12.5-E2)/D2`. **Answer:** 3.5; subtract background before dividing. Sanity check: x=3 gives 11 and x=4 gives 14, enclosing 12.5.
3. In G2 enter `=3.3*0.3/D2`; H2 `=10*0.3/D2`. **Answer:** .33 and 1, respectively. These are exploratory formula-based limits, **not** assay certification. Recalculate for slope=6: .165 and .5.

## R (3 practical exercises, with worked answers)
Run from module root in an R console (R base functions):
```r
d <- read.csv("data/M73_L1.csv")
fit <- lm(signal ~ x, data=d)
coef(fit)                      # (Intercept)=2, x=3
unknown <- (12.5 - coef(fit)[1]) / coef(fit)[2]
stopifnot(isTRUE(all.equal(unname(unknown),3.5)))
sigma <- .3
limits <- c(LOD=3.3*sigma/coef(fit)[2], LOQ=10*sigma/coef(fit)[2])
print(limits)
```
1. **Fit:** `coef(fit)` gives (2,3). Formula `lm(y~x)` regresses signals on known concentrations.
2. **Invert:** computed unknown=3.5. Check `predict(fit,newdata=data.frame(x=3.5))` gives 12.5.
3. **Limits and flaw:** `limits` gives .33 and 1. `sigma(fit)` equals 0 within floating rounding and must **not** replace independent sigma=.3. Investigate low-concentration replication before reporting LOD.

## IBM SPSS Statistics (3 practical exercises)
Import the CSV using File > Import Data > CSV, check both numeric columns in Variable View, then run:
```spss
REGRESSION /DEPENDENT signal /METHOD=ENTER x.
```
1. **Model:** Unstandardized B for Constant=2, and x=3; verify by calculating 2+3×5=17. Model's zero residual variation is intentionally unrealistic.
2. **Unknown:** use Transform > Compute Variable to create x_unknown with expression `(12.5-2)/3` in a one-row practice dataset. **Answer:** 3.5. SPSS does not auto-interpolate unknowns from the previous regression in this command.
3. **Precision:** in a separate three-row control dataset (9.8,10,10.2), Analyze > Descriptive Statistics > Descriptives to get mean 10 and sample SD .2; compute CV=100×.2/10=2%. **Answer:** 2%; results indicate repeatability, not trueness. SPSS GUI **not executed** here.

## GraphPad Prism (3 practical exercises)
1. Create XY table with x=0..5 and single Y signal=2,5,8,11,14,17, Analyze > Linear regression. **Answer:** slope 3, intercept 2, the residual variance is effectively zero; do not treat R²=1 as proof of method validation.
2. Add unknown row with blank X and Y=12.5, enable interpolation of unknowns from a standard curve where supported by selected regression workflow. **Answer:** 3.5; confirm against manual inversion. Cross-check GraphPad guide: https://www.graphpad.com/guides/prism/latest/curve-fitting/reg_interpolating_with_linear_or_n.htm
3. Create Column control data 9.8,10,10.2; run descriptive statistics. **Answer:** mean=10, SD=.2, CV=2%; not an estimate of reproducibility between days. GUI **not executed** here.

## Python (3 practical exercises)
Run from module root with Python 3.11+ (stdlib only):
```python
import csv, statistics, math
with open("data/M73_L1.csv", newline="") as f:
    rows=list(csv.DictReader(f))
x=[float(r["x"]) for r in rows]
y=[float(r["signal"]) for r in rows]
fit=statistics.linear_regression(x,y)
assert math.isclose(fit.slope,3,abs_tol=1e-12)
assert math.isclose(fit.intercept,2,abs_tol=1e-12)
unknown=(12.5-fit.intercept)/fit.slope
assert math.isclose(unknown,3.5)
print(fit,unknown)
```
1. **Fit:** `statistics.linear_regression` yields slope=3 and intercept=2.
2. **Inverse:** `unknown` is 3.5, not 4.1667.
3. **QC and limits:** run `statistics.stdev([9.8,10,10.2])` (result .2), compute CV=2%; using a *separate hypothetical* signal SD=.3 computes LOD=.33 and LOQ=1. Beware confusing control concentrations and signal SD units.

## Reproducibility and test state
The original module already contains `python/M73_L1.py`, `r/M73_L1.R`, and `data/M73_L1.csv`. The exercises here state expected outputs. No direct Excel/SPSS/Prism execution was conducted. Independent repository CI is required to record exact runtimes and versions. Neither a test script nor an expected output is evidence that a specific GUI was executed.
