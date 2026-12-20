"""Plot the workshop data without sampling or jitter."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
mpl.rcParams.update({"svg.hashsalt":"M40", "axes.spines.top":False,
                     "axes.spines.right":False, "axes.axisbelow":True})
teal, rust = "#006974", "#bb481f"
d = pd.read_csv(root.parent / "data/M40_practice.csv")
a = d.loc[d.group=="A"].set_index("id")
x, y = a.marker_x, a.marker_y
r = x.corr(y)
loo = pd.Series({i:x.drop(i).corr(y.drop(i)) for i in a.index})
fig,(left,right)=plt.subplots(1,2,figsize=(10,4),layout="constrained")
left.scatter(x,y,alpha=.65,color=teal)
left.axvline(x.mean(),color="gray",ls=":")
left.axhline(y.mean(),color="gray",ls=":")
left.set(xlabel="Marker X",ylabel="Marker Y",title="Group A")
right.scatter(loo.index,loo,color=teal)
right.axhline(r,color="gray",ls=":",label="All pairs")
right.set(xlabel="Omitted ID",ylabel="Pearson r",title="Leave one person out")
right.legend(loc="upper right")
for i in [loo.idxmin(),loo.idxmax()]:
    for ax,point in [(left,(x[i],y[i])),(right,(i,loo[i]))]:
        ax.scatter(*point,color=rust)
        ax.annotate(str(i),point,xytext=(6,0),textcoords="offset points")
right.margins(y=.18)
for ext in ("svg","png"):
    fig.savefig(root / ("influence."+ext), dpi=150, metadata={"Date":None})
print(loo.idxmin(),loo.min(),loo.idxmax(),loo.max())
