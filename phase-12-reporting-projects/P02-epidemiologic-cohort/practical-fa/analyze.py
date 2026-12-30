"""P02 original synthetic data. KM with events before tied censoring."""
from pathlib import Path
import math
import pandas as pd
import numpy as np
from scipy.stats import beta, binomtest, chi2
B=Path(__file__).resolve().parent
path=B.parent/'data'/'P02.csv'
if not path.exists(): path=B/'P02.csv'
d=pd.read_csv(path)
assert len(d)==40 and d.id.is_unique and not d.isna().any().any()
assert set(d.exposure)=={0,1} and set(d.event)=={0,1} and (d.time>0).all()
g=d.groupby('exposure').agg(n=('id','size'),events=('event','sum'),py=('time','sum'),age_mean=('age','mean'))
g['rate100']=100*g.events/g.py
print(g)
a,b=g.events[1],g.events[0]; t1,t0=g.py[1],g.py[0]
irr=(a/t1)/(b/t0)
# Conditional on total events under independent Poisson model, count in exposure group is binomial.
qlo=beta.ppf(.025,a,b+1); qhi=beta.ppf(.975,a+1,b)
print(f'IRR={irr:.6f}; exact conditional CI [{qlo/(1-qlo)*t0/t1:.6f},{qhi/(1-qhi)*t0/t1:.6f}]; p={binomtest(a,a+b,t1/(t1+t0)).pvalue:.6f}')
rows=[]; surv={0:1.,1:1.}; green={0:0.,1:0.}; U=V=0.
for t in sorted(d.time.unique()):
    n=[]; ev=[]
    for group in [0,1]:
        z=d[d.exposure==group]; n_i=int((z.time>=t).sum())
        e_i=int(((z.time==t)&(z.event==1)).sum()); c_i=int(((z.time==t)&(z.event==0)).sum())
        n.append(n_i);ev.append(e_i)
        if n_i:
            surv[group]*=1-e_i/n_i
            if n_i>e_i: green[group]+=e_i/(n_i*(n_i-e_i))
            else: green[group]=float('inf')
            se=surv[group]*math.sqrt(green[group]) if surv[group]>0 else float('nan')
            rows.append((t,group,n_i,e_i,c_i,surv[group],se))
    N=sum(n); E=sum(ev)
    if N>1:
        U+=ev[1]-E*n[1]/N
        V+=E*(N-E)*n[1]*n[0]/(N*N*(N-1))
km=pd.DataFrame(rows,columns=['time','exposure','at_risk','events','censored','survival','greenwood_se'])
print(km.to_string(index=False))
print(f'logrank chi2={U*U/V:.6f}; p={chi2.sf(U*U/V,1):.6f}; U={U:.6f}, V={V:.6f}')
assert np.isclose(irr,20/9) and np.isclose(surv[0],.85) and np.isclose(surv[1],.68)
km.to_csv(B/'km.csv',index=False)
# SVG step curves, no interpolation or implied CI
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="640" height="370" viewBox="0 0 640 370">','<rect width="640" height="370" fill="white"/>','<text x="320" y="24" text-anchor="middle" font-family="sans-serif" font-size="18">P02: event-free survival (synthetic)</text>']
for v in [0,.25,.5,.75,1]:
    y=300-v*250
    svg.append(f'<path d="M75 {y} H580" stroke="#ddd"/><text x="65" y="{y+4}" text-anchor="end" font-family="sans-serif" font-size="12">{v:.2f}</text>')
for g,col in [(0,'#1b628b'),(1,'#b65b28')]:
    path='M75 50'
    for row in km[km.exposure==g].itertuples():
        x=75+row.time*250;y=300-row.survival*250
        path+=f' H{x} V{y}'
    svg.append(f'<path d="{path}" fill="none" stroke="{col}" stroke-width="3"/><text x="440" y="{70+g*20}" fill="{col}" font-size="14">Exposure {g}</text>')
for t in [0,1,2]:
    svg.append(f'<text x="{75+t*250}" y="320" text-anchor="middle" font-size="13">{t}</text>')
svg.append('<text x="325" y="343" text-anchor="middle" font-size="13">Years; number at risk in km.csv</text></svg>')
(B/'km.svg').write_text('\n'.join(svg)+'\n')
