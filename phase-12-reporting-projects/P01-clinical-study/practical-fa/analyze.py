"""P01: fit teaching dataset using only NumPy, pandas, SciPy.
Run from any directory; original data is ../data/P01.csv.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.special import expit
from scipy.stats import fisher_exact, norm
from scipy.optimize import minimize
ROOT=Path(__file__).resolve().parent
path=ROOT.parent/'data'/'P01.csv'
if not path.exists():  # local QA copy, not needed in repository
    path=ROOT/'P01.csv'
d=pd.read_csv(path)
assert list(d)==['id','mobility_issue','age','delayed']
assert len(d)==40 and d.id.is_unique and not d.isna().any().any()
assert set(d.mobility_issue)=={0,1} and set(d.delayed)=={0,1}
assert d.age.between(18,110).all()
d['age65']=np.where(d.age>=65,'65+','18-64')
g=d.groupby('mobility_issue').agg(n=('id','size'),events=('delayed','sum'),age_mean=('age','mean'),age_sd=('age','std'))
g['risk']=g.events/g.n
print(g.to_string(float_format=lambda x:f'{x:.6f}'))
a,b,c,e=9,11,3,17
assert (g.events.loc[1],g.n.loc[1],g.events.loc[0],g.n.loc[0])==(a,a+b,c,c+e)
rr=(a/(a+b))/(c/(c+e)); rd=a/(a+b)-c/(c+e)
z=norm.ppf(.975)
se=np.sqrt(1/a-1/(a+b)+1/c-1/(c+e))
ci=np.exp(np.log(rr)+np.array([-1,1])*z*se)
print(f'Crude RD={rd:.6f}, RR={rr:.6f}, log-Wald RR CI={ci}, OR={a*e/(b*c):.6f}, Fisher p={fisher_exact([[a,b],[c,e]]).pvalue:.6f}')
s=d.groupby(['age65','mobility_issue']).delayed.agg(['size','sum'])
s['risk']=s['sum']/s['size']; print(s)
x=d.mobility_issue.to_numpy(); y=d.delayed.to_numpy(); age=(d.age.to_numpy()-65)/10
X=np.column_stack([np.ones(len(d)),x,age])
def nll(beta): 
    eta=X@beta
    return np.sum(np.logaddexp(0,eta)-y*eta)
def grad(beta): return X.T@(expit(X@beta)-y)
opt=minimize(nll,np.zeros(X.shape[1]),jac=grad,method='BFGS',options={'gtol':1e-9})
assert np.max(np.abs(grad(opt.x)))<1e-6
beta=opt.x; p=expit(X@beta)
hess=X.T@((p*(1-p))[:,None]*X)
cov=np.linalg.inv(hess); ses=np.sqrt(np.diag(cov))
out=pd.DataFrame({'term':['intercept','mobility_issue','age_per10'],'beta':beta,'se':ses,'OR':np.exp(beta),'lo':np.exp(beta-z*ses),'hi':np.exp(beta+z*ses)})
print(out.to_string(index=False,float_format=lambda x:f'{x:.6f}'))
# Standardize over observed ages, descriptive association only
risks=[np.mean(expit(beta[0]+beta[1]*k+beta[2]*age)) for k in (0,1)]
print(f'Model-standardized risks: {risks[0]:.6f}, {risks[1]:.6f}; RD={risks[1]-risks[0]:.6f}; RR={risks[1]/risks[0]:.6f}')
print('Maximum absolute score:',f'{np.max(np.abs(grad(beta))):.3g}')
print('Events per slope parameter:', y.sum()/2)
# Reproducible SVG suitable for reports: no confidence bars are implied.
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="620" height="340" viewBox="0 0 620 340">','<rect width="620" height="340" fill="white"/>','<text x="310" y="24" text-anchor="middle" font-family="sans-serif" font-size="18">Observed delayed discharge risk (synthetic)</text>']
for pcent in (0,10,20,30,40,50):
    yy=260-4*pcent
    svg.append(f'<path d="M75 {yy} H570" stroke="#ddd"/><text x="65" y="{yy+4}" text-anchor="end" font-family="sans-serif" font-size="12">{pcent}%</text>')
for group,xpos,label in [(0,180,'No mobility issue'),(1,400,'Mobility issue')]:
    v=g.risk.loc[group]*100; h=v*4; count=int(g.events.loc[group]); n=int(g.n.loc[group])
    svg.append(f'<rect x="{xpos}" y="{260-h}" width="100" height="{h}" fill="#386e93"/><text x="{xpos+50}" y="{250-h}" text-anchor="middle" font-family="sans-serif" font-size="14">{count}/{n} ({v:.0f}%)</text><text x="{xpos+50}" y="286" text-anchor="middle" font-family="sans-serif" font-size="13">{label}</text>')
svg.append('<text x="310" y="315" text-anchor="middle" font-family="sans-serif" font-size="12">Descriptive only; no confidence intervals shown</text></svg>')
(ROOT/'risk.svg').write_text('\n'.join(svg)+'\n')
