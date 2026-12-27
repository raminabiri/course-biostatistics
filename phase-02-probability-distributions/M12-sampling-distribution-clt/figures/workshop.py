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
d = pd.read_csv(root.parent / "data/M12_sample_means.csv")

fig,axes=plt.subplots(1,3,figsize=(10,3.5),sharex=True,layout="constrained")
for a,key in zip(axes,d.columns):
    a.hist(d[key],bins=35,color=teal)
    a.set(title="n = "+key[1:],xlabel="Sample mean")
axes[0].set_ylabel("Frequency")
print(d.agg(["mean","std"]))

for ext in ("svg","png"):
    fig.savefig(root / ("workshop."+ext), dpi=155, metadata={"Date":None})
print("source rows",len(d))
