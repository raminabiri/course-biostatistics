#!/usr/bin/env python3
"""Poisson BYM2 MCMC teaching implementation (not INLA).
4 independent chains; non-centered scaled ICAR + iid, sigma/phi sampled.
Elliptical slice for standard-normal latents; random-walk MH for hyperparameters.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.special import expit
from scipy.stats import rankdata, norm
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/"M71-disease-mapping-spatial-clusters/data/M71_grid16_synthetic.csv"
d=pd.read_csv(P,usecols=["area_id","grid_row","grid_col","expected","observed"]).sort_values("area_id")
y=d.observed.to_numpy(); E=d.expected.to_numpy(); n=len(y)
xy=d[["grid_row","grid_col"]].to_numpy()
B=(np.abs(xy[:,None,:]-xy[None,:,:]).sum(2)==1).astype(float)
Q=np.diag(B.sum(1))-B
lam,U=np.linalg.eigh(Q); keep=lam>1e-8
assert keep.sum()==n-1
C=(U[:,keep]/lam[keep])@U[:,keep].T
g=np.exp(np.log(np.diag(C)).mean())
L=U[:,keep]/np.sqrt(lam[keep]*g)
assert np.allclose(L.sum(0),0) and np.isclose(np.exp(np.log(np.diag(L@L.T)).mean()),1)
# beta ~ N(0,1.5^2); sigma ~ HalfNormal(.5); phi ~ Uniform(0,1).
# q=log(sigma); a=logit(phi) with Jacobian terms.
def risk(z,q,a):
    phi=expit(a); sigma=np.exp(q)
    return 1.5*z[0]+sigma*(np.sqrt(1-phi)*z[1:1+n]+np.sqrt(phi)*(L@z[1+n:]))
def ll(z,q,a):
    v=risk(z,q,a)
    if np.max(v)>50: return -np.inf
    return float(y@v-E@np.exp(v))
def hprior(q,a):
    if q>5: return -np.inf
    return -.5*(np.exp(q)/.5)**2+q-np.logaddexp(0,-a)-np.logaddexp(0,a)
def chain(seed):
    rng=np.random.default_rng(seed)
    z=rng.normal(size=2*n); q=np.log(.2); a=rng.normal()
    l=ll(z,q,a); rows=[]; acc=0
    warm=5000; draws=20000
    for k in range(warm+draws):
        v=rng.normal(size=len(z)); target=l+np.log(rng.uniform())
        th=rng.uniform(0,2*np.pi); low=th-2*np.pi; high=th
        for j in range(500):
            zz=z*np.cos(th)+v*np.sin(th); nl=ll(zz,q,a)
            if nl>=target: z=zz;l=nl;break
            if th<0: low=th
            else: high=th
            th=rng.uniform(low,high)
        else: raise RuntimeError("ellipse bracket exhausted")
        qq=q+rng.normal(0,.7); aa=a+rng.normal(0,1.2)
        nl=ll(z,qq,aa)
        if np.log(rng.uniform())<nl-l+hprior(qq,aa)-hprior(q,a):
            q,a,l=qq,aa,nl
            if k>=warm: acc+=1
        if k>=warm:
            rr=np.exp(risk(z,q,a))
            rows.append(np.r_[1.5*z[0],np.exp(q),expit(a),rr])
    return np.array(rows),acc/draws
runs=[chain(s) for s in (731,829,947,1051)]
a=np.stack([r[0] for r in runs])
# split-Rhat (classical, unranked) + approximate autocorrelation ESS, not rank-normalized diagnostics.
m,N,p=a.shape
split=np.concatenate([a[:,:N//2],a[:,N//2:]],axis=0); M,N2,_=split.shape
W=split.var(1,ddof=1).mean(0); Bb=N2*split.mean(1).var(0,ddof=1)
varplus=(N2-1)/N2*W+Bb/N2
rh=np.sqrt(varplus/W)
def split_rhat(x):
    m,n=x.shape
    w=x.var(1,ddof=1).mean(); b=n*x.mean(1).var(ddof=1)
    return np.sqrt(((n-1)/n*w+b/n)/w)
def rank_rhat(x):
    def normal_scores(v):
        rank=rankdata(v.ravel(),method='average')
        return norm.ppf((rank-.375)/(len(rank)+.25)).reshape(v.shape)
    return max(split_rhat(normal_scores(x)),split_rhat(normal_scores(abs(x-np.median(x)))))
rrh=np.array([rank_rhat(split[:,:,i]) for i in range(p)])
def ess(x):
    m,n=x.shape
    z=x-x.mean(1,keepdims=True)
    fft=np.fft.rfft(z,n=2*n,axis=1)
    ac=np.fft.irfft(fft*fft.conj(),n=2*n,axis=1)[:,:n].mean(0)/(n-np.arange(n))
    ac=ac/ac[0]; pairs=[]
    for i in range(1,n-1,2):
        pair=ac[i]+ac[i+1]
        if pair<=0:break
        pairs.append(min(pair,pairs[-1]) if pairs else pair)
    return min(m*n,m*n/(1+2*sum(pairs)))
es=np.array([ess(a[:,:,i]) for i in range(p)])
flat=a.reshape(-1,p)
names=["beta","sigma","phi"]+d.area_id.tolist()
out=pd.DataFrame({"parameter":names,"mean":flat.mean(0),"q025":np.quantile(flat,.025,0),"median":np.median(flat,0),"q975":np.quantile(flat,.975,0),"split_rhat":rh,"rank_folded_rhat":rrh,"approx_ess":es})
print("MH acceptance", [round(r[1],3) for r in runs])
print(out.round(4).to_string(index=False))
# Posterior predictive discrepancy total cases; replicated counts drawn conditionally.
rng=np.random.default_rng(20261230)
rep=rng.poisson(E*flat[:,3:])
obs_total=y.sum(); totals=rep.sum(1)
print("Observed total",obs_total,"PPC total interval",np.quantile(totals,[.025,.975]),"P(rep>=obs)",np.mean(totals>=obs_total))
assert np.isfinite(a).all() and (flat[:,1]>0).all() and ((flat[:,2]>0)&(flat[:,2]<1)).all()
print("max classical split Rhat",rh.max(),"max rank/folded Rhat",rrh.max(),"minimum approximate ESS",es.min())
mu=E*flat[:,3:]
obs_dis=((y-mu)**2/mu).sum(1); rep_dis=((rep-mu)**2/mu).sum(1)
print("PPC Pearson discrepancy Bayesian tail fraction",np.mean(rep_dis>=obs_dis))
out.to_csv(ROOT/"M71-disease-mapping-spatial-clusters/data/bym2_posterior_summary.csv",index=False,float_format="%.8g")
