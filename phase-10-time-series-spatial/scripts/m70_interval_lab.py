#!/usr/bin/env python3
"""Prequential interval evaluation, M70 synthetic time series.
Historical absolute error quantile, not a conformal guarantee for dependent data.
Gamma-Poisson seasonal benchmark, conditional on known exposure.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import nbinom
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/"M70-time-series/data/M70_monthly72_synthetic.csv"
d=pd.read_csv(P,usecols=["month","cases","population"])
y=d.cases.to_numpy(); E=d.population.to_numpy()/10000
assert np.array_equal(d.month,np.arange(1,73)) and np.all(E>0)
alpha=.1
def pred(a):
    naive=a[-12]
    dx=np.diff(a)
    A=np.column_stack([np.ones(len(dx)-1),dx[:-1]])
    c,phi=np.linalg.lstsq(A,dx[1:],rcond=None)[0]
    return np.array([naive,a[-1]+c+phi*dx[-1]])
def quantile(err):
    k=int(np.ceil((len(err)+1)*(1-alpha)))
    if k>len(err):return np.inf
    return np.sort(err,axis=0)[k-1]
# Calibration errors use only preceding counts. Origin j means first j counts available.
hist=np.array([abs(y[j]-pred(y[:j])) for j in range(18,36)])
initial=hist.copy()
rows=[]
for j in range(36,72):
    p=pred(y[:j])
    for name,q in [("fixed_calibration",quantile(initial)),("rolling24",quantile(hist[-24:]))]:
        for i,key in enumerate(["seasonal_naive","arima110_cls"]):
            l=max(0,np.floor(p[i]-q[i])); u=max(l,np.ceil(p[i]+q[i]))
            rows.append([j+1,key+"_"+name,y[j],p[i],l,u])
    # Seasonal Gamma-Poisson: match calendar month; fixed weak prior, rate per 10k.
    m=np.arange(j)%12==j%12
    shape=1+y[:j][m].sum(); rate=.05+E[:j][m].sum()
    prob=rate/(rate+E[j]); l,u=nbinom.ppf([alpha/2,1-alpha/2],shape,prob)
    rows.append([j+1,"seasonal_gamma_poisson",y[j],E[j]*shape/rate,l,u])
    # Update AFTER forecasting / scoring; no data from the future.
    hist=np.vstack([hist,abs(y[j]-p)])
out=pd.DataFrame(rows,columns=["month","method","observed","prediction","lo90","hi90"])
assert len(out)==180 and np.isfinite(out.select_dtypes("number")).all().all()
y=out.observed; l=out.lo90; u=out.hi90
out["covered"]=(y>=l)&(y<=u)
out["width"]=u-l
out["interval_score"]=u-l+2/alpha*(np.maximum(l-y,0)+np.maximum(y-u,0))
for name,g in out.groupby("method"):
    print(name,"coverage",g.covered.mean(),"width",g.width.mean(),"interval score",g.interval_score.mean())
out.to_csv(ROOT/"M70-time-series/data/forecast_interval_evaluation.csv",index=False,float_format="%.8g")
