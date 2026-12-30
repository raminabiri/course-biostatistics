#!/usr/bin/env python3
"""Phase 10 advanced lab; synthetic data only. Run from any directory.
Dependencies: numpy, pandas, scipy. No truth columns used in fitting or scoring.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar
from scipy.stats import poisson

ROOT = Path(__file__).resolve().parents[1]
M71 = ROOT / "M71-disease-mapping-spatial-clusters/data"
M72 = ROOT / "M72-spatial-regression-spatiotemporal/data"
d = pd.read_csv(M71 / "M71_grid16_synthetic.csv", usecols=["area_id","grid_row","grid_col","expected","observed"]).sort_values("area_id")
edges = pd.read_csv(M71 / "M71_M72_rook_undirected_edges.csv")
ids = d.area_id.tolist()
n = len(ids)
idx = {a:i for i,a in enumerate(ids)}
B = np.zeros((n,n))
for a,b in zip(edges.from_area,edges.to_area):
    B[idx[a],idx[b]] = B[idx[b],idx[a]] = 1
D = np.diag(B.sum(axis=1))
W = np.linalg.solve(D,B)
I = np.eye(n)
coords = d[["grid_row","grid_col"]].to_numpy(float)
X = np.column_stack((np.ones(n),coords))
y = np.log((d.observed.to_numpy()+.5)/(d.expected.to_numpy()+.5))
assert np.allclose(B,B.T) and np.allclose(W.sum(axis=1),1)
assert np.all(np.diag(B)==0) and B.sum()==48
def moran(v):
    z=v-v.mean()
    return n/B.sum()*(z@B@z)/(z@z)

def spatial_ml(kind):
    # SAR: A y = X beta + eps; SEM: A(y-X beta)=eps.
    def profile(r, full=False):
        A=I-r*W
        x=X if kind=="SAR" else A@X
        ay=A@y
        beta=np.linalg.lstsq(x,ay,rcond=None)[0]
        eps=ay-x@beta
        var=eps@eps/n
        sign,ld=np.linalg.slogdet(A)
        if sign<=0 or var<=0: return np.inf
        nll=.5*n*(np.log(2*np.pi*var)+1)-ld
        return (nll,beta,eps,A) if full else nll
    fit=minimize_scalar(profile,bounds=(-.98,.98),method="bounded")
    assert fit.success
    nll,beta,eps,A=profile(fit.x,True)
    # AIC counts 3 regression coefficients, variance, spatial parameter.
    return fit.x,beta,eps,A,2*nll+2*(X.shape[1]+2)

ols=np.linalg.lstsq(X,y,rcond=None)[0]
print(f"OLS residual Moran={moran(y-X@ols):.6f}")
for kind in ("SAR","SEM"):
    r,b,e,A,aic=spatial_ml(kind)
    print(f"{kind}: spatial={r:.6f}, AIC={aic:.6f}, innovation Moran={moran(e):.6f}")
    if kind=="SAR":
        impact=np.linalg.solve(A,I)*b[1]
        direct=np.trace(impact)/n
        total=impact.sum()/n
        print(f"SAR row-covariate impacts: direct={direct:.6f}, indirect={total-direct:.6f}, total={total:.6f}")
        assert np.isclose(total,b[1]/(1-r))

# Proper CAR precision and conditional Gaussian posterior:
Q=D-.7*B
assert np.linalg.eigvalsh(Q).min()>0
# Toy measurement variance fixed to 0.1, tau=2; not a fitted Poisson CAR.
u=np.linalg.solve(10*I+2*Q,10*(y-X@ols))
assert np.allclose((10*I+2*Q)@u,10*(y-X@ols))
print(f"Proper CAR conditional posterior mean range={u.min():.6f},{u.max():.6f}")

# ICAR generalized inverse and BYM2 scaling, sum-zero on this connected graph.
L=D-B
assert np.linalg.matrix_rank(L)==n-1
C=np.linalg.pinv(L,hermitian=True)
scale=np.exp(np.log(np.diag(C)).mean())
Cstar=C/scale
assert np.isclose(np.exp(np.log(np.diag(Cstar)).mean()),1)
assert np.allclose(Cstar@np.ones(n),0)
phi=.6; sigma=.4
V=sigma**2*((1-phi)*I+phi*Cstar)
assert np.linalg.eigvalsh(V).min()>0
print(f"ICAR scale={scale:.6f}; BYM2 prior covariance min eigenvalue={np.linalg.eigvalsh(V).min():.6f}")
# Prior covariance demonstration only, not posterior or estimated hyperparameters.

# GWR Gaussian-kernel weighted LS; LOO over candidate widths (exploratory).
dist=np.linalg.norm(coords[:,None,:]-coords[None,:,:],axis=2)
def local(i,h,exclude=False):
    w=np.exp(-dist[i]**2/(2*h*h))
    if exclude: w[i]=0
    xx=X*np.sqrt(w[:,None])
    assert np.linalg.matrix_rank(xx)==X.shape[1]
    return np.linalg.lstsq(xx,y*np.sqrt(w),rcond=None)[0]
hs=(.6,1.,1.5,2.,4.)
cv=[np.mean([(y[i]-X[i]@local(i,h,True))**2 for i in range(n)]) for h in hs]
h=hs[int(np.argmin(cv))]
coeff=np.stack([local(i,h) for i in range(n)])
print(f"GWR selected h={h}, LOO RMSE={np.sqrt(min(cv)):.6f}, local row slope range={coeff[:,1].min():.6f},{coeff[:,1].max():.6f}")
# LOO is not an independent spatial holdout; don't claim generalization.

# M71 local statistics / fixed graph, conditional permutation for local Moran.
rng=np.random.default_rng(20261230)
z=(y-y.mean())/y.std(ddof=0)
local_obs=z*(W@z)
p=[]
for i in range(n):
    other=np.delete(z,i)
    weights=np.delete(W[i],i)
    sim=np.array([z[i]*(weights@rng.permutation(other)) for _ in range(999)])
    # two-sided extreme absolute distance from null conditional mean.
    center=-z[i]**2/(n-1)
    p.append((1+np.sum(abs(sim-center)>=abs(local_obs[i]-center)))/1000)
p=np.array(p)
order=np.argsort(p)
q=np.empty(n)
q[order]=np.minimum(1,np.minimum.accumulate((p[order]*n/np.arange(1,n+1))[::-1])[::-1])
assert np.all((q>=p-1e-12)&(q<=1))
# Gi*: include self and binary rook weights. Standard normal approximation is descriptive.
G=B+I
s=y.std(ddof=0)
gi=(G@y-y.mean()*G.sum(1))/(s*np.sqrt((n*(G**2).sum(1)-G.sum(1)**2)/(n-1)))
print(f"Local Moran BH q<.05 count={(q<.05).sum()}, Gi* max z={gi.max():.6f}")

# Prospective surveillance: independent historical expected counts assumed known.
# Freeze area calibration on months 1-12, no truth labels read until all scores fixed.
path=M72/"M72_area_month_panel_synthetic.csv"
panel=pd.read_csv(path,usecols=["area_id","month","expected","cases"])
assert not panel.duplicated(["area_id","month"]).any()
cases=panel.pivot(index="month",columns="area_id",values="cases").loc[:,ids].to_numpy()
expected=panel.pivot(index="month",columns="area_id",values="expected").loc[:,ids].to_numpy()
assert cases.shape==(36,16) and np.all(expected>0)
# Fixed weak shrinkage to 1 (Gamma(5,5)), historical plug-in rate.
rr=(cases[:12].sum(0)+5)/(expected[:12].sum(0)+5)
mu=expected*rr
# Candidate zones: unique center+rook neighbors, singles, and 2x2 squares.
zones=[np.eye(n,dtype=int)[i] for i in range(n)]
zones += [v.astype(int) for v in B+I]
for r in range(3):
    for c in range(3):
        zones.append(((coords[:,0]>=r)&(coords[:,0]<=r+1)&(coords[:,1]>=c)&(coords[:,1]<=c+1)).astype(int))
Z=np.unique(np.array(zones),axis=0)
# Scan one-sided known-baseline LLR: O log(O/E) - O + E when O>E.
def llr(o,e):
    return np.where(o>e,o*np.log(np.maximum(o,1)/e)-o+e,0)
def scan(arr,means):
    # shape (...,k,n); trailing 1 to 3 months, never re-use training observations
    return np.concatenate([llr(arr[..., -k:,:].sum(-2)@Z.T,
                               means[-k:,:].sum(0)@Z.T) for k in range(1,means.shape[0]+1)],axis=-1)
results=[]
for t in range(12,36):
    start=max(12,t-2)
    obs=cases[start:t+1]; means=mu[start:t+1]
    score=scan(obs,means)
    best=int(np.argmax(score))
    # Parameter estimates fixed; null simulations include maximum over windows/zones.
    sims=rng.poisson(means,size=(1999,len(means),n))
    nullmax=scan(sims,means).max(axis=1)
    pglobal=(1+np.sum(nullmax>=score[best]))/2000
    # local single month Bonferroni across 16 areas, independent of scan.
    plocal=poisson.sf(cases[t]-1,mu[t])
    local_flag=plocal<=.05/n
    scan_flag=pglobal<=.05
    selected=Z[best%len(Z)].astype(bool) if scan_flag else np.zeros(n,bool)
    for i,a in enumerate(ids):
        results.append((t+1,a,cases[t,i],mu[t,i],plocal[i],bool(local_flag[i]),pglobal,bool(selected[i]),best//len(Z)+1))
out=pd.DataFrame(results,columns=["month","area_id","cases","baseline_mean","local_p","local_alert","scan_p","scan_alert","window_months"])
assert len(out)==384 and out.month.min()==13 and out.month.max()==36
assert not any("truth" in c for c in out.columns)
# Only now join injected truth for retrospective assessment, never for detection.
truth=pd.read_csv(path,usecols=["area_id","month","truth_outbreak"])
res=out.merge(truth,on=["area_id","month"],validate="one_to_one")
for flag in ("local_alert","scan_alert"):
    pred=res[flag].astype(bool); actual=res.truth_outbreak.astype(bool)
    tp=int((pred&actual).sum()); fp=int((pred&~actual).sum())
    fn=int((~pred&actual).sum()); tn=int((~pred&~actual).sum())
    hit=res.loc[pred&actual,"month"]
    onset=res.loc[actual,"month"].min()
    delay=int(hit.min()-onset) if len(hit) else None
    print(f"{flag}: TP={tp} FP={fp} FN={fn} TN={tn}; sensitivity={tp/(tp+fn):.6f}; FPR={fp/(fp+tn):.6f}; first true alert delay={delay}")
    assert tp+fp+fn+tn==len(res)
print(f"candidate zones={len(Z)}; test months={out.month.nunique()}; monthly scan alarms={out.groupby('month').scan_p.first().le(.05).sum()}")
# Optional write reproducible scores with no truth labels (not required for tests).
if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    if args.output: out.to_csv(args.output,index=False,float_format="%.8g")
