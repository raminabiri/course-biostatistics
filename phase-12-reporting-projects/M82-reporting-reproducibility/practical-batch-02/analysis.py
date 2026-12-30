"""Educational aggregate tables and locked predictions; not clinical evidence."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import norm, chi2, rankdata
B=Path(__file__).resolve().parent
def wilson(x,n):
    z=norm.ppf(.975); p=x/n
    mid=(p+z*z/(2*n))/(1+z*z/n)
    rad=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    return mid-rad,mid+rad
d=pd.read_csv(B/'diagnostic.csv')
assert d.n.sum()==84 and not d.duplicated(['reference','index']).any()
tab=d.pivot(index='reference',columns='index',values='n')
tp,fn,fp,tn=[tab.loc[a,b] for a,b in [(1,'1'),(1,'0'),(0,'1'),(0,'0')]]
se=tp/(tp+fn); sp=tn/(tn+fp)
print('STARD')
for k,x,n in [('sensitivity',tp,tp+fn),('specificity',tn,tn+fp),('PPV',tp,tp+fp),('NPV',tn,tn+fn)]:
    lo,hi=wilson(x,n); print(f'{k}: {x}/{n}={x/n:.6f}; Wilson [{lo:.6f},{hi:.6f}]')
print(f'LR+={se/(1-sp):.6f}; LR-={(1-se)/sp:.6f}; indeterminate={4/84:.6f}')
print(f'Sensitivity bounds [{24/32:.6f},{26/32:.6f}]; specificity bounds [{40/52:.6f},{42/52:.6f}]')
assert np.isclose(se,.8) and np.isclose(sp,.8)
m=pd.read_csv(B/'review.csv')
assert (m.event_t.between(1,m.n_t-1)&m.event_c.between(1,m.n_c-1)).all()
y=np.log((m.event_t/m.n_t)/(m.event_c/m.n_c)); v=1/m.event_t-1/m.n_t+1/m.event_c-1/m.n_c
w=1/v; pooled=np.sum(w*y)/sum(w); Q=np.sum(w*(y-pooled)**2); df=len(y)-1
I2=max(0,(Q-df)/Q)*100 if Q>0 else 0
tau=max(0,(Q-df)/(sum(w)-sum(w*w)/sum(w)))
wr=1/(v+tau); re=np.sum(wr*y)/sum(wr)
ci=lambda mu,ww:np.exp(mu+np.array([-1,1])*norm.ppf(.975)/np.sqrt(sum(ww)))
print('\nPRISMA illustrative synthesis')
print(pd.DataFrame({'study':m.study,'RR':np.exp(y),'var_logRR':v,'weight':w}).to_string(index=False))
print(f'fixed RR={np.exp(pooled):.6f}, CI={ci(pooled,w)}, Q={Q:.6f}, p={chi2.sf(Q,df):.6f}, I2={I2:.6f}%, tau2_DL={tau:.6f}')
print(f'DL RR={np.exp(re):.6f}, normal CI={ci(re,wr)}')
p=pd.read_csv(B/'predictions.csv'); obs=p.observed.to_numpy(); prob=p.predicted.to_numpy()
assert p.id.is_unique and set(obs)=={0,1} and np.all((prob>=0)&(prob<=1))
n1=sum(obs); n0=len(obs)-n1; r=rankdata(prob)
auc=(sum(r[obs==1])-n1*(n1+1)/2)/(n1*n0)
pair=np.mean([(a>b)+.5*(a==b) for a in prob[obs==1] for b in prob[obs==0]])
assert np.isclose(auc,pair)
brier=np.mean((obs-prob)**2); pred=prob>=.5
print('\nTRIPOD+AI evaluation')
print(f'n={len(obs)}, events={n1}, mean predicted={prob.mean():.6f}, observed={obs.mean():.6f}, O/E={obs.sum()/prob.sum():.6f}, AUC={auc:.6f}, Brier={brier:.6f}')
print(f'TP={sum(pred&(obs==1))}, FP={sum(pred&(obs==0))}, TN={sum(~pred&(obs==0))}, FN={sum(~pred&(obs==1))}')
for name,flag in [('low',prob<.5),('high',prob>=.5)]:
    print(name,sum(flag),f'pred={prob[flag].mean():.6f}, obs={obs[flag].mean():.6f}')
