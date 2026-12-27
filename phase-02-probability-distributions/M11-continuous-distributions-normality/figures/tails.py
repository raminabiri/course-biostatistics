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
x=np.linspace(40,160,601)
y=stats.norm.pdf(x,100,15)
fig,(a,b)=plt.subplots(1,2,figsize=(10,4),layout="constrained")
a.plot(x,y,color=teal)
a.fill_between(x,y,where=(x>=85)&(x<=115),color=teal,alpha=.25,label="Central band")
a.fill_between(x,y,where=x>=130,color=rust,label="Upper tail")
a.set(xticks=[70,85,100,115,130,145],xlabel="Measurement",ylabel="Density")
z=np.linspace(-4,4,401)
b.plot(z,stats.norm.pdf(z),label="Normal",c=teal)
b.plot(z,stats.t.pdf(z,9),label="Student t (df = 9)",c=rust)
b.set(xlabel="Standardized statistic",ylabel="Density")
for ax in (a,b):
    ax.set_ylim(bottom=0)
    ax.legend(frameon=False,fontsize=8)
for ext in ("svg","png"):
    fig.savefig(root/("tails."+ext),dpi=150,metadata={"Date":None})
svg=root/"tails.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
