#!/usr/bin/env python3
"""Independent multi-scenario surveillance calibration on artificial 4x4 grid.
No true outbreak label enters baseline or scoring. Model-based simulations, not clinical validation.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import norm
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"M72-spatial-regression-spatiotemporal/data/scan_scenario_results.csv"
rng=np.random.default_rng(20261230)
xy=np.array([(r,c) for r in range(4) for c in range(4)])
B=(np.abs(xy[:,None,:]-xy[None,:,:]).sum(2)==1)
zones=[np.eye(16,dtype=int)[i] for i in range(16)]
zones += list((B|np.eye(16,dtype=bool)).astype(int))
for r in range(3):
    for c in range(3):
        zones.append(((xy[:,0]>=r)&(xy[:,0]<=r+1)&(xy[:,1]>=c)&(xy[:,1]<=c+1)).astype(int))
Z=np.unique(np.array(zones),axis=0)
assert len(Z)==41
T=36; train=12; test=24; onset=6; duration=4
t=np.arange(T)
E=(12+2*xy[:,0]+xy[:,1])[None,:]*(1+.25*np.sin(2*np.pi*t[:,None]/12))
rate=np.exp(.08*xy[:,0]-.05*xy[:,1])
mu=E*rate
central=np.array([5,6,9,10])
def simulate(n,kind="null"):
    means=np.broadcast_to(mu,(n,T,16)).copy()
    if kind in ("focal2","nb_focal2"): means[:,train+onset:train+onset+duration,central]*=2
    if kind=="focal1.4": means[:,train+onset:train+onset+duration,central]*=1.4
    if kind=="single3": means[:,train+onset:train+onset+duration,5]*=3
    if kind=="diffuse1.5": means[:,train+onset:train+onset+duration,:]*=1.5
    if kind=="report_shift": means[:,train+onset:,:]*=1.25
    if kind in ("nb_null","nb_focal2"):
        # Gamma-Poisson independent cell overdispersion: Var=mu+mu^2/k.
        means=rng.gamma(10,means/10)
    return rng.poisson(means)
def scan(y):
    rr=(y[:,:train,:].sum(1)+5)/(E[:train].sum(0)+5)
    yy=y[:,train:,:]
    mm=E[None,train:,:]*rr[:,None,:]
    best=np.zeros((len(y),test))
    for k in (1,2,3):
        for j in range(k-1,test):
            o=yy[:,j-k+1:j+1].sum(1)@Z.T
            e=mm[:,j-k+1:j+1].sum(1)@Z.T
            ll=np.where(o>e,o*np.log(np.maximum(o,1)/e)-o+e,0)
            best[:,j]=np.maximum(best[:,j],ll.max(1))
    return best
# Separate simulations: never use evaluation trajectories to set threshold.
cal=scan(simulate(1500))
# Conservative empirical order statistic; fixed thresholds before any evaluation.
def threshold(x,a=.05):
    j=int(np.ceil((len(x)+1)*(1-a)))-1
    return np.sort(x,axis=0)[min(j,len(x)-1)]
cut_month=threshold(cal)
cut_horizon=float(threshold(cal.max(1)))
assert cut_horizon>=cut_month.max()
nbcal=scan(simulate(1500,"nb_null"))
nbcut=float(threshold(nbcal.max(1)))
def wilson(k,n):
    z=norm.ppf(.975);p=k/n; den=1+z*z/n
    center=(p+z*z/(2*n))/den
    rad=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return center-rad,center+rad
rows=[]
for scenario in ["null","nb_null","report_shift","focal2","focal1.4","single3","diffuse1.5","nb_focal2"]:
    scores=scan(simulate(1000,scenario))
    modes=[("pointwise",cut_month),("horizon",cut_horizon)]
    if scenario in ("nb_null","nb_focal2"): modes.append(("nb_horizon",nbcut))
    for mode,c in modes:
        a=scores>c
        is_event=scenario in ("focal2","focal1.4","single3","diffuse1.5","nb_focal2")
        anyalarm=a.any(1); k=int(anyalarm.sum())
        lo,hi=wilson(k,len(a))
        event=a[:,onset:onset+duration]
        hit=event.any(1)
        delay=np.argmax(event[hit],axis=1) if hit.any() else []
        rows.append(dict(scenario=scenario,threshold_mode=mode,n=len(a),any_alarm=k/len(a),
                         any_alarm_lo=lo,any_alarm_hi=hi,monthly_alarm=a.mean(),
                         pre_event_alarm=a[:,:onset].any(1).mean(),
                         event_detection=hit.mean() if is_event else np.nan,
                         conditional_delay=float(np.mean(delay)) if is_event and len(delay) else np.nan))
out=pd.DataFrame(rows)
assert len(out)==18
print("calibration trajectories=3000; independent evaluation=8000; candidate zones=41")
print("Poisson horizon cutoff",cut_horizon,"NB horizon cutoff",nbcut)
print(out.round(4).to_string(index=False))
if __name__=="__main__":
    out.to_csv(OUT,index=False,float_format="%.8g")
