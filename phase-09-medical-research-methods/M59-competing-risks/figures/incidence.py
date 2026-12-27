"""Reconcile cause-specific and cumulative event probabilities at each time."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
mpl.rcParams.update({'svg.hashsalt':'M59','axes.spines.top':False,'axes.spines.right':False})
d = pd.read_csv(root.parent/'data/M59_groups.csv')
assert d.id.is_unique and set(d.status)=={0,1,2}
fig,(a,b)=plt.subplots(1,2,figsize=(10,4),layout='constrained')
curves={}
for (name,g),color in zip(d.groupby("group"),['#006974','#ac4721']):
    s=net=1.
    target=rival=0.
    rows=[[0,s,target,rival,1-net]]
    for t,h in g[g.time<=4].groupby("time"):
        risk=(g.time>=t).sum()
        primary=(h.status==1).sum()
        other=(h.status==2).sum()
        target+=s*primary/risk
        rival+=s*other/risk
        s*=1-(primary+other)/risk
        net*=1-primary/risk
        assert np.isclose(s+target+rival,1)
        rows.append([t,s,target,rival,1-net])
        print(name,t,risk,primary,other,len(h)-primary-other,*rows[-1][1:])
    time,s,target,rival,naive=np.array(rows).T
    curves[name]=target[-1]
    b.step(time,target,where='post',color=color,lw=2,label=name)
    if name=='A':
        for y,c,label in [(target,color,'Target'),(rival,'#ac4721','Competing'),(s,'#5e5591','Event-free')]:
            a.step(time,y,where='post',color=c,lw=2,label=label)
        b.step(time,naive,where='post',ls='--',color=color,label='A: 1 - KM (competitor censored)')
print('difference and risk ratio B vs A',curves['B']-curves['A'],curves['B']/curves['A'])
for ax,title in [(a,'Group A: state probabilities'),(b,'Cumulative incidence of target')]:
    ax.set(title=title,xlabel='Follow-up time',ylabel='Probability',xticks=range(5))
    ax.legend(fontsize=8,loc='best')
    ax.grid(axis='y',alpha=.16)
for ext in ('svg','png'):
    fig.savefig(root/('incidence.'+ext),metadata={'Date':None},dpi=150)
