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

fit = stats.ttest_1samp(d.value, 50)
dist = stats.t(fit.df)
fig, (a,b) = plt.subplots(1,2,figsize=(10,3.8),layout="constrained")
a.hist(d.value, color=teal, edgecolor="white", bins="auto")
a.axvline(50,color=rust,ls="--",label="Reference")
a.axvline(d.value.mean(),color="black",label="Sample mean")
a.set(xlabel="Measurement",ylabel="Frequency")
a.legend()
grid = np.linspace(-5,5,2001)
b.plot(grid,dist.pdf(grid),color=teal)
b.fill_between(grid,dist.pdf(grid),where=abs(grid)>=abs(fit.statistic),color=rust,alpha=.5,label="Two-sided p")
for sign in [-1,1]:
    b.axvline(sign*dist.ppf(.975),ls="--",color="black",label="5% critical values" if sign==1 else None)
b.set(xlabel="t under the null",ylabel="Density")
b.legend(fontsize=8)
print("mean, SE, t, df, p",d.value.mean(),stats.sem(d.value),fit.statistic,fit.df,fit.pvalue)
print("95% CI",fit.confidence_interval())
for ext in ("svg","png"):
    fig.savefig(root / ("read_data."+ext), dpi=150, metadata={"Date":None})
print("measurements.csv",len(d),"rows")
print(d.head(1).to_string(index=False))
