"""Reproduce the worked examples and diagrams using the original row order."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

root = Path(__file__).resolve().parent
mpl.rcParams.update({'svg.hashsalt':'M19', 'axes.spines.top':False, 'axes.spines.right':False})
x, y = np.loadtxt(root.parent/'data/values.csv', delimiter=',', skiprows=1).T
d = y-x
n = len(d)
sd = d.std(ddof=1)
se = sd/np.sqrt(n)
fit = stats.ttest_rel(y,x)
ci = fit.confidence_interval(.95)
print('before',x,'after',y,'d',d)
print('sum, n, mean, SS',d.sum(),n,d.mean(),sum((d-d.mean())**2))
print('SD SE t df p2 pLeft',sd,se,fit.statistic,fit.df,fit.pvalue,fit.pvalue/2)
print('95% CI',ci,'critical',stats.t.ppf(.975,n-1),'half width',ci.high-d.mean())
print('reversed pairing mean, SD',(y[::-1]-x).mean(),(y[::-1]-x).std(ddof=1))
print('half SE n',4*n)
small = np.array([10,11,19])-np.array([12,16,20])
print('small',small,small.sum(),small.mean(),small[[0,2]].mean())
for i in range(1,4):
    fig,ax = plt.subplots(figsize=(7,3.8),layout='constrained')
    ax.grid(axis='y',alpha=.2)
    if i == 1:
        for a,b in zip(x,y):
            ax.plot([0,1],[a,b],'o-',color='#126979',alpha=.8)
        ax.set(xticks=[0,1],xticklabels=['Before','After'],ylabel='Measurement',xlim=(-.2,1.2))
    if i == 2:
        stats.probplot(d,plot=ax)
        ax.set(title='Normal Q-Q plot',ylabel='Ordered change')
    if i == 3:
        ax.errorbar(d.mean(),0,xerr=ci.high-d.mean(),fmt='o',capsize=8,color='#126979')
        ax.axvline(0,color='#bd5325',ls='--')
        ax.set(xlabel='Mean change (after minus before)',yticks=[],title='95% confidence interval',ylim=(-1,1))
    for ext in ['png','svg']:
        fig.savefig(root/f'paired-{i}.{ext}',dpi=150,metadata={'Date':None})
    plt.close(fig)
