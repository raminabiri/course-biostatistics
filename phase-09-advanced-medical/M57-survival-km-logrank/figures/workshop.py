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
d = pd.read_csv(root.parent / "data/M57_time.csv")

fig,a=plt.subplots(figsize=(7,4),layout="constrained")
for (name,g),color in zip(d.groupby("group"),[teal,rust]):
    times=[0]
    surv=[1.]
    for t,h in g.groupby("time"):
        risk=(g.time>=t).sum()
        events=h.event.sum()
        times.append(t)
        surv.append(surv[-1]*(1-events/risk))
        if events<len(h):
            a.scatter(t,surv[-1],marker="+",s=120,color=color)
        print(name,t,risk,events,surv[-1])
    a.step(times,surv,where="post",label=name,color=color,lw=2)
a.set(xlabel="Time",ylabel="Survival probability",ylim=(-.02,1.05))
a.legend()

for ext in ("svg","png"):
    fig.savefig(root / ("workshop."+ext), dpi=155, metadata={"Date":None})
print("source rows",len(d))
