"""Small-sample comparisons without jitter or random sampling."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
mpl.rcParams.update({'svg.hashsalt':'M31','axes.spines.top':False,'axes.spines.right':False})
d = pd.read_csv(root.parent/'data/practice.csv')
a,b = [np.sort(g.value) for _,g in d.groupby('group')]
delta = a[:,None]-b
fig,axes=plt.subplots(1,3,figsize=(12,3.8),layout='constrained')
ax=axes[0]
ax.imshow(np.sign(delta),cmap=mpl.colors.ListedColormap(['#d27a4c','#0c7379']))
ax.set(xticks=range(len(b)),xticklabels=b,yticks=range(len(a)),yticklabels=a,
       xlabel='B',ylabel='A',title='Pairwise differences')
for (i,j),v in np.ndenumerate(delta):
    ax.text(j,i,str(v),ha='center',va='center',color='white')
ax=axes[1]
grid=np.r_[d.value.min()-1,sorted(d.value)]
fa,fb=[np.searchsorted(x,grid,side='right')/len(x) for x in (a,b)]
for y,label,color in [(fa,'A','#0c7379'),(fb,'B','#d27a4c')]:
    ax.step(grid,y,where='post',label=label,color=color,lw=2)
idx=np.argmax(np.abs(fa-fb))
ax.vlines(grid[idx],fa[idx],fb[idx],color='black',linestyles='dashed',label='Max gap')
ax.set(xlabel='Threshold',ylabel='Fraction at or below',title='Empirical distributions')
ax.legend()
ax=axes[2]
v,n=np.unique(delta,return_counts=True)
ax.bar(v,n,color='#0c7379')
ax.axvline(np.median(delta),color='#ae4210',ls='--',label='Median')
ax.set(xlabel='A minus B',ylabel='Pairs',title='Distribution of differences')
ax.legend()
for ext in ('svg','png'):
    fig.savefig(root/('ranks.'+ext),metadata={'Date':None},dpi=150)
print('differences',delta,'median',np.median(delta))
