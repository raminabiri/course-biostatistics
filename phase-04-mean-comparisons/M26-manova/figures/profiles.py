"""Plot the workshop data without sampling or jitter."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
mpl.rcParams.update({"svg.hashsalt":"M26", "axes.spines.top":False,
                     "axes.spines.right":False, "axes.axisbelow":True})
teal, rust = "#006974", "#bb481f"
d = pd.read_csv(root.parent / "data/practice.csv")
fig, axes = plt.subplots(2,2,figsize=(8,6),layout="constrained")
for j, response in enumerate(["y","z"]):
    for group,color in enumerate([teal,rust]):
        g=d[d.a==group]
        end=g.groupby("b")[response].mean()
        time=g[[response+"0",response]].mean()
        for ax,vals,names in [(axes[0,j],end,["B0","B1"]),(axes[1,j],time,["Start","End"])]:
            ax.plot(names,vals.to_numpy(),marker="o",color=color,label=f"A{group}")
            ax.set_ylabel("Mean "+response)
            ax.grid(axis="y",alpha=.2)
            ax.margins(x=.18,y=.22)
        print(response,group,*end,*time)
axes[0,0].legend(ncol=2,loc="center",frameon=False)
for ext in ("svg","png"):
    fig.savefig(root/("profiles."+ext),dpi=150,metadata={"Date":None})
svg=root/"profiles.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
