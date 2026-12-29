# Phase 05 — scientific methods supplement / افزوده علمی روش‌های ناپارامتری

This supplement is part of the revision branch and must be read with the original 12 lessons. It **does not claim to replace all the existing lesson text or full exercise sets.** Examples are constructed educational examples, not patient records.

## 1. Why “nonparametric = median comparison” is scientifically wrong
The name “nonparametric” does not mean assumption-free. Rank tests often impose independence, exchangeability, equality of distributions under a sharp permutation null, or symmetry. Their statistics may be affected by spread and shape. A Mann–Whitney result is naturally expressed through **relative effects** `P(X>Y)+0.5P(X=Y)`, with the direction defined explicitly; a raw median difference is a different estimand. Without equal-shape/location-shift assumptions, rejection of the Mann–Whitney null does not establish a difference in population medians. Equal medians do not imply equal distributions. Conversely, wildly unequal medians in highly irregular distributions need not give the same inferential answer as a location-shift model.

Differentiate: a test statistic; its exact or approximate null distribution; the *target estimand*; and an effect estimate with uncertainty. Report all four when feasible. In a randomized experiment, a permutation distribution can target exchangeability or a sharp no-effect null, depending on how labels are generated. Those are not automatically identical to a general null of equal means or medians.

## 2. M30 — one-sample and paired samples

### Sign test
For independent differences `D_i=after_i-before_i`, discard ties `D_i=0` under the classical conditional construction. Given `n_+=sum(D_i>0)`, `n_-=sum(D_i<0)`, let `n=n_++n_-`. Under `H0: P(D>0|D!=0)=1/2` and independent observations, `S=n_+ ~ Binomial(n, 1/2)`. The probability of a negative change is `1-P(D>0|D!=0)`. Conditional exclusion of zeros changes the population target; always report their count. When the population distribution is continuous with a unique median, the usual equal-sign null corresponds to a median of zero. With positive point mass at zero, a sign-balance null and a median null can differ.

Example: five negative and three positive changes, none zero: `P(S<=3)=(1+8+28+56)/256=93/256=0.36328125`; conventional symmetric two-sided exact `p=186/256=0.7265625`. This calculation alone cannot estimate minutes saved or establish clinical value. Report a binomial exact CI for the conditional positive-sign probability; convert orientation carefully. In small samples intervals are necessarily broad.

### Wilcoxon signed-rank
From nonzero `D_i`, rank `|D_i|` from 1 to n, use midranks on equal absolute values, and sum ranks with positive sign `W_+`. In the no-tie, independent, symmetric-zero-sign null, `E(W_+)=n(n+1)/4`; `Var(W_+)=n(n+1)(2n+1)/24`. With fixed midranks `r_i`, the sign-randomization variance becomes `sum(r_i^2)/4`, conditional on magnitudes and under symmetric independent signs. Choices about zero differences (Wilcox vs Pratt) and continuity correction affect results; document them. Exact p-values can be constructed by enumerating the `2^n` signs when practical.

Example: `D=(-1,3,-4)` gives absolute ranks 1,2,3 and `W_+=2`; changing -4 to +4 yields `W_+=5`. Under symmetry, the signed-rank test can be seen as a test of zero pseudomedian / zero location in a shift family. It is not a general distribution-free test of the **median** for arbitrary asymmetric differences. A paired Hodges–Lehmann (one-sample) estimator is the median of Walsh averages `(D_i+D_j)/2` over `i<=j`; it need not equal the median of raw `D_i`.

### Wald–Wolfowitz runs
Runs test analyzes **sequential order**, not paired treatment effects. For a prespecified binary sequence containing `n_1` ones and `n_0` zeros, `R=1+sum_{i=2}^N 1(x_i!=x_{i-1})`; under uniformly random arrangements conditional on counts, `E(R)=1+2n_0n_1/N` and `Var(R)=2n_0n_1(2n_0n_1-N)/(N^2(N-1))` where `N>1`. Sequence `0,0,1,1,0,1,0` has 5 runs. Low R suggests clustering; high R alternation; neither establishes its cause. Preselect threshold for dichotomizing a quantitative quality-control signal; do not threshold after peeking at the most significant result. For short runs use enumeration over `C(N,n_1)` distinct sequences. Two-sided discrete p-value conventions (double smaller tail vs probability ordering) differ and must be named.

