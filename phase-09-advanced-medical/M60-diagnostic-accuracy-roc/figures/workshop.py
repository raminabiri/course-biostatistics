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
d = pd.read_csv(root.parent / "data/M60_roc.csv")

fig,a=plt.subplots(figsize=(5,4.4),layout="constrained")
a.plot([0,1],[0,1],ls="--",color="grey")
for key,color in zip(["score_a","score_b"],[teal,rust]):
    g=d.groupby(key,sort=True).reference.agg(["count","sum"]).iloc[::-1]
    pos=g["sum"]
    neg=g["count"]-pos
    x=np.r_[0,neg.cumsum()/neg.sum()]
    y=np.r_[0,pos.cumsum()/pos.sum()]
    a.plot(x,y,"o-",label=key,color=color)
    print(key,list(zip(x.tolist(),y.tolist())))
a.set(xlabel="False positive rate",ylabel="True positive rate")
a.legend()

for ext in ("svg","png"):
    fig.savefig(root / ("workshop."+ext), dpi=155, metadata={"Date":None})
print("source rows",len(d))
