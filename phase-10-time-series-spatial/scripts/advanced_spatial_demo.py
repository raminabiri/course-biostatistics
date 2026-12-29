#!/usr/bin/env python3
"""Teaching-only: Gaussian SAR ML, proper CAR conditional Gaussian smoothing,
and GWR local weighted least-squares on artificial 4x4 grid.
No true geography, patients, Bayesian full posterior or clinical prediction.
Run from any directory: python scripts/advanced_spatial_demo.py
Requires numpy, pandas, scipy.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar

ROOT=Path(__file__).resolve().parents[1]
d=pd.read_csv(ROOT/"M71-disease-mapping-spatial-clusters/data/M71_grid16_synthetic.csv")
e=pd.read_csv(ROOT/"M71-disease-mapping-spatial-clusters/data/M71_M72_rook_undirected_edges.csv")
ids=d.area_id.tolist(); mapping={v:i for i,v in enumerate(ids)}
n=len(ids)
B=np.zeros((n,n))
for a,b in zip(e.from_area,e.to_area):
    i,j=mapping[a],mapping[b];B[i,j]=B[j,i]=1
assert np.array_equal(B,B.T) and np.all(np.diag(B)==0)
W=B/B.sum(axis=1,keepdims=True)
coords=d[["grid_row","grid_col"]].to_numpy(dtype=float)
y=np.log((d.observed.to_numpy()+.5)/(d.expected.to_numpy()+.5))
X=np.column_stack([np.ones(n),coords[:,0],coords[:,1]])

def moran(v):
    z=v-v.mean()
    return float((n/B.sum())*(z@B@z)/(z@z))

def concentrated_nll(rho):
    A=np.eye(n)-rho*W
    ay=A@y
    beta=np.linalg.lstsq(X,ay,rcond=None)[0]
    eps=ay-X@beta
    sigma2=float(eps@eps/n)
    sign,logdet=np.linalg.slogdet(A)
    if sign<=0 or sigma2<=0: return 1e100
    return n/2*np.log(sigma2)-logdet

opt=minimize_scalar(concentrated_nll,bounds=(-.89,.89),
    method="bounded",options={"xatol":1e-10})
rho=float(opt.x)
A=np.eye(n)-rho*W
beta_sar=np.linalg.lstsq(X,A@y,rcond=None)[0]
res_sar=A@y-X@beta_sar
beta_ols=np.linalg.lstsq(X,y,rcond=None)[0]
res_ols=y-X@beta_ols
S=np.linalg.inv(A)
impacts={}
for name,beta in zip(["intercept","grid_row","grid_col"],beta_sar):
    direct=float(beta*np.trace(S)/n)
    total=float(beta*np.sum(S)/n)
    impacts[name]={"direct":direct,"indirect":total-direct,"total":total}
print("Gaussian SAR ML rho:",rho)
print("SAR beta:",beta_sar)
print("Moran OLS/SAR residuals:",moran(res_ols),moran(res_sar))
print("SAR impacts:",impacts)
assert opt.success and np.isfinite(rho)

# Proper CAR precision: Q = tau*(D-alpha*B); alpha=.75, tau=3.
# Posterior conditional on OLS coefficients and FIXED variance: not full Bayes.
alpha=.75;tau=3.;sigma2=.1
Q=tau*(np.diag(B.sum(axis=1))-alpha*B)
assert np.min(np.linalg.eigvalsh(Q))>0
precision=Q+np.eye(n)/sigma2
car_mean=np.linalg.solve(precision,res_ols/sigma2)
car_sd=np.sqrt(np.diag(np.linalg.inv(precision)))
print("Proper CAR precision smallest eigenvalue:",np.min(np.linalg.eigvalsh(Q)))
print("CAR conditional random effects:",car_mean)
print("CAR conditional SDs:",car_sd)

# Fixed-bandwidth Gaussian kernel GWR (no inference, n=16).
bandwidth=1.5
local=[]
condition=[]
for point in coords:
    dist2=np.sum((coords-point)**2,axis=1)
    weights=np.exp(-dist2/(2*bandwidth**2))
    XtWX=X.T@(X*weights[:,None])
    local.append(np.linalg.solve(XtWX,X.T@(weights*y)))
    condition.append(np.linalg.cond(XtWX))
local=np.array(local)
assert local.shape==(n,3) and np.isfinite(local).all()
print("GWR local row/col slopes ranges:",
      (local[:,1].min(),local[:,1].max()),
      (local[:,2].min(),local[:,2].max()))
print("Largest local condition number:",max(condition))
print("LIMITATIONS: synthetic n=16, CAR conditional/known parameters, fixed GWR bandwidth,")
print("not a real-data disease-spread or validated outbreak model.")
