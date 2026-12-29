# M51 | Research extension: multinomial and cumulative-link logistic

**Status:** Supplement to L1–L2.

For outcome categories 0,1,2 without assumed order, log[P(Y=j|x)/P(Y=0|x)] = αj+xβj for j=1,2. Convert scores (1,expη1,expη2) to probabilities by dividing each by their sum. In the repo counts A=(20,16,14) and B=(10,20,20), the B/A category-1-vs-0 ratio is (20/10)/(16/20)=2.5 and category-2-vs-0 ratio is (20/10)/(14/20)=20/7≈2.857. These compare relative category probabilities; neither should be called a general RR of success.

For ordered outcomes, a common proportional-odds form is logit P(Y≤j|x)=θj−xβ. Thus exp(β) represents odds of being **above** a cutpoint in this sign convention; software conventions can invert signs. Thresholds must be ordered. The proportional-odds restriction applies β across thresholds; examine with suitable diagnostics and compare with partial proportional odds/multinomial if violated.

**Worked checks:** A probability vector =(.4,.32,.28). Scores (1,3,2) normalize to (1/6,1/2,1/3). If cumulative probabilities P(Y≤0)=.2 and P(Y≤1)=.7, category probabilities are (.2,.5,.3).

**Software:** Excel workbook can normalize weights but not fit general ordinal/multinomial likelihood natively. R nnet::multinom, ordinal::clm or MASS::polr. SPSS Multinomial and Ordinal Regression via Regression menu, validating reference category and link direction. Prism does not provide these general multivariate GLMs. Python statsmodels MNLogit and OrderedModel, noting OrderedModel parameterization and absence of an explicit ordinary intercept.

**Review:** Identify nominal versus ordinal scientific meaning and category counts; never collapse categories just to achieve a preferred p-value.