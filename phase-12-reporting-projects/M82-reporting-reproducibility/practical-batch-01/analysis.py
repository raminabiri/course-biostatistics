from pathlib import Path
import math
import pandas as pd
from scipy.stats import fisher_exact
base = Path(__file__).resolve().parent
t = pd.read_csv(base / "trial.csv")
c = pd.read_csv(base / "cohort.csv")
assert t.id.is_unique and len(t) == 16
assert set(t.arm) == {0, 1}
assert set(t.day28.dropna()) == {0, 1}
assert (c.events <= c.n).all() and (c.events >= 0).all()
def wilson(x, n, z=1.959963984540054):
    p=x/n
    center=(p+z*z/(2*n))/(1+z*z/n)
    half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    return center-half, center+half
def newcombe(x1,n1,x0,n0):
    p1,p0=x1/n1,x0/n0
    l1,u1=wilson(x1,n1); l0,u0=wilson(x0,n0)
    d=p1-p0
    return d-math.hypot(p1-l1,u0-p0),d+math.hypot(u1-p1,p0-l0)
g=t.groupby('arm').day28.agg(['size','count','sum'])
print(g.to_string())
p1,p0=g.loc[1,'sum']/g.loc[1,'count'],g.loc[0,'sum']/g.loc[0,'count']
rd=p1-p0; ci=newcombe(3,6,1,6)
odds,p=fisher_exact([[3,3],[1,5]])
print(f'RD={rd:.6f}; RR={p1/p0:.6f}; OR={odds:.6f}; Newcombe CI=({ci[0]:.6f},{ci[1]:.6f}); Fisher p={p:.6f}')
assert abs(rd-1/3)<1e-12 and abs(p-6/11)<1e-12
lo=(3-3)/8; hi=(5-1)/8
print(f'RD missing-outcome bounds: {lo:.6f}, {hi:.6f}')
print('Crossovers:', (t.arm!=t.received).sum(), 'Adverse events:',t.groupby('arm').adverse.sum().to_dict())
agg=c.groupby('exposed')[['n','events']].sum()
risk=agg.events/agg.n
print(f'Crude cohort RR={risk[1]/risk[0]:.6f}; RD={risk[1]-risk[0]:.6f}')
w=c.groupby('age_stratum').n.sum()/c.n.sum()
std={}
for arm in (0,1):
    a=c[c.exposed==arm].set_index('age_stratum')
    std[arm]=sum(w*a.events/a.n)
print(f'Standardized risks {std}; RR={std[1]/std[0]:.6f}; RD={std[1]-std[0]:.6f}')
assert math.isclose(risk[1]/risk[0],1.5)
assert math.isclose(std[1],5/12) and math.isclose(std[0],.48)
