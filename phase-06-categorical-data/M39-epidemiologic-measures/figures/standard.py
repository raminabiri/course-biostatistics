"""Plot the workshop data without sampling or jitter."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
mpl.rcParams.update({"svg.hashsalt":"M39", "axes.spines.top":False,
                     "axes.spines.right":False, "axes.axisbelow":True})
teal, rust = "#006974", "#bb481f"
d = pd.read_csv(root.parent / "data/M39_standard.csv")
fig, ax = plt.subplots(figsize=(7,4),layout="constrained")
for group, color in zip(["A","B"],[teal,rust]):
    rows=d[d.group==group].set_index("age_band")
    risk=rows.events/rows.population
    crude=rows.events.sum()/rows.population.sum()
    adjusted=np.average(risk,weights=rows.standard_population)
    values=[risk.young,risk.older,crude,adjusted]
    print(group,*values)
    ax.scatter(range(4),values,s=60,color=color,label=group)
    ax.plot([2,3],values[2:],color=color)
ax.axvline(1.5,color="gray",ls=":")
ax.set(xticks=range(4),xticklabels=["Young","Older","Crude","Standardized"],
       ylabel="Risk",ylim=(0,.28))
ax.legend(title="Group",loc="upper right")
ax.grid(axis="y",alpha=.2)
for ext in ("svg","png"):
    fig.savefig(root/("standard."+ext),dpi=150,metadata={"Date":None})
svg=root/"standard.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
