#!/usr/bin/env python3
"""M71 count mapping: exact Poisson intervals, empirical Bayes and sensitivity."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import chi2, gamma
from scipy.special import gammaln
from scipy.optimize import minimize
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/"M71-disease-mapping-spatial-clusters/data"
d=pd.read_csv(P/"M71_grid16_synthetic.csv",usecols=["area_id","grid_row","grid_col","observed","expected"]).sort_values("area_id")
o=d.observed.to_numpy(); e=d.expected.to_numpy()
assert np.all(e>0) and np.all(o>=0)
sir=o/e
lo=np.zeros(len(o)); pos=o>0
lo[pos]=chi2.ppf(.025,2*o[pos])/2/e[pos]
hi=chi2.ppf(.975,2*(o+1))/2/e
# Gamma-Poisson empirical-Bayes marginal likelihood, shape/rate log parameterized.
def nll(par):
    a,b=np.exp(par)
    ll=gammaln(o+a)-gammaln(a)-gammaln(o+1)+a*np.log(b/(b+e))+o*np.log(e/(b+e))
    return -ll.sum()
fits=[minimize(nll,np.log(s),method="L-BFGS-B",bounds=[(-6,10),(-6,10)]) for s in [(1,1),(5,5),(100,100)]]
fit=min(fits,key=lambda x:x.fun)
a,b=np.exp(fit.x)
eb=(o+a)/(e+b)
# Hyperparameters fixed after fitting; conditional intervals, not full Bayesian uncertainty.
elo=gamma.ppf(.025,a+o,scale=1/(b+e))
ehi=gamma.ppf(.975,a+o,scale=1/(b+e))
assert np.all(lo<=sir) and np.all(sir<=hi)
assert np.all((eb>=np.minimum(sir,a/b)-1e-10)&(eb<=np.maximum(sir,a/b)+1e-10))
# Compare Poisson homogeneous limit with fitted EB likelihood.
r=o.sum()/e.sum()
poisson_nll=-np.sum(o*np.log(e*r)-e*r-gammaln(o+1))
print(f"pooled SIR={r:.6f}; EB optimizer success={fit.success}; shape={a:.6f}; rate={b:.6f}; marginal nll={fit.fun:.6f}; homogeneous nll={poisson_nll:.6f}")
print(f"raw interval excludes one={int(((lo>1)|(hi<1)).sum())}; EB conditional interval excludes one={int(((elo>1)|(ehi<1)).sum())}")
n=len(d); xy=d[["grid_row","grid_col"]].to_numpy()
delta=abs(xy[:,None,:]-xy[None,:,:])
rook=(delta.sum(2)==1).astype(float); queen=(delta.max(2)==1).astype(float)
assert rook.sum()==48 and queen.sum()==84
rng=np.random.default_rng(20261230)
# Common permutations for all weight and outcome contrasts, exploratory.
perms=np.stack([rng.permutation(n) for _ in range(1999)])
def moran(x,W):
    z=x-x.mean()
    return (n/W.sum())*(z@W@z)/(z@z)
for name,A in [("rook",rook),("queen",queen)]:
    for style,W in [("binary",A),("row",A/A.sum(1,keepdims=True))]:
        for label,x in [("raw",sir),("EB",eb),("Pearson",(o-e*r)/np.sqrt(e*r))]:
            obs=moran(x,W)
            sim=np.array([moran(x[p],W) for p in perms])
            p=(1+np.sum(sim>=obs))/2000
            print(f"{name}/{style}/{label}: I={obs:.6f} upper-tail p={p:.4f}")
# Exact interval for O=12,E=8; zero cases with E=8.
print(f"O=12/E=8 exact 95% CI={chi2.ppf(.025,24)/16:.6f},{chi2.ppf(.975,26)/16:.6f}; O=0/E=8 upper={chi2.ppf(.975,2)/16:.6f}")
out=d.assign(sir=sir,lo95=lo,hi95=hi,eb=eb,eb_lo95_conditional=elo,eb_hi95_conditional=ehi)
if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    if args.output: out.to_csv(args.output,index=False,float_format="%.8g")
