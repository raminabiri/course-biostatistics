from pathlib import Path
import numpy as np
import scipy, sklearn
from scipy.stats import chi2_contingency
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix,roc_auc_score,balanced_accuracy_score
root=Path(__file__).resolve().parents[1]
rng=np.random.default_rng(7801)
n=180
group=np.repeat([0,1],90)
f=rng.normal(size=(n,2))
X=f@np.array([[.9,.4],[.2,.8]])+rng.normal(0,.7,(n,2))+group[:,None]*[1.2,.8]
Y=f@np.array([[.8,.1],[.3,.9]])+rng.normal(0,.8,(n,2))
np.savetxt(root/'data/M78_panel.csv',np.c_[np.arange(1,n+1),group,X,Y],delimiter=',',header='id,group,CRP,IL6,IgG,IgA',comments='',fmt=['%d','%d']+['%.8f']*4)
d=np.genfromtxt(root/'data/M78_panel.csv',delimiter=',',skip_header=1)
g=d[:,1].astype(int); X=d[:,2:4]; Y=d[:,4:6]
tr,te=train_test_split(np.arange(n),test_size=.3,random_state=78,stratify=g)
lda=LinearDiscriminantAnalysis(priors=[.5,.5]).fit(X[tr],g[tr])
pred=lda.predict(X[te]); prob=lda.predict_proba(X[te])[:,1]
cm=confusion_matrix(g[te],pred,labels=[0,1])
print('LDA coef, intercept',lda.coef_,lda.intercept_)
print('LDA confusion',cm,'accuracy',np.trace(cm)/cm.sum(),'balanced',balanced_accuracy_score(g[te],pred),'AUC',roc_auc_score(g[te],prob))
def invsqrt(S):
    v,Q=np.linalg.eigh(S)
    assert min(v)>1e-10
    return (Q*(1/np.sqrt(v)))@Q.T
mx=X[tr].mean(0); my=Y[tr].mean(0)
a=X[tr]-mx; b=Y[tr]-my
Sxx=a.T@a/(len(tr)-1); Syy=b.T@b/(len(tr)-1); Sxy=a.T@b/(len(tr)-1)
wx=invsqrt(Sxx); wy=invsqrt(Syy)
U,r,Vt=np.linalg.svd(wx@Sxy@wy)
A=wx@U; B=wy@Vt.T
rt=np.array([np.corrcoef((X[te]-mx)@A[:,j],(Y[te]-my)@B[:,j])[0,1] for j in range(len(r))])
print('CCA train',r,'test',rt,'weights',A,B)
assert np.allclose(A.T@Sxx@A,np.eye(2))
assert np.allclose(A.T@Sxy@B,np.diag(r))
N=np.array([[30,10,5],[12,24,9],[5,11,29]])
np.savetxt(root/'data/M78_CA.csv',N,fmt='%d',delimiter=',',header='blood,urine,respiratory',comments='')
P=N/N.sum(); rr=P.sum(1); cc=P.sum(0)
S=(P-np.outer(rr,cc))/np.sqrt(np.outer(rr,cc))
u,s,vt=np.linalg.svd(S); eig=s**2
chi,p,df,_=chi2_contingency(N,correction=False)
F=u[:,:2]*s[:2]/np.sqrt(rr[:,None]); G=vt.T[:,:2]*s[:2]/np.sqrt(cc[:,None])
print('CA chi2,p,df,inertia',chi,p,df,chi/N.sum(),'eigen',eig,'row coords',F,'col coords',G)
assert np.isclose(eig.sum(),chi/N.sum())
assert np.allclose(np.sum(rr[:,None]*F**2,axis=0),eig[:2])
print('PASS',np.__version__,scipy.__version__,sklearn.__version__)
