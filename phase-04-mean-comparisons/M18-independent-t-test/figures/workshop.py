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
d = pd.read_csv(root.parent / "data/long.csv")

fig,(a,b)=plt.subplots(1,2,figsize=(10,3.8),layout="constrained")
x,y=[g.value.to_numpy() for _,g in d.groupby("group")]
a.boxplot([x,y],showfliers=False)
for i,v in enumerate([x,y],1):
    a.scatter(np.full(len(v),i),v,color=teal,zorder=3)
a.set(xticks=[1,2],xticklabels=["A","B"],ylabel="Measurement")
fit=stats.ttest_ind(x,y,equal_var=False)
t=stats.t(fit.df)
z=np.linspace(-5,5,2001)
b.plot(z,t.pdf(z),color=teal)
b.fill_between(z,t.pdf(z),where=abs(z)>=abs(fit.statistic),color=rust,alpha=.55,label="Two-sided p")
for sign in [-1,1]:
    b.axvline(sign*t.ppf(.975),ls="--",color="black",label="5% critical values" if sign==1 else None)
b.set(xlabel="Welch t under the null",ylabel="Density")
b.legend(fontsize=8)
print(d.groupby("group").value.agg(["mean","std","count"]))
print("difference, SE",x.mean()-y.mean(),np.sqrt(x.var(ddof=1)/len(x)+y.var(ddof=1)/len(y)))
print(fit,fit.confidence_interval(),t.ppf(.975))

for ext in ("svg","png"):
    fig.savefig(root / ("workshop."+ext), dpi=155, metadata={"Date":None})
print("source rows",len(d))
