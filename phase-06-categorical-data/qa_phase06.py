#!/usr/bin/env python3
"""Independent numeric regression checks for Phase 06 teaching examples.

Run: python phase-06-categorical-data/qa_phase06.py
Requires: Python, scipy, statsmodels, numpy.
This script validates only named aggregate teaching examples; it does not
validate the full repository, proprietary GUI software, or all exercise banks.
"""
import math
import numpy as np
from scipy.stats import binomtest, norm, chi2, chi2_contingency, fisher_exact, barnard_exact
from statsmodels.stats.contingency_tables import Table2x2, StratifiedTable, mcnemar
from statsmodels.stats.proportion import confint_proportions_2indep
from importlib.metadata import version

def near(name, result, expected, tolerance=1e-8):
    result=float(result)
    if not math.isclose(result,expected,rel_tol=tolerance,abs_tol=tolerance):
        raise AssertionError(f"{name}: got {result}; expected {expected}")
    print(f"PASS {name}: {result:.10g}")

print("scipy",version("scipy"),"statsmodels",version("statsmodels"))

# M34: one proportion, reference p=.5; GOF with fixed proportions.
near("M34 exact two-sided",binomtest(60,100,.5).pvalue,.05688793364098089)
z=(.6-.5)/math.sqrt(.5*.5/100)
near("M34 z",z,2.)
gof_obs=np.array([65,25,10]); gof_exp=np.array([50,30,20])
near("M34 GOF Pearson",np.sum((gof_obs-gof_exp)**2/gof_exp),10.333333333333334)
near("M34 GOF p",chi2.sf(10.333333333333334,2),math.exp(-10.333333333333334/2))

# M35: independent 2x2 with A/B rows, event/non-event columns.
t35=np.array([[30,20],[20,30]])
near("M35 Pearson",chi2_contingency(t35,correction=False).statistic,4.)
near("M35 Fisher",fisher_exact(t35).pvalue,.0713424034882103)
near("M35 Barnard SciPy default",barnard_exact(t35).pvalue,.05688809477083547,tolerance=1e-6)

# M36: equal group sizes, scored 0,1,2.
n=np.array([40,40,40]); x=np.array([10,16,24]); w=np.array([0.,1.,2.])
p=x.sum()/n.sum(); wbar=np.dot(n,w)/n.sum()
zt=np.dot(w,x-n*p)/math.sqrt(p*(1-p)*np.dot(n,(w-wbar)**2))
near("M36 Cochran-Armitage z",zt,14/math.sqrt((50/120)*(70/120)*80))
gamma=(2356-876)/(2356+876)
near("M36 Goodman-Kruskal gamma",gamma,1480/3232)

# M37: paired outcomes; only discordant cells determine exact McNemar.
m37=np.array([[44,9],[6,21]])
near("M37 exact McNemar p",mcnemar(m37,exact=True).pvalue,.60723876953125)
near("M37 McNemar Pearson",mcnemar(m37,exact=False,correction=False).statistic,.6)

# M38: stratified easy/hard, do not aggregate for MH estimates.
easy=np.array([[90,10],[19,1]])
hard=np.array([[8,12],[45,55]])
s=StratifiedTable(np.stack([easy,hard],axis=2))
near("M38 pooled MH OR",s.oddsratio_pooled,.7260273972602739)
near("M38 CMH chi-square",s.test_null_odds(correction=False).statistic,.5010526315789449)
near("M38 Breslow-Day chi-square",s.test_equal_odds(adjust=False).statistic,.21248031463909306)
near("M38 aggregate risk A",(90+8)/(100+20),98/120)
near("M38 aggregate risk B",(19+45)/(20+100),64/120)

# M39: binary trial outcome (risk A versus B).
risk=np.array([[20,80],[30,70]])
ct=Table2x2(risk)
near("M39 RR",ct.riskratio,2/3)
near("M39 OR",ct.oddsratio,7/12)
near("M39 RD",20/100-30/100,-.1)
near("M39 NNT",1/(.3-.2),10)
near("M39 Pearson p",chi2_contingency(risk,correction=False).pvalue,.10247043485974942)
near("M39 Fisher p",fisher_exact(risk).pvalue,.14120674630517252)
rdci=confint_proportions_2indep(20,100,30,100,method="newcomb",compare="diff")
near("M39 Newcombe RD CI lower",rdci[0],-.21673435401778593)
near("M39 Newcombe RD CI upper",rdci[1],.020249362153013428)
near("M39 direct std A",.6*.05+.4*.25,.13)
near("M39 direct std B",.6*.04+.4*.20,.104)

print("All aggregate teaching-example checks passed.")
