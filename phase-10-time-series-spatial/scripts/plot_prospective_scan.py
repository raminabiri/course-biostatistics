#!/usr/bin/env python3
"""Plot synthetic month 19 prospective scan from score CSV (no truth labels)."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.colors import TwoSlopeNorm
p=argparse.ArgumentParser()
p.add_argument("scores",type=Path)
p.add_argument("output",type=Path)
a=p.parse_args()
d=pd.read_csv(a.scores)
d=d[d.month==19].sort_values("area_id")
assert len(d)==16 and d.area_id.nunique()==16
rat=(d.cases/d.baseline_mean).to_numpy().reshape(4,4)
v=d.scan_alert.to_numpy().reshape(4,4)
assert v.sum()==4
fig,ax=plt.subplots(figsize=(7,5.6),layout="constrained")
im=ax.imshow(rat,cmap="RdBu_r",norm=TwoSlopeNorm(vmin=.5,vcenter=1,vmax=1.8))
for i in range(4):
    for j in range(4):
        k=4*i+j
        val=rat[i,j]
        textcolor="white" if val<.68 or val>1.55 else "#111111"
        ax.text(j,i,f"{d.area_id.iloc[k]}\n{val:.2f}",ha="center",va="center",color=textcolor,fontsize=11)
        if v[i,j]:
            ax.add_patch(Rectangle((j-.48,i-.48),.96,.96,fill=False,edgecolor="#111111",lw=3))
ax.set(xticks=range(4),yticks=range(4),xlabel="Grid column (unitless)",ylabel="Grid row (unitless)",
       title="Synthetic prospective scan — month 19\nBlack borders: selected alert zone; not real geography")
fig.colorbar(im,ax=ax,label="Observed / historical baseline mean",shrink=.8)
fig.savefig(a.output,metadata={"Date":None} if a.output.suffix==".svg" else None,dpi=140)
