#!/usr/bin/env python3
"""Independent QA of synthetic Phase 10 data. Run at phase-10-time-series-spatial root.
Needs numpy pandas scipy statsmodels. Prints values for genuine numerical verification.
No proprietary applications or R are invoked.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.special import gammaln
from scipy.optimize import minimize
import statsmodels.api as sm
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.tsa.statespace.sarimax import SARIMAX

BASE=Path(__file__).resolve().parents[1]
print("Versions:",np.__version__,pd.__version__,sm.__version__)
a=pd.read_csv(BASE/"M70-time-series/data/M70_monthly72_synthetic.csv")
assert len(a)==72 and a.month.tolist()==list(range(1,73))
assert a.month[a.post==1].min()==37 and a.since.iloc[36]==0
t=a.month.to_numpy()
X=sm.add_constant(pd.DataFrame({"month":t,"post":a.post,"since":a.since,
            "sin12":np.sin(2*np.pi*t/12),"cos12":np.cos(2*np.pi*t/12)}))
fit=sm.OLS(a.cases,X).fit(cov_type="HAC",cov_kwds={"maxlags":3})
delta=float(fit.params.post+3*fit.params.since)
v=np.array([0,0,1,3,0,0],float)
se=float(np.sqrt(v@fit.cov_params().to_numpy()@v))
print("M70 HAC level,slope,delta3,SE3:",fit.params.post,fit.params.since,delta,se)
assert np.isfinite(se) and se>0
ar=SARIMAX(a.cases,order=(1,0,0),
            exog=X[["month","post","since","sin12","cos12"]],
            trend="c",enforce_stationarity=False,enforce_invertibility=False).fit(disp=False,maxiter=300)
print("M70 SARIMAX converged/AIC:",ar.mle_retvals.get("converged"),ar.aic)
print("M70 LjungBox p lag12:",acorr_ljungbox(ar.resid,lags=[12],return_df=True)["lb_pvalue"].iloc[0])

d=pd.read_csv(BASE/"M71-disease-mapping-spatial-clusters/data/M71_grid16_synthetic.csv")
edges=pd.read_csv(BASE/"M71-disease-mapping-spatial-clusters/data/M71_M72_rook_undirected_edges.csv")
assert len(d)==16 and d.area_id.is_unique and (d.expected>0).all()
ids=d.area_id.tolist(); index={x:i for i,x in enumerate(ids)}
W=np.zeros((16,16))
for e in edges.itertuples(index=False):
    i,j=index[e.from_area],index[e.to_area]
    W[i,j]=W[j,i]=1
assert len(edges)==24 and int(W.sum())==48 and np.all(W==W.T)
sir=(d.observed/d.expected).to_numpy(); z=sir-sir.mean()
I=(len(sir)/W.sum())*(z@W@z)/(z@z)
rng=np.random.default_rng(20261229); sims=[]
for k in range(1999):
    zp=rng.permutation(z)
    sims.append((len(sir)/W.sum())*(zp@W@zp)/(zp@zp))
p=(1+sum(s>=I for s in sims))/(1+len(sims))
print("M71 Moran I/one-sided permutation p:",I,p)
o=d.observed.to_numpy(); E=d.expected.to_numpy()
def nll(logpars):
    shape,rate=np.exp(logpars)
    return -float(np.sum(gammaln(o+shape)-gammaln(shape)-gammaln(o+1)+
            shape*np.log(rate/(rate+E))+o*np.log(E/(rate+E))))
opt=minimize(nll,np.log([5.,5.]),method="L-BFGS-B",bounds=[(-6,8),(-6,8)])
shape,rate=np.exp(opt.x)
print("M71 empirical Bayes converged, shape, rate:",opt.success,shape,rate)
assert opt.success and np.isfinite(I)

pnl=pd.read_csv(BASE/"M72-spatial-regression-spatiotemporal/data/M72_area_month_panel_synthetic.csv")
assert len(pnl)==576 and len(pnl.drop_duplicates(["area_id","month"]))==576
assert int(pnl.truth_outbreak.sum())==24 and (pnl.expected>0).all()
pnl["sin12"]=np.sin(2*np.pi*pnl.month/12)
pnl["cos12"]=np.cos(2*np.pi*pnl.month/12)
import patsy
X=patsy.dmatrix("1 + C(area_id) + sin12 + cos12 + truth_outbreak",pnl,return_type="dataframe")
m=sm.GLM(pnl.cases,X,family=sm.families.Poisson(),offset=np.log(pnl.expected)).fit()
rr=float(np.exp(m.params["truth_outbreak"]))
ci=np.exp(m.conf_int().loc["truth_outbreak"]).to_numpy()
print("M72 Oracle RR and Wald CI:",rr,ci)
assert rr>1 and np.isfinite(rr)
print("QA PASS (synthetic data only; oracle feature is not suitable for prospective alerts)")
