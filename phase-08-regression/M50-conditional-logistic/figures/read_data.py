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
d = pd.read_csv(root.parent / "data/M50_pairs.csv")
fig, ax = plt.subplots(figsize=(7,3.8),layout="constrained")
ax.grid(axis="y", alpha=.18)
d.set_index(["case_exposed","control_exposed"]).pairs.plot.bar(ax=ax,color=teal)
ax.set(xlabel="Exposure (case, control)",ylabel="Pairs",title="")
for ext in ("svg","png"):
    fig.savefig(root / ("read_data."+ext), dpi=150, metadata={"Date":None})
print("M50_pairs.csv",len(d),"rows")
print(d.head(1).to_string(index=False))
