"""Plot the workshop data without sampling or jitter."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
mpl.rcParams.update({"svg.hashsalt":"M48", "axes.spines.top":False,
                     "axes.spines.right":False, "axes.axisbelow":True})
teal, rust = "#006974", "#bb481f"
d = pd.read_csv(root.parent / "data/M48_practice.csv")
from scipy.optimize import linprog, minimize
from scipy.special import huber
x,y=d.x.to_numpy(),d.y.to_numpy()
n=len(x)
X=np.column_stack([np.ones(n),x])
h=(np.maximum(x-4,0)**3-2*np.maximum(x-12,0)**3+np.maximum(x-20,0)**3)/256
S=np.column_stack([X,h])
linear=X@np.linalg.lstsq(X,y,rcond=None)[0]
curve=S@np.linalg.lstsq(S,y,rcond=None)[0]
fit=minimize(lambda b:huber(1.345,(y-X@b)/2).sum(),[19.,.1],method="BFGS")
assert fit.success
robust=X@fit.x
u=np.abs((y-robust)/2)
weight=np.minimum(1,1.345/np.maximum(u,1e-12))
print("n,knots,scale,k,coef",n,[4,12,20],2,1.345,fit.x)
print(pd.DataFrame(dict(x=x,y=y,h=h,curve=curve,linear=linear,robust=robust,u=u,weight=weight)).iloc[[0,4,8,12,19,20,24]].to_string(index=False))
fig,axes=plt.subplots(1,3,figsize=(11,4),sharey=True,layout="constrained")
for ax in axes:
    ax.scatter(x,y,color="#36485a",s=17)
    ax.set_xlabel("x")
axes[0].set_ylabel("y")
axes[0].plot(x,curve,color=teal,label="Natural spline")
axes[0].plot(x,linear,color=rust,label="Linear")
axes[1].plot(x,linear,color=rust,label="Least squares")
axes[1].plot(x,robust,color=teal,label="Huber")
eye=np.eye(n)
for tau,color in [(.5,teal),(.9,rust)]:
    result=linprog(np.r_[0,0,np.full(n,tau),np.full(n,1-tau)],A_eq=np.column_stack([X,eye,-eye]),b_eq=y,
                   bounds=[(None,None)]*2+[(0,None)]*(2*n))
    assert result.success
    pred=X@result.x[:2]
    print("tau,coef,loss,pred12,below,on,above",tau,result.x[:2],result.fun,pred[12],
          sum(y<pred-1e-8),sum(abs(y-pred)<1e-8),sum(y>pred+1e-8))
    axes[2].plot(x,pred,color=color,label=f"Quantile {tau}")
for ax in axes: ax.legend(fontsize=8,frameon=False)
for ext in ("svg","png"):
    fig.savefig(root/("fits."+ext),dpi=150,metadata={"Date":None})
svg=root/"fits.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
