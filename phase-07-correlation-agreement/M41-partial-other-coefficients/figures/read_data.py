"""Plot the workshop data without sampling or jitter."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
mpl.rcParams.update({"svg.hashsalt":"M41", "axes.spines.top":False,
                     "axes.spines.right":False, "axes.axisbelow":True})
teal, rust = "#006974", "#bb481f"
d = pd.read_csv(root.parent / "data/M41_practice.csv")
fig, ax = plt.subplots(figsize=(7,3.8),layout="constrained")
ax.grid(axis="y", alpha=.18)
points=ax.scatter(d.marker_x,d.marker_y,c=d.age,cmap="viridis")
fig.colorbar(points,ax=ax,label="Age")
ax.set(xlabel="Marker X",ylabel="Marker Y",title="")
for ext in ("svg","png"):
    fig.savefig(root / ("read_data."+ext), dpi=150, metadata={"Date":None})
print("M41_practice.csv",len(d),"rows")
print(d.head(1).to_string(index=False))
