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
d=pd.read_csv(root.parent/"data/M60_roc.csv")
fig,axes=plt.subplots(1,2,figsize=(8,4.6),sharey=True,layout="constrained")
for ref,ax in zip((1,0),axes):
    ax.axhline(.6,ls="--",color="black",lw=1)
    ax.set(title=f"Reference = {ref}",xticks=[0,1],xticklabels=["A","B"],xlim=(-.2,1.2))
    for row in d[d.reference==ref].itertuples():
        shift=(row.score_a>=.6)!=(row.score_b>=.6)
        ax.plot([0,1],[row.score_a,row.score_b],marker="o",color=rust if shift else teal,lw=3 if shift else 1)
        ax.text(-.06,row.score_a,str(row.id),ha="right",va="center")
        if shift: print("crossing",row.id,row.score_a,row.score_b)
axes[0].set_ylabel("Score")
for ext in ("svg","png"):
    fig.savefig(root/("moves."+ext),dpi=150,metadata={"Date":None})
svg=root/"moves.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
