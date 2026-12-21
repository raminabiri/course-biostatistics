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
d = pd.read_csv(root.parent/"data/M46_practice.csv")
fig, (a,b) = plt.subplots(1,2,figsize=(11,4.6),layout="constrained")
for group, color in zip(["A","B"],[teal,rust]):
    rows=d[d.group==group]
    x,y=rows.minutes.to_numpy(),rows.score.to_numpy()
    z=np.linspace(x.min(),x.max(),200)
    line=np.poly1d(np.polyfit(x,y,1))
    b.scatter(x,y,c=color,s=22)
    b.plot(z,line(z),c=color,label=group)
    if group=="A":
        width=stats.t.ppf(.975,len(x)-2)*np.sqrt(((y-line(x))**2).sum()/(len(x)-2))
        h=1/len(x)+(z-x.mean())**2/((x-x.mean())**2).sum()
        for v,c,label in [(1+h,"#fae3cb","Individual"),(h,"#9ddcd7","Mean")]:
            a.fill_between(z,line(z)-width*np.sqrt(v),line(z)+width*np.sqrt(v),color=c,label=label)
        a.plot(z,line(z),c=color)
        a.scatter(x,y,c="#203244",s=20)
a.set_title("Group A | 95% pointwise intervals")
b.set_title("Separate slopes")
for ax in [a,b]:
    ax.set(xlabel="Minutes",ylabel="Score")
    ax.legend(frameon=False)
for ext in ("svg","png"):
    fig.savefig(root/("bands."+ext),dpi=150,metadata={"Date":None})
svg=root/"bands.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
