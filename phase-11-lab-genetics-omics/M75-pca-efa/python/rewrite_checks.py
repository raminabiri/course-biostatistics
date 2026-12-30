from pathlib import Path
import numpy as np
from scipy.stats import chi2
from sklearn.decomposition import FactorAnalysis
import sklearn, scipy, sys
root=Path(__file__).resolve().parents[1]
def read(name): return np.genfromtxt(root/'data'/name,delimiter=',',skip_header=1)
def standard(x): return (x-x.mean(0))/x.std(0,ddof=1)
def eig(z): return np.linalg.eigvalsh(z.T@z/(len(z)-1))[::-1]
a=read('M75_L1.csv')[:,1:]
z=standard(a); u,s,vt=np.linalg.svd(z,full_matrices=False)
v=vt.T; v*=np.sign(v[0,:])
scores=z@v; vals=s*s/(len(z)-1)
lost=np.sum((z-scores[:,:1]@v[:,:1].T)**2)
assert np.allclose(vals,[1+2**-.5,1-2**-.5])
assert np.isclose(lost,3*vals[1])
print('PCA eigen, share',vals,vals/vals.sum())
print('scores',scores)
print('loadings',v*np.sqrt(vals),'lost',lost)
a=read('M75_L2.csv'); r=np.corrcoef(a,rowvar=False)
l1=np.sqrt(r[0,1]*r[0,2]/r[1,2]); l=np.array([l1,r[0,1]/l1,r[0,2]/l1])
assert np.allclose(l,[.8,.7,.6])
print('EFA toy',l,1-l*l)
x=read('M75_biomarker_panel.csv')[:,1:]
z=standard(x); r=np.corrcoef(z,rowvar=False)
n,p=z.shape
print('n,p',n,p,'eigen',eig(z))
inv=np.linalg.inv(r); partial=-inv/np.sqrt(np.outer(np.diag(inv),np.diag(inv)))
np.fill_diagonal(partial,0)
off=r-np.eye(p)
kmo=(off**2).sum()/((off**2).sum()+(partial**2).sum())
bart=-(n-1-(2*p+5)/6)*np.linalg.slogdet(r)[1]
print('KMO Bartlett',kmo,bart,chi2.sf(bart,p*(p-1)/2))
rng=np.random.default_rng(755)
sim=np.array([eig(standard(rng.normal(size=(n,p)))) for _ in range(500)])
cut=np.quantile(sim,.95,axis=0)
print('parallel PCA cutoff',cut)
for rot in [None,'varimax']:
    f=FactorAnalysis(n_components=2,rotation=rot,svd_method='lapack',max_iter=2000,tol=1e-6).fit(z)
    l=f.components_.T
    # axis order and signs for display only
    if abs(l[:3,0]).sum()<abs(l[:3,1]).sum(): l=l[:,::-1]
    l=l*np.sign([l[:3,0].sum(),l[3:,1].sum()])
    pred=l@l.T+np.diag(f.noise_variance_)
    obs=z.T@z/n # sklearn likelihood uses divisor n
    residual=obs-pred
    rms=np.sqrt(np.mean(residual[np.triu_indices(p,1)]**2))
    print('FA',rot,'iter',f.n_iter_,'loading\n',l,'communality',np.sum(l*l,axis=1),'unique',f.noise_variance_,'RMS',rms)
    if rot is None: prev=pred
    else: assert np.allclose(pred,prev,atol=1e-8)
assert eig(z)[1]>cut[1] and eig(z)[2]<cut[2]
print('PASS',sys.version.split()[0],np.__version__,scipy.__version__,sklearn.__version__)
