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
d = pd.read_csv(root.parent / "data/M61_design.csv")

fig,a=plt.subplots(figsize=(7,4),layout="constrained")
n=np.arange(2,301)
for row,color in zip(d.itertuples(),[teal,rust]):
    z=stats.norm.isf(row.alpha/2)
    shift=row.difference*np.sqrt(n/2)/row.sd
    power=stats.norm.sf(z-shift)+stats.norm.cdf(-z-shift)
    a.plot(n,power,color=color,label=f"Difference = {row.difference}")
    print(row.difference,n[power>=row.power][0])
a.axhline(d.power.iloc[0],ls="--",color="grey")
a.set(xlabel="Participants per group",ylabel="Power",ylim=(0,1.02))
a.legend()

for ext in ("svg","png"):
    fig.savefig(root / ("workshop."+ext), dpi=155, metadata={"Date":None})
print("source rows",len(d))
