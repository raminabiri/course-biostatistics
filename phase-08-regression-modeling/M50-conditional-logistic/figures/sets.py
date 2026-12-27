"""Plot the workshop data without sampling or jitter."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
mpl.rcParams.update({"svg.hashsalt":"M50", "axes.spines.top":False,
                     "axes.spines.right":False, "axes.axisbelow":True})
teal, rust = "#006974", "#bb481f"
d = pd.read_csv(root.parent / "data/M50_sets.csv")
g = d.groupby("set_id")
assert (g.size()==3).all() and (g.case.sum()==1).all() and (g.exposed.sum()==1).all()
q = d.loc[d.case==1,"exposed"].mean()
odds_ratio = 2*q/(1-q)
d["weight"] = np.where(d.exposed==1, odds_ratio, 1)
d["prob"] = d.weight/g.weight.transform("sum")
fig,(a,b)=plt.subplots(1,2,figsize=(9,4.6),layout="constrained")
for exposed,color,label in [(1,rust,"Exposed"),(0,teal,"Unexposed")]:
    sub=d[d.exposed==exposed]
    a.scatter(g.cumcount().loc[sub.index],sub.set_id,s=60,c=color,label=label)
a.set(xticks=[0,1,2],xticklabels=["Case","Control A","Control B"],
      yticks=sorted(d.set_id.unique()),ylabel="Matched set")
assert (g.case.first()==1).all()
a.invert_yaxis()
a.legend(loc="upper center",bbox_to_anchor=(.5,-.08),ncol=2,frameon=False)
for key in [d.set_id.min(), d.set_id.max()]:
    start=0
    for row in d[d.set_id==key].itertuples():
        b.barh(str(key),row.prob,left=start,color=rust if row.exposed else teal,
               edgecolor="white",height=.45)
        b.text(start+row.prob/2,str(key),f"{row.prob:.2f}",color="white",ha="center",va="center")
        start+=row.prob
b.set(xlim=(0,1),xlabel="Conditional probability of being the case",
      ylabel="Matched set",title="Case  |  Control A  |  Control B")
b.invert_yaxis()
for ext in ("svg","png"):
    fig.savefig(root / ("sets."+ext), dpi=150, metadata={"Date":None})
print("sets, exposed case fraction, odds ratio",g.ngroups,q,odds_ratio)
svg = root / "sets.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
