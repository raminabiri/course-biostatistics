"""Plot the workshop data without sampling or jitter."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
mpl.rcParams.update({"svg.hashsalt":"M05", "axes.spines.top":False,
                     "axes.spines.right":False, "axes.axisbelow":True})
teal, rust = "#006974", "#bb481f"
d = pd.read_csv(root.parent / "data/M05_lipid.csv")
fig, ax = plt.subplots(figsize=(7,3.8),layout="constrained")
ax.grid(axis="y", alpha=.18)
x=d.ldl.dropna()
ax.hist(x,bins="auto",color=teal,alpha=.7)
ax.axvline(x.mean(),color=rust,label="Mean")
ax.axvline(x.median(),ls="--",color="black",label="Median")
ax.legend()
ax.set(xlabel="LDL",ylabel="People",title="")
for ext in ("svg","png"):
    fig.savefig(root / ("read_data."+ext), dpi=150, metadata={"Date":None})
print("M05_lipid.csv",len(d),"rows")
print(d.head(1).to_string(index=False))
