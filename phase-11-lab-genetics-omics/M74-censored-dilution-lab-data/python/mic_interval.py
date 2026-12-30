import csv, math
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import log_ndtr
from scipy.stats import chi2
root=Path(__file__).resolve().parents[1]
with open(root/"data/M74_MIC_trend.csv") as f: rows=list(csv.DictReader(f))
def logdiff(a,b):
    # log(exp(a)-exp(b)); a>b
    if b>=a: return -np.inf
    return a+np.log(-np.expm1(b-a))
def nll(p,trend=True):
    mu=p[0]; beta=p[1] if trend else 0
    sig=np.exp(p[-1])
    val=0.
    for r in rows:
        center=mu+beta*int(r["period"])
        l=float(r["lower"]); u=float(r["upper"]) if r["upper"] else np.inf
        lo=(math.log2(l)-center)/sig if l>0 else -np.inf
        hi=(math.log2(u)-center)/sig
        if r["kind"]=="left": logp=log_ndtr(hi)
        elif r["kind"]=="right": logp=log_ndtr(-lo)
        elif lo>0: logp=logdiff(log_ndtr(-lo),log_ndtr(-hi))
        else: logp=logdiff(log_ndtr(hi),log_ndtr(lo))
        if not np.isfinite(logp): return 1e100
        val-=logp
    return val
fit=minimize(nll,[1,2,0],method="L-BFGS-B",bounds=[(-20,20),(-20,20),(-5,5)])
null=minimize(lambda p:nll(p,False),[2,0],method="L-BFGS-B",bounds=[(-20,20),(-5,5)])
assert fit.success and null.success,(fit.message,null.message)
mu,beta,ls=fit.x
lr=max(0,2*(null.fun-fit.fun))
print("mu,beta,sigma",mu,beta,np.exp(ls))
print("median0,median1,ratio",2**mu,2**(mu+beta),2**beta)
print("nll_full,null,LR,p",fit.fun,null.fun,lr,chi2.sf(lr,1))
assert beta>0 and fit.fun<null.fun
