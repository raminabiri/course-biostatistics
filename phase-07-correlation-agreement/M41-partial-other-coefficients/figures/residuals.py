"""Plot the workshop data without sampling or jitter."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
mpl.rcParams.update({"svg.hashsalt":"M41", "axes.spines.top":False,
                     "axes.spines.right":False, "axes.axisbelow":True})
teal, rust = "#006974", "#bb481f"
d = pd.read_csv(root.parent / "data/M41_practice.csv")
X=np.column_stack([np.ones(len(d)),d.age])
Y=d[["marker_x","marker_y"]].to_numpy()
res=Y-X@np.linalg.lstsq(X,Y,rcond=None)[0]
fig,axes=plt.subplots(1,2,figsize=(9,4),layout="constrained")
for ax,x,y,title in [(axes[0],Y[:,0],Y[:,1],"Raw"),(axes[1],res[:,0],res[:,1],"Age-adjusted residuals")]:
    points=ax.scatter(x,y,c=d.age,cmap="viridis",s=27)
    grid=np.array([x.min(),x.max()])
    ax.plot(grid,np.polyval(np.polyfit(x,y,1),grid),color=rust)
    ax.set(title=title,xlabel="X" if ax is axes[0] else "Residual X",ylabel="Y" if ax is axes[0] else "Residual Y")
    print(title,np.corrcoef(x,y)[0,1])
fig.colorbar(points,ax=axes,label="Age")
for ext in ("svg","png"):
    fig.savefig(root/("residuals."+ext),dpi=150,metadata={"Date":None})
svg=root/"residuals.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