## 3. M31 — two independent samples

### Mann–Whitney U / Wilcoxon rank sum
Given independent groups `X_1..X_m`, `Y_1..Y_n`, define `U_X=sum_{i,j}[1(X_i>Y_j)+0.5 1(X_i=Y_j)]`. Pooled midrank sum satisfies `U_X=R_X-m(m+1)/2`, and `U_X+U_Y=mn`. Relative effect `A=U_X/(mn)`; rank-biserial `r_{rb}=2A-1` using this orientation. Under a continuous common-distribution null, `E(U_X)=mn/2`, `Var(U_X)=mn(m+n+1)/12`. Tie-adjusted variance and exact/permutation calibration depend on the method. At equal distributions, A=0.5; under more general distributional configurations A=0.5 is not equivalent to equality of distributions, and a standard permutation p-value needs its exchangeability justification.

Constructed example `X=(2,4,8)`, `Y=(1,3,7)`: pairwise wins of X are (1,2,3), total `U_X=6`; `A=6/9=0.6667`, `r_rb=1/3`. Medians 4 and 3 differ by 1, but the median of nine cross-group differences `X_i-Y_j` is a separate HL-type estimator. State the intended estimand before assigning a name to its CI.

### Two-sample Kolmogorov–Smirnov
`D=sup_t |Fhat_X(t)-Fhat_Y(t)|` compares the **entire empirical CDFs**. A smaller value distribution has a larger CDF at the same t; define direction carefully. The familiar continuous-null exact distribution is not automatically valid for discrete MIC dilution data with ties. Use label permutation preserving group sizes for a justified randomization null, or a method explicitly designed for discrete distributions. It is not a generic test of medians or paired observations.

### Median test
Pool observations, determine and prespecify tie treatment at the pooled median; construct a 2×2 table of above/below counts (or a suitably defined table) and use a chi-square or exact contingency analysis. The test discards magnitude and within-side order, often losing power. Test of **pooled-median categorization** is not by itself a universal equality-of-median inference, particularly with discontinuities, ties, or unusual sampling designs.

### Hodges–Lehmann for two groups
A useful descriptive shift estimator is `median_{i,j}(X_i-Y_j)`, the median of all mn cross-sample differences. It generally differs from `median(X)-median(Y)`; it equals a meaningful constant shift under an appropriate common-shape location-shift model. A confidence interval can be constructed by inverting appropriate rank tests (with clearly stated assumptions and conventions) or by defensible bootstrap procedures respecting the observational unit. Do not equate an off-the-shelf Wilcoxon CI with a median-difference CI without checking the software's definition.

## 4. M32 — three or more independent or related groups

### Kruskal–Wallis
Pool N observations from k independent groups; use midranks `r_i` for ties. For group j of size `n_j` and rank sum `R_j`, `H = 12/[N(N+1)] sum_j (R_j^2/n_j)-3(N+1)`. Apply tie correction `C=1-sum_t(t^3-t)/(N^3-N)`, `H_c=H/C` if `C>0`. Under large-sample regularity and a common-distribution null, approximate `chi-square(k-1)`. Rejecting shows rank distributions differ; it does not identify which groups, prove all medians differ, or measure fold change. Post hoc Dunn comparisons use a joint pooled rank variance and correction for testing multiple pairs. Conover–Iman has a **different variance calibration**; not interchangeable with Dunn. Decide Holm or other adjustment before comparing.

