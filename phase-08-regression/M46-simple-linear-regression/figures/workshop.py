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
d = pd.read_csv(root.parent / "data/M46_practice.csv")

fig,(a,b)=plt.subplots(1,2,figsize=(9,3.7),layout="constrained")
x,y=d.minutes,d.score
s,c=np.polyfit(x,y,1)
fit=c+s*x
a.scatter(x,y,color=teal)
a.plot(x,fit,color=rust)
a.set(xlabel="Minutes",ylabel="Score")
b.scatter(fit,y-fit,color=teal)
b.axhline(0,color=rust)
b.set(xlabel="Fitted score",ylabel="Residual")
print("slope, intercept",s,c)

for ext in ("svg","png"):
    fig.savefig(root / ("workshop."+ext), dpi=155, metadata={"Date":None})
print("source rows",len(d))
