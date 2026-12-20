"""Exact enumeration of sampling coverage, without random draws."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from scipy.stats import binom, binomtest, norm

base = Path(__file__).resolve().parent
mpl.rcParams["svg.hashsalt"] = "M13"
x = pd.read_csv(base.parent/"data/events.csv").event
assert x.isin([0,1]).all()
n, obs = len(x), int(x.sum())
k = np.arange(n+1)
truth = obs/n
mass = binom.pmf(k,n,truth)
assert np.isclose(mass.sum(),1)
fig, axes = plt.subplots(1,3,figsize=(10,5),sharey=True,layout="constrained")
for ax, method in zip(axes, ["Wald","Wilson","Exact"]):
    if method == "Wald":
        p = k/n
        h = norm.ppf(.975)*np.sqrt(p*(1-p)/n)
        lo,hi = p-h,p+h
    else:
        lo,hi = np.array([binomtest(i,n).proportion_ci(method=method.lower()) for i in k]).T
    cover = (lo<=truth)&(truth<=hi)
    print(method, "n",n,"assumed p",truth,"coverage",mass[cover].sum(),
          "observed interval",lo[obs],hi[obs])
    ax.axvline(truth,ls="--",color="#324050",lw=1)
    for i in k:
        color="#006974" if cover[i] else "#ba421e"
        ax.plot([lo[i],hi[i]],[i,i],color=color,lw=3 if i==obs else 1.3)
        ax.scatter(i/n,i,c=color,s=12)
    ax.set(title=method,xlabel="Proportion",xlim=(-.08,1.08),yticks=k)
    ax.spines[["top","right"]].set_visible(False)
axes[0].set_ylabel("Number of positive observations")
for ext in ("svg","png"):
    fig.savefig(base/("coverage."+ext),dpi=150,metadata={"Date":None})
svg=base/"coverage.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