### Ordered trend: Jonckheere–Terpstra
When dose levels are **ordered beforehand**, accumulate concordant cross-group comparisons `J=sum_{a<b}sum_{i in a,j in b}[1(Y_j>Y_i)+.5 1(Y_j=Y_i)]`. Unlike a generic omnibus test it targets directional ordered alternatives. Pairwise comparisons reuse observations: never pretend all indicators are independent to compute the variance. Record monotonicity assumption and one-sided direction; do not infer a linear change in original units merely from significant J.

### Friedman / related blocks
For n independent complete blocks and k related conditions, rank within each block; for column rank sum `R_j`, `Q=12/[n k(k+1)] sum_j R_j^2 - 3n(k+1)`. With no ties `Q≈chi-square(k-1)`; handle ties and missing blocks explicitly. Kendall's concordance `W=Q/[n(k-1)]` under the matching convention and tie adjustment. W is a strength of rank concordance/condition differences, not a standardized clinical effect in physical units. Nemenyi and Conover post hoc procedures carry different reference distributions and multiplicity behavior; do not substitute Prism's Dunn workflow for them.

### Quade blocked test
Rank responses **within each block**, then score block ranges across blocks and use rank-weighted within-block contrasts. This emphasizes blocks with greater observed dispersion; it is **not** the Quade-style ranked-covariate ANCOVA in M33. Examine whether block range plausibly reflects informative heterogeneity vs measurement noise.

## 5. M33 — factorial nonparametric analysis

### Aligned Rank Transform (ART)
Plain pooled ranking and factorial ANOVA cannot generally isolate interactions. ART makes a **term-specific alignment** (remove nuisance terms), ranks each aligned response *across all units*, then fits the full factorial model to those ranks and interprets only the corresponding aligned term. For a balanced 2×2 design with cell mean `mu_ab`, marginal means `mu_a.`, `mu_.b`, grand mean `mu_..`, and observation `y_abk`: 
- `aligned_A=y_abk-mu_ab+mu_a.-mu_..`
- `aligned_B=y_abk-mu_ab+mu_.b-mu_..`
- `aligned_AB=y_abk-mu_a.-mu_.b+mu_..`.
These elementary equal-weight margins are **not a general substitute** for model-based alignment in arbitrary unbalanced or mixed designs. For repeated/clustered data, specify the subject/random effects correctly. In R use `ARTool::art(...)` after checking its actual supported design, and `art.con(...)` / ART-C for targeted contrasts as appropriate. Never read a nuisance effect F from another term's aligned model.

### Scheirer–Ray–Hare (SRH)
Historically, SRH applies an ANOVA-like decomposition to pooled ranks and calibrates effect sums of squares using the appropriate rank variance. It is vulnerable to interaction-power and design/imbalance issues, so do not call it equivalent to ART. Label it a sensitivity or teaching analysis when ART is primary; prespecify analyses to avoid choosing the smaller p-value.

### Ranked ANCOVA (Quade-style)
One approach ranks covariate and outcome, models the outcome ranks versus covariate ranks, then compares residuals across groups. This is a **particular two-step rank-residual procedure**, not generically equivalent to a full covariate-adjusted group comparison. Covariate imbalance can affect residual approaches, and the software method must specify its estimand, linear common-rank-slope assumption, group selection, and inferential calibration. For scientific reporting compare a full joint group+covariate rank model or an appropriate robust/semiparametric covariate-adjusted model as sensitivity. Do not present differences on the rank scale as original-unit adjusted differences.

## 6. Shared statistical decision protocol
1. Specify the unit (patient, animal, isolate, hospital, culture), outcome, exposure, pairing/blocking, missingness and clustering **before** choosing software.
2. Identify the scientific estimand: sign probability, pairwise superiority, median shift under a model, distribution distance, ordered stochastic trend, within-block differences, or factorial interaction. No automatic “nonparametric on median” shortcut.
3. Plot raw distributions: patient-level dot plot, ECDF, distribution by dose, paired trajectories or interaction plot. A single normality-test p-value is not an adequate decision rule.
4. Check independence/exchangeability. Technical replicates within one biological sample are not independent patients/isolates.
5. Select exact enumeration or permutation when finite-sample assumptions and design justify it; specify tie strategy, zeros, one-/two-sided tail definition, multiple-testing family.
6. Report test, statistic, effective n, effect size and directional definition, CI method, adjusted p where relevant, and clinical/biological scale.
7. Carry out a sensitivity analysis: remove/winsorize only with justification, compare relevant robust methods, and assess missingness. Do not reinterpret a p>0.05 as equivalence.

