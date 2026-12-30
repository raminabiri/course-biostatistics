from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.stats import chi2
root=Path(__file__).resolve().parents[1]
def fit(S,n,k):
    p=len(S); df=p*(p+1)//2-(2*p+(k==2))
    def model(v):
        L=np.zeros((p,k)); L[np.arange(p),np.arange(p)//3 if k==2 else 0]=v[:p]
        phi=np.eye(k)
        if k==2: phi[0,1]=phi[1,0]=np.tanh(v[-1])
        return L@phi@L.T+np.diag(np.exp(v[p:2*p])),L,phi
    def fun(v):
        C,_,_=model(v)
        return np.linalg.slogdet(C)[1]+np.trace(np.linalg.solve(C,S))-np.linalg.slogdet(S)[1]-p
    start=np.r_[np.repeat(.7,p),np.repeat(np.log(.5),p),[.3] if k==2 else []]
    opt=minimize(fun,start,method='L-BFGS-B',bounds=[(.001,3)]*p+[(-10,3)]*p+([(-4,4)] if k==2 else []),options={'ftol':1e-13,'gtol':1e-8,'maxiter':2000})
    assert opt.success,opt.message
    C,L,phi=model(opt.x)
    stat=max(0,(n-1)*opt.fun); bstat=(n-1)*(np.log(np.diag(S)).sum()-np.linalg.slogdet(S)[1]); bdf=p*(p-1)//2
    cfi=1-max(stat-df,0)/max(stat-df,bstat-bdf,0)
    tli=(bstat/bdf-stat/df)/(bstat/bdf-1)
    rmsea=np.sqrt(max((stat-df)/(df*(n-1)),0))
    sd=np.sqrt(np.diag(S)); dif=(S-C)/np.outer(sd,sd); srms=np.sqrt(np.mean(dif[np.tril_indices(p)]**2))
    print('k,df,chi2,p,CFI,TLI,RMSEA,SRMR',k,df,stat,chi2.sf(stat,df),cfi,tli,rmsea,srms)
    print('loadings',L,'Phi',phi,'max residual',np.max(np.abs(dif)))
    return stat,df,L,phi
S=np.genfromtxt(root/'data/M76_L2.csv',delimiter=',',skip_header=1)[:,1:]
stat,df,L,phi=fit(S,200,2)
assert stat<1e-6 and np.isclose(phi[0,1],.35,atol=1e-5)
rng=np.random.default_rng(7602)
n=300
F=rng.multivariate_normal([0,0],[[1,.35],[.35,1]],size=n)
L=np.array([[.8,0],[.7,0],[.6,0],[0,.7],[0,.65],[0,.6]])
x=F@L.T+rng.normal(size=(n,6))*np.sqrt(1-(L**2).sum(1))
np.savetxt(root/'data/M76_cfa_sim.csv',x,delimiter=',',header='f1,f2,f3,a1,a2,a3',comments='',fmt='%.8f')
x=np.genfromtxt(root/'data/M76_cfa_sim.csv',delimiter=',',skip_header=1)
S=np.cov(x,rowvar=False)
a=fit(S,n,1); b=fit(S,n,2)
print('Difference descriptive only, 1-factor is boundary restriction:',a[0]-b[0])
assert b[0]<a[0]
# Observed mediation example: independent errors, not causal proof
T=rng.normal(size=n); M=.5*T+rng.normal(size=n); Y=.3*T-.4*M+rng.normal(size=n)
a=np.linalg.lstsq(np.c_[np.ones(n),T],M,rcond=None)[0][1]
c,b=np.linalg.lstsq(np.c_[np.ones(n),T,M],Y,rcond=None)[0][1:]
total=np.linalg.lstsq(np.c_[np.ones(n),T],Y,rcond=None)[0][1]
print('observed paths a,b,cprime,ab,total',a,b,c,a*b,total)
assert np.isclose(total,c+a*b)
print('PASS')
