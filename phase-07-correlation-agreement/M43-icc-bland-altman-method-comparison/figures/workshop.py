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
d = pd.read_csv(root.parent / "data/M43_methods.csv")

fig,(a,b)=plt.subplots(1,2,figsize=(9,4),layout="constrained")
x,y=d.method_a,d.method_b
a.scatter(x,y,color=teal)
a.plot(x,x,color=rust)
a.set(xlabel="A",ylabel="B")
delta=y-x
b.scatter((x+y)/2,delta,color=teal)
for k in [-1.96,0,1.96]:
    line=delta.mean()+k*delta.std()
    b.axhline(line,color=rust,ls="--" if k else "-")
    print("B-A",line)
b.set(xlabel="Mean of A and B",ylabel="B minus A")

for ext in ("svg","png"):
    fig.savefig(root / ("workshop."+ext), dpi=155, metadata={"Date":None})
print("source rows",len(d))
