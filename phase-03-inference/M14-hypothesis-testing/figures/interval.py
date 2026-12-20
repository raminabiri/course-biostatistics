"""Plot the workshop data without sampling or jitter."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
mpl.rcParams.update({"svg.hashsalt":"M14", "axes.spines.top":False,
                     "axes.spines.right":False, "axes.axisbelow":True})
teal, rust = "#006974", "#bb481f"
d = pd.read_csv(root.parent / "data/measurements.csv")
from scipy import stats
x=d.loc[d.group=="A","value"]
fit=stats.ttest_1samp(x,50)
lo,hi=fit.confidence_interval()
grid=np.linspace(46,62,801)
def p(mu):
    return 2*stats.t.sf(abs((x.mean()-mu)/stats.sem(x)),len(x)-1)
fig,ax=plt.subplots(figsize=(8,4),layout="constrained")
ax.axvspan(lo,hi,color=teal,alpha=.12,label="95% confidence interval")
ax.plot(grid,p(grid),color=teal,label="Two-sided p")
ax.axhline(.05,color=rust,ls="--",label="Significance level")
for mu in (50,52,54,60):
    ax.scatter(mu,p(mu),color=rust)
    ax.annotate(str(mu),(mu,p(mu)),xytext=(5,4),textcoords="offset points")
ax.set(xlabel="Hypothesized mean (minutes)",ylabel="p-value",ylim=(-.03,1.1))
ax.legend(fontsize=8,loc="upper right")
assert np.allclose(p(np.array([lo,hi])),.05)
print(lo,hi,p(lo),p(hi))
for ext in ("svg","png"):
    fig.savefig(root/("interval."+ext),dpi=150,metadata={"Date":None})
svg=root/"interval.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
