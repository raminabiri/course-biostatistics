"""Plot the workshop data without sampling or jitter."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
mpl.rcParams.update({"svg.hashsalt":"M35", "axes.spines.top":False,
                     "axes.spines.right":False, "axes.axisbelow":True})
teal, rust = "#006974", "#bb481f"
d = pd.read_csv(root.parent / "data/M35_practice.csv")
from scipy.stats import hypergeom, fisher_exact
g = d[d.group.isin(["A","B"])]
x = pd.crosstab(g.group,g.response.eq("yes")).reindex(index=["A","B"],columns=[True,False]).to_numpy()
rv = hypergeom(x.sum(), x[:,0].sum(), x[0].sum())
k = np.arange(rv.support()[0],rv.support()[1]+1)
mass = rv.pmf(k)
tail = mass <= rv.pmf(x[0,0])*(1+1e-10)
p = mass[tail].sum()
assert np.isclose(p,fisher_exact(x).pvalue)
fig,ax=plt.subplots(figsize=(8,4),layout="constrained")
for mask,color,label in [(~tail,teal,"Other tables"),(tail,rust,"Two-sided Fisher tail")]:
    ax.bar(k[mask],mass[mask],color=color,label=label)
ax.set(xlabel="Complete responses in A (fixed margins)",ylabel="Probability")
ax.legend(frameon=False)
print("observed, probability, sum in both tails",x[0,0],rv.pmf(x[0,0]),p)
for ext in ("svg","png"):
    fig.savefig(root/("conditional."+ext),dpi=150,metadata={"Date":None})
svg=root/"conditional.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
