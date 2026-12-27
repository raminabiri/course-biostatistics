"""Reproduce the contrasts, residual geometry and common range in M27."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import f

root=Path(__file__).resolve().parent
mpl.rcParams.update({'svg.hashsalt':'M27','axes.spines.top':False,'axes.spines.right':False})
d=pd.read_csv(root.parent/'data/practice.csv')
responses=d[['y','z']].to_numpy()
x=d.baseline.to_numpy()-25
a,b=d.a.to_numpy(),d.b.to_numpy()
one=np.ones(len(d))
keep=b==0
base=np.column_stack([one,x])
small=np.column_stack([one,x,a])
full=np.column_stack([one,x,a,b])
ab=np.column_stack([full,a*b])
ax=np.column_stack([ab,a*x])

def fit(X,Y):
    Q,R=np.linalg.qr(X)
    coef=np.linalg.solve(R,Q.T@Y)
    resid=Y-X@coef
    return coef,resid.T@resid

def test(X,Z,Y):
    co,E=fit(Z,Y)
    H=fit(X,Y)[1]-E
    nu=len(Y)-np.linalg.matrix_rank(Z)
    p=Y.shape[1]
    roots=np.linalg.eigvals(np.linalg.solve(E,H)).real
    assert np.isclose(roots.min(),0,atol=1e-10)
    r=roots.max()
    stat=r*(nu-p+1)/p
    pillai=np.trace(np.linalg.solve(E+H,H))
    wilks=np.linalg.det(E)/np.linalg.det(E+H)
    assert np.isclose(pillai,r/(1+r)) and np.isclose(wilks,1/(1+r))
    print("n, residual df, p",len(Y),nu,p)
    print("coefficients",co,"E",E,"H",H)
    print("root, Pillai, Wilks, F, df1, df2, p-value",r,pillai,wilks,stat,p,nu-p+1,f.sf(stat,p,nu-p+1))
    return co

print(d[keep].groupby('a').agg({'baseline':['min','max','mean'],'y':'mean','z':'mean'}))
first=test(base[keep],small[keep],responses[keep])
second=test(full,ab,responses)
third=test(ab,ax,responses)
print("A difference B0, B1",second[2],second[2]+second[4])
for v in [25,27]:
    print("B0 baseline, A difference",v,third[2]+(v-25)*third[5])

fig,axes=plt.subplots(1,2,figsize=(10,4),layout='constrained')
for k,axis in enumerate(axes):
    for group,color in enumerate(['#016979','#ba4721']):
        select=keep&(a==group)
        u=x[select]
        axis.scatter(u+25,responses[select,k],color=color,label=f'A{group}')
        xx=np.array([u.min(),u.max()])
        axis.plot(xx+25,first[0,k]+first[1,k]*xx+first[2,k]*group,color=color)
    axis.axvline(25,color='#292929',linestyle='--')
    axis.set(xlabel='Baseline',ylabel=['Y','Z'][k],title='Setting B0')
    axis.legend()
for ext in ('svg','png'):
    fig.savefig(root/('adjustment.'+ext),metadata={'Date':None},dpi=150)
