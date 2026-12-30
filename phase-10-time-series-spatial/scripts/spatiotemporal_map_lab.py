#!/usr/bin/env python3
"""Poisson spatiotemporal latent Gaussian conditional-mode teaching model.
Proper CAR spatial precision, AR(1) temporal precision (separable), fixed
hyperparameters. MAP, not full Bayesian posterior. No labels during scoring.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import gammaln
from scipy.stats import poisson

ROOT=Path(__file__).resolve().parents[1]
P=ROOT/"M72-spatial-regression-spatiotemporal/data/M72_area_month_panel_synthetic.csv"
d=pd.read_csv(P,usecols=["area_id","month","cases","expected","grid_row","grid_col"])
ids=sorted(d.area_id.unique())
count=d.pivot(index="month",columns="area_id",values="cases").loc[:,ids].to_numpy()
E=d.pivot(index="month",columns="area_id",values="expected").loc[:,ids].to_numpy()
xy=d[d.month==1].set_index("area_id").loc[ids,["grid_row","grid_col"]].to_numpy()
B=(np.abs(xy[:,None,:]-xy[None,:,:]).sum(axis=2)==1).astype(float)
n=len(ids)
# Fixed before seeing the target data; investigate sensitivity in nested historical CV.
alpha=.7; rho=.6; tau=2.
Qspace=tau*(np.diag(B.sum(axis=1))-alpha*B)
assert np.linalg.eigvalsh(Qspace).min()>0
def fit_mode(y,e):
    t,n=y.shape
    # Cov[U_t,U_s] = rho^|t-s| Qspace^-1, stationary AR1.
    T=rho**np.abs(np.subtract.outer(np.arange(t),np.arange(t)))
    Q=np.kron(np.linalg.inv(T),Qspace)
    yy=y.ravel(); loge=np.log(e.ravel())
    # beta ~ N(0, 10²) weak proper prior; u ~ N(0,Q^-1).
    def objective(p):
        beta=p[0]; u=p[1:]
        eta=loge+beta+u
        mu=np.exp(eta)
        value=np.sum(mu-yy*eta)+.5*u@Q@u+.5*beta**2/100
        delta=mu-yy
        grad=np.r_[delta.sum()+beta/100,delta+Q@u]
        return value,grad
    init=np.zeros(t*n+1)
    res=minimize(objective,init,jac=True,method="L-BFGS-B",options={"ftol":1e-12,"gtol":1e-6,"maxiter":500})
    assert res.success,res.message
    assert np.max(np.abs(objective(res.x)[1]))<.005
    return res.x[0],res.x[1:].reshape(t,n)
# One-step forecasts on months 13..36. Only currently available past cases enter.
# Use rolling 12 months; fixed window chosen a priori, no optimization on truth.
scores=[]
for t in range(12,36):
    y=count[t-12:t]; e=E[t-12:t]
    beta,u=fit_mode(y,e)
    # Conditional mode plug-in prediction, ignores posterior & innovation uncertainty.
    # E[exp(u_future)] != exp(E[u_future]); not calibrated full predictive mean.
    mu=E[t]*np.exp(beta+rho*u[-1])
    static=E[t]*(count[:12].sum(0)+5)/(E[:12].sum(0)+5)
    tail=poisson.sf(count[t]-1,mu)
    for i,a in enumerate(ids):
        scores.append((t+1,a,count[t,i],mu[i],static[i],tail[i],tail[i]<=.05/n))
out=pd.DataFrame(scores,columns=["month","area_id","cases","map_plugin","static_plugin","map_tail","map_alert"])
assert len(out)==384 and np.isfinite(out.map_plugin).all()
def poisson_nll(y,m):
    return float(np.mean(m-y*np.log(m)+gammaln(y+1)))
print("All 24 rolling MAP optimizations converged; stationarity and precision checked")
for mode in ("map_plugin","static_plugin"):
    print(f"{mode}: initial test block 13-18 nll={poisson_nll(out.loc[out.month<=18,'cases'],out.loc[out.month<=18,mode]):.6f}; all test nll={poisson_nll(out.cases,out[mode]):.6f}")
# Post-score retrospective evaluation; forecast adaptation after onset can mask sustained outbreak.
truth=pd.read_csv(P,usecols=["area_id","month","truth_outbreak"])
r=out.merge(truth,on=["area_id","month"],validate="one_to_one")
p=r.map_alert; a=r.truth_outbreak.astype(bool)
print(f"MAP plug-in alarms: TP={int((p&a).sum())} FP={int((p&~a).sum())} FN={int((~p&a).sum())} TN={int((~p&~a).sum())}")
print("WARNING: Poisson plug-in tails ignore latent predictive uncertainty; not calibrated p-values.")
