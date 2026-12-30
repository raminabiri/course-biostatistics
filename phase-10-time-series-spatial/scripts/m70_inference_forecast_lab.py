#!/usr/bin/env python3
"""M70 reproducible ITS and rolling forecasts with numpy/scipy (no statsmodels).
All data synthetic. Conditional ARIMA forecasts are not exact state-space MLE.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize, minimize_scalar
from scipy.stats import norm, chi2
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/"M70-time-series/data/M70_monthly72_synthetic.csv"
d=pd.read_csv(P,usecols=["month","post","since","cases","population"])
t=d.month.to_numpy(); y=d.cases.to_numpy(float); e=d.population.to_numpy()/10000
assert np.array_equal(t,np.arange(1,73)) and np.all(e>0)
X=np.column_stack([np.ones(len(t)),t,d.post,d.since,np.sin(2*np.pi*t/12),np.cos(2*np.pi*t/12)])
n,p=X.shape
b=np.linalg.lstsq(X,y,rcond=None)[0]; u=y-X@b
bread=np.linalg.inv(X.T@X)
V=bread*(u@u/(n-p))
# Newey-West Bartlett, lag=4, no small-sample correction.
S=X*u[:,None]; meat=S.T@S
for lag in range(1,5):
    cross=S[lag:].T@S[:-lag]
    meat+=(1-lag/5)*(cross+cross.T)
H=bread@meat@bread
def profile(r,full=False):
    xx=X.copy(); yy=y.copy()
    xx[1:]=X[1:]-r*X[:-1]; yy[1:]=y[1:]-r*y[:-1]
    xx[0]*=np.sqrt(1-r*r); yy[0]*=np.sqrt(1-r*r)
    beta=np.linalg.lstsq(xx,yy,rcond=None)[0]; res=yy-xx@beta
    v=res@res/n
    nll=n/2*(np.log(2*np.pi*v)+1)-.5*np.log(1-r*r)
    return (beta,v*np.linalg.inv(xx.T@xx),res) if full else nll
opt=minimize_scalar(profile,bounds=(-.98,.98),method="bounded")
assert opt.success
bgl,Vgl,rgl=profile(opt.x,True)
def contrasts(beta,C,label):
    for h in (0,6,12):
        c=np.array([0,0,1,h,0,0])
        val=c@beta; se=np.sqrt(c@C@c)
        print(f"{label} h={h}: {val:.6f} se={se:.6f} CI={val-1.96*se:.6f},{val+1.96*se:.6f}")
contrasts(b,V,"OLS");contrasts(b,H,"HAC4");contrasts(bgl,Vgl,"AR1_GLS_plugin")
print(f"rho={opt.x:.6f}")
# Poisson count model with known population offset; Hessian expected information.
def obj(beta):
    eta=np.log(e)+X@beta; mu=np.exp(eta)
    return float(np.sum(mu-y*eta)), X.T@(mu-y)
start=np.zeros(p);start[0]=np.log(y.sum()/e.sum())
fit=minimize(obj,start,jac=True,method="BFGS",options={"gtol":1e-5,"maxiter":500})
assert np.max(np.abs(obj(fit.x)[1]))<1e-3
mu=e*np.exp(X@fit.x); info=X.T@(X*mu[:,None]); cov=np.linalg.inv(info)
disp=np.sum((y-mu)**2/mu)/(n-p)
print(f"Poisson dispersion={disp:.6f}; first-month RR={np.exp(fit.x[2]):.6f}")
for h in (0,6,12):
    c=np.array([0,0,1,h,0,0]); est=c@fit.x;se=np.sqrt(c@cov@c)
    print(f"RR h={h}: {np.exp(est):.6f} CI={np.exp(est-1.96*se):.6f},{np.exp(est+1.96*se):.6f}")
# Rolling one-step forecasts, no use of post-origin counts.
def forecasts(a):
    naive=a[-1]; sn=a[-12]
    dx=np.diff(a)
    A=np.column_stack([np.ones(len(dx)-1),dx[:-1]])
    c,phi=np.linalg.lstsq(A,dx[1:],rcond=None)[0]
    arima=a[-1]+c+phi*dx[-1]
    z=a[12:]-a[:-12]
    c2,phi2=np.linalg.lstsq(np.column_stack([np.ones(len(z)-1),z[:-1]]),z[1:],rcond=None)[0]
    sar=a[-12]+c2+phi2*z[-1]
    return [naive,sn,arima,sar]
rows=[]
for j in range(36,72):
    pred=forecasts(y[:j])
    rows.append([j+1,y[j],*pred])
out=pd.DataFrame(rows,columns=["month","observed","naive","seasonal_naive","arima110_conditional","seasonal_difference_ar1"])
for c in out.columns[2:]:
    err=out[c]-out.observed
    print(f"{c}: RMSE={np.sqrt(np.mean(err**2)):.6f} MAE={np.mean(abs(err)):.6f}")
out.to_csv(ROOT/"M70-time-series/data/rolling_forecasts.csv",index=False,float_format="%.8g")
# Whitened residual Ljung-Box pedagogical approximation (not adjusted for GLS design).
r=rgl-rgl.mean(); rhos=np.array([r[k:]@r[:-k]/(r@r) for k in range(1,13)])
Q=n*(n+2)*np.sum(rhos**2/(n-np.arange(1,13)))
print(f"AR1 whitened residual Q12={Q:.6f}; nominal chi2 df11 p={chi2.sf(Q,11):.6f} (approximation)")
