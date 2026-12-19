"""Recompute ranks and both randomization tests by enumerating the small design."""
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy import stats
import pandas as pd

root = Path(__file__).resolve().parents[1]/"data"
for file in ("practice.csv","extended.csv"):
    df = pd.read_csv(root/file)
    assert set(df.group)=={"A","B"} and df.value.notna().all()
    x = df.loc[df.group=="A","value"].to_numpy()
    y = df.loc[df.group=="B","value"].to_numpy()
    n,m = len(x),len(y)
    diff = x[:,None]-y
    u = (diff>0).sum() + (diff==0).sum()/2
    ranks = stats.rankdata(np.r_[x,y])[:n]
    assert u == ranks.sum()-n*(n+1)/2
    print(file,n,m,"ranks",ranks,"sum",ranks.sum(),"U",u,"fraction",u/(n*m))
    print("wins, ties, losses", (diff>0).sum(),(diff==0).sum(),(diff<0).sum())
    print("medians",np.median(x),np.median(y),"gap",np.median(x)-np.median(y),
          "pairs",diff.size,"HL",np.median(diff),"pooled",np.median(np.r_[x,y]))
    if file!="practice.csv":
        continue
    values = np.sort(np.r_[x,y])
    assert len(set(values))==len(values)
    observed = np.isin(values,x)
    def gap(mask):
        return np.cumsum(mask)*m-np.cumsum(~mask)*n
    target = np.abs(gap(observed)).max()
    print("value, count A, count B, gap numerator",np.c_[values,observed.cumsum(),(~observed).cumsum(),gap(observed)])
    total = extreme_u = extreme_d = 0
    for chosen in combinations(range(n+m),n):
        mask = np.zeros(n+m,dtype=bool)
        mask[list(chosen)]=True
        other_u = sum(chosen)-n*(n-1)/2
        extreme_u += abs(other_u-n*m/2)>=abs(u-n*m/2)
        extreme_d += np.abs(gap(mask)).max()>=target
        total += 1
    print("U center, D, permutations, U tail, D tail",n*m/2,target/(m*n),total,extreme_u,extreme_d)
    print("two-sided",extreme_u/total,extreme_d/total)
    assert np.isclose(extreme_u/total,stats.mannwhitneyu(x,y,method="exact").pvalue)
    assert np.isclose(extreme_d/total,stats.ks_2samp(x,y,method="exact").pvalue)
a,b=np.array([3,5]),np.array([2,5])
delta=a[:,None]-b
print("tiny",a,b,delta,stats.rankdata(np.r_[a,b]),stats.mannwhitneyu(a,b).statistic,((delta>0)+.5*(delta==0)).mean())
