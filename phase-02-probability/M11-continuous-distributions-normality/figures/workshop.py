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
d = pd.read_csv(root.parent / "data/M11_measurements.csv")

fig,(a,b)=plt.subplots(1,2,figsize=(9,3.6),layout="constrained")
a.hist(d.value,bins="auto",color=teal,edgecolor="white")
a.set(xlabel="Measurement",ylabel="Frequency")
q=pd.read_csv(root.parent/"data/M11_qq_pairs.csv")
assert np.allclose(q.value, sorted(d.value))
a1,a0=np.polyfit(q.normal_quantile,q.value,1)
b.scatter(q.normal_quantile,q.value,color=teal)
b.plot(q.normal_quantile,a0+a1*q.normal_quantile,color=rust)
b.set(xlabel="Normal quantile",ylabel="Ordered measurement")
print("QQ slope, intercept",a1,a0)

for ext in ("svg","png"):
    fig.savefig(root / ("workshop."+ext), dpi=155, metadata={"Date":None})
print("source rows",len(d))
