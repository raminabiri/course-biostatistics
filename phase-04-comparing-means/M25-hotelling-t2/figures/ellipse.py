"""Rebuild the figure directly from the workshop CSV. No random draws."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

root = Path(__file__).resolve().parent
mpl.rcParams.update({"svg.hashsalt":"course", "axes.spines.top":False,
                     "axes.spines.right":False, "axes.grid":True,
                     "grid.alpha":.18, "axes.axisbelow":True})
teal, rust = "#006974", "#bb481f"
d=pd.read_csv(root.parent/"data/practice.csv")
delta=d[["y","z"]].to_numpy()-d[["y0","z0"]].to_numpy()
n,p=delta.shape
center=delta.mean(axis=0)
factor=p*(n-1)/(n-p)*stats.f.ppf(.95,p,n-p)
v=np.cov(delta.T)*factor/n
theta=np.linspace(0,2*np.pi,401)
curve=center[:,None]+np.linalg.cholesky(v)@np.array([np.cos(theta),np.sin(theta)])
fig,ax=plt.subplots(figsize=(7,5),layout="constrained")
ax.fill(*curve,color=teal,alpha=.16)
ax.plot(*curve,color=teal,label="95% confidence region")
ax.scatter(*center,color=teal,label="Mean change")
ax.scatter(0,0,color=rust,marker="x",s=65,label="No change")
ax.plot([0,1.2],[0,1.2],color=rust,ls="--",label="Equal numerical changes")
for j,draw in enumerate([ax.axvline,ax.axhline]):
    for edge in center[j]+np.array([-1,1])*np.sqrt(v[j,j]):
        draw(edge,ls=":",color=teal)
ax.set(xlabel="Mean change in y",ylabel="Mean change in z",aspect="equal")
ax.legend(frameon=False,fontsize=8,loc="lower right")
print(center, np.sqrt(np.diag(v)))
for ext in ("svg","png"):
    fig.savefig(root/("ellipse."+ext),dpi=150,metadata={"Date":None})
svg=root/"ellipse.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
