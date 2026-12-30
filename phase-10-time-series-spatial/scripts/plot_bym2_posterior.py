#!/usr/bin/env python3
"""Map posterior rate and uncertainty on unitless artificial grid, not real geography."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/"M71-disease-mapping-spatial-clusters"
d=pd.read_csv(P/"data/M71_grid16_synthetic.csv",usecols=["area_id","grid_row","grid_col"])
p=pd.read_csv(P/"data/bym2_posterior_summary.csv")
d=d.merge(p,left_on="area_id",right_on="parameter",validate="one_to_one").sort_values(["grid_row","grid_col"])
assert len(d)==16
rr=d["median"].to_numpy().reshape(4,4)
width=(d.q975-d.q025).to_numpy().reshape(4,4)
fig,axes=plt.subplots(1,2,figsize=(10,5),layout="constrained")
for ax,vals,title,cmap,vmin,vmax in [(axes[0],rr,"Posterior median RR","YlOrRd",1,1.4),(axes[1],width,"95% credible interval width","Blues",0,1.2)]:
    im=ax.imshow(vals,cmap=cmap,vmin=vmin,vmax=vmax)
    for i in range(4):
        for j in range(4):
            k=i*4+j; val=vals[i,j]
            rgb=im.cmap(im.norm(val))[:3]
            lum=.2126*rgb[0]+.7152*rgb[1]+.0722*rgb[2]
            ax.text(j,i,f"{d.area_id.iloc[k]}\n{val:.2f}",ha="center",va="center",color="white" if lum<.45 else "black",fontsize=10)
    ax.set(title=title,xticks=range(4),yticks=range(4),xlabel="Grid column",ylabel="Grid row")
    fig.colorbar(im,ax=ax,shrink=.75)
fig.suptitle("Synthetic 4×4 disease map — no real geography")
fig.savefig(P/"figures/bym2_posterior_grid.svg",metadata={"Date":None})
plt.close(fig)
