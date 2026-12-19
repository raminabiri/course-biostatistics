"""Plot the workshop data without sampling or jitter."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
mpl.rcParams.update({"svg.hashsalt":"M42", "axes.spines.top":False,
                     "axes.spines.right":False, "axes.axisbelow":True})
teal, rust = "#006974", "#bb481f"
d = pd.read_csv(root.parent / "data/M42_multiple.csv")
fig, ax = plt.subplots(figsize=(7,3.8),layout="constrained")
ax.grid(axis="y", alpha=.18)
counts=pd.crosstab(d.rater_a,d.rater_b)
levels=sorted(set(counts.index).union(counts.columns))
counts=counts.reindex(index=levels,columns=levels,fill_value=0)
fig.colorbar(ax.imshow(counts,cmap="Blues"),ax=ax,label="Count")
ax.set(xticks=range(len(levels)),yticks=range(len(levels)),xticklabels=levels,yticklabels=levels)
ax.set(xlabel="Rater B",ylabel="Rater A",title="")
for ext in ("svg","png"):
    fig.savefig(root / ("read_data."+ext), dpi=150, metadata={"Date":None})
print("M42_multiple.csv",len(d),"rows")
print(d.head(1).to_string(index=False))
