#!/usr/bin/env python3
"""BYM2 sensitivity to half-normal scale prior (not INLA).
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
PRIOR_SCALE=.5
def hprior(q,a):
    if q>5: return -np.inf
    return -.5*(np.exp(q)/PRIOR_SCALE)**2+q-np.logaddexp(0,-a)-np.logaddexp(0,a)
def chain(seed):
    rng=np.random.default_rng(seed)
    z=rng.normal(size=2*n); q=np.log(.2); a=rng.normal()
    l=ll(z,q,a); rows=[]; acc=0
    warm=4000; draws=10000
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

def split_rhat(x):
    m,N=x.shape
    x=np.concatenate([x[:,:N//2],x[:,N//2:]],axis=0)
    def rhat(z):
        r=rankdata(z.ravel(),method="average")
        s=norm.ppf((r-.375)/(len(r)+.25)).reshape(z.shape)
        v=s.var(1,ddof=1).mean()
        return np.sqrt(((s.shape[1]-1)/s.shape[1]*v+s.mean(1).var(ddof=1))/v)
    return max(rhat(x),rhat(abs(x-np.median(x))))
rows=[]
names=["beta","sigma","phi"]+d.area_id.tolist()
for PRIOR_SCALE in (.25,1.0):
    runs=[chain(s) for s in (1731,1829,1947,2051)]
    a=np.stack([r[0] for r in runs]);flat=a.reshape(-1,a.shape[-1])
    rh=[split_rhat(a[:,:,i]) for i in range(a.shape[-1])]
    print("scale",PRIOR_SCALE,"max Rhat",max(rh),"sigma median",np.median(flat[:,1]),"phi median",np.median(flat[:,2]),flush=True)
    for i,name in enumerate(names):
        rows.append([PRIOR_SCALE,name,*np.quantile(flat[:,i],[.025,.5,.975]),rh[i],np.mean(flat[:,i]>1.2) if i>=3 else np.nan])
out=pd.DataFrame(rows,columns=["half_normal_scale","parameter","q025","median","q975","rank_folded_rhat","p_rr_gt_1_2"])
assert len(out)==38 and np.isfinite(out[["q025","median","q975","rank_folded_rhat"]]).all().all()
print(out.round(4).to_string(index=False))
out.to_csv(ROOT/"M71-disease-mapping-spatial-clusters/data/bym2_prior_sensitivity.csv",index=False,float_format="%.8g")