## 7. Software support — accurate boundaries
| Method | Excel | R | IBM SPSS | Prism | Python |
|---|---|---|---|---|---|
| Sign, signed rank | Hand formulas/conditional exact workaround | `binom.test`, `wilcox.test` (method-dependent) | Nonparametric procedures, version-dependent | Signed rank; sign may require workaround | SciPy `binomtest`, `wilcoxon` |
| Runs | Manual counts/enumeration | Custom / verified package | Runs test by version | Plot/count only; exact test external | Custom enumeration |
| Mann–Whitney | Manual ranking | `wilcox.test` | Independent samples tests | Mann–Whitney | `scipy.stats.mannwhitneyu` |
| Two-sample KS | ECDF manual; permutation via script | `ks.test` (ties need care) | Two-sample KS where supported | Version-dependent; check documentation | `scipy.stats.ks_2samp` (ties need care) |
| Kruskal–Wallis | Manual ranks | `kruskal.test` | Independent samples tests | Kruskal–Wallis | `scipy.stats.kruskal` |
| Friedman | Rank within blocks | `friedman.test` | Related samples tests | Friedman | `scipy.stats.friedmanchisquare` |
| J–T, Dunn, Conover, Nemenyi, Quade | Manual/limited | Specialist packages with recorded versions | Partial/extension-dependent | Partial (not interchangeable) | Specialist implementation, independently check |
| ART | Not native; transformed-ranks worksheet not full pipeline | `ARTool` | No native one-click; validated syntax only for carefully specified design | No native ART | Must implement and validate alignment+model |
| SRH | Manual approximation | Specialist package or explicit formula | No standard one-click | No native | Explicit model/rank formulation; design check |
| Rank ANCOVA | Partial worksheet | Custom documented method / robust models | Custom syntax / models | Data display and second-stage only | Custom modeling with inference validation |

**Not executed in this supplement:** commercial packages (Excel, IBM SPSS, Prism), or new live R/Python repository test runs. The paths in the older module guides are instructions, not new execution evidence.

## 8. Sources / verified authoritative reference URLs
- R stats Wilcoxon: https://stat.ethz.ch/R-manual/R-devel/library/stats/html/wilcox.test.html
- R stats Kruskal: https://stat.ethz.ch/R-manual/R-devel/library/stats/html/kruskal.test.html
- R stats Friedman: https://stat.ethz.ch/R-manual/R-devel/library/stats/html/friedman.test.html
- SciPy Wilcoxon: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.wilcoxon.html
- SciPy Mann–Whitney: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.mannwhitneyu.html
- SciPy KS: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ks_2samp.html
- ARTool documentation: https://depts.washington.edu/acelab/proj/art/
- GraphPad statistical guides: https://www.graphpad.com/guides/prism/latest/statistics/
- Original phase references/video indexes: see each module `references.md` and `references/software-videos.json`. Their title / availability / full playback are **not independently certified in this revision**.

## 9. Two calculation checkpoints (independent simple arithmetic)
- Sign example: `(1+8+28+56)/256=93/256=0.36328125`; doubled two-sided = `0.7265625`.
- Mann–Whitney example `X=(2,4,8)`, `Y=(1,3,7)`: wins = 1+2+3 = 6, `U_X=6`, relative effect `6/9`, rank-biserial `1/3`. These are hand arithmetic cross-checks, **not a substitute for execution of the full software exercise bank**.
