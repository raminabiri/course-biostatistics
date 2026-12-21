"""Plot the workshop data without sampling or jitter."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
mpl.rcParams.update({"svg.hashsalt":"M77", "axes.spines.top":False,
                     "axes.spines.right":False, "axes.axisbelow":True})
teal, rust = "#006974", "#bb481f"
d = pd.read_csv(root.parent / "data/M77_L1.csv")
from scipy.cluster.hierarchy import linkage, dendrogram
x=d[["x","y"]]
z=(x-x.mean())/x.std()
fig,(a,b)=plt.subplots(1,2,figsize=(8,4.4),layout="constrained")
tree=linkage(x,method="complete")
order=dendrogram(tree,orientation="left",ax=a,no_labels=True,link_color_func=lambda _:teal)["leaves"]
a.axvline(3,ls="--",c=rust)
a.set(xlabel="Euclidean distance",title="Complete linkage")
im=b.imshow(z.iloc[order],cmap="RdBu_r",vmin=-1.2,vmax=1.2,origin="lower",aspect="auto")
b.set_xticks([0,1],x.columns)
b.set_yticks(range(4),d.id.iloc[order])
b.set_title("Column z-scores")
for i,row in enumerate(z.iloc[order].values):
    for j,value in enumerate(row):
        b.text(j,i,f"{value:.2f}",ha="center",va="center",color="white" if abs(value)>.75 else "black")
fig.colorbar(im,ax=b)
print(tree)
for ext in ("svg","png"):
    fig.savefig(root/("tree."+ext),dpi=150,metadata={"Date":None})
svg=root/"tree.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
