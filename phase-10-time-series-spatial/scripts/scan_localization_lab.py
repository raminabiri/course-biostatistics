#!/usr/bin/env python3
"""Scan localization under dependent latent risk and reporting lag.
No true outbreak label enters baseline or scoring. Model-based simulations, not clinical validation.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import norm
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"M72-spatial-regression-spatiotemporal/data/scan_localization_results.csv"
rng=np.random.default_rng(20261231)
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
# Correlated lognormal-Poisson risk: AR1 in time, exponential spatial covariance.
# Counts are occurrence counts, then a known fraction is delayed one month.
dist=np.linalg.norm(xy[:,None,:]-xy[None,:,:],axis=2)
L=np.linalg.cholesky(np.exp(-dist/1.2))
def sim(n,kind):
    # one burn-in month permits delayed carry-in to first observed month
    means=np.concatenate([mu[-1:],mu],axis=0)[None,:,:]*np.ones((n,T+1,1))
    is_dep=kind.startswith("dep")
    is_event=kind.endswith("focal")
    if is_event: means[:,1+train+onset:1+train+onset+duration,central]*=1.6
    if is_dep:
        v=rng.normal(size=(n,16))@L.T
        for j in range(T+1):
            if j: v=.6*v+np.sqrt(1-.6**2)*(rng.normal(size=(n,16))@L.T)
            means[:,j,:]*=np.exp(.25*v-.5*.25**2)
    occ=rng.poisson(means)
    if is_dep:
        frac=np.full((1,T+1,1),.25)
        if kind=="dep_delay_shift":frac[:,1+train+onset:,:]=.65
        delayed=rng.binomial(occ,frac)
        return occ[:,1:,:]-delayed[:,1:,:]+delayed[:,:-1,:]
    return occ[:,1:,:]
def scan(y):
    rr=(y[:,:train,:].sum(1)+5)/(E[:train].sum(0)+5)
    yy=y[:,train:,:]; mm=E[None,train:,:]*rr[:,None,:]
    best=np.full((len(y),test),-np.inf); zone=np.zeros((len(y),test),int)
    win=np.zeros((len(y),test),int)
    for k in (1,2,3):
        for j in range(k-1,test):
            o=yy[:,j-k+1:j+1].sum(1)@Z.T
            e=mm[:,j-k+1:j+1].sum(1)@Z.T
            ll=np.where(o>e,o*np.log(np.maximum(o,1)/e)-o+e,0)
            ind=ll.argmax(1); value=ll[np.arange(len(y)),ind]
            take=value>best[:,j]
            best[take,j]=value[take];zone[take,j]=ind[take];win[take,j]=k
    return best,zone,win
def cutoff(kind):
    x=scan(sim(1500,kind))[0].max(1)
    return float(np.sort(x)[int(np.ceil((len(x)+1)*.95))-1])
poisson_cut=cutoff("pois_null");dep_cut=cutoff("dep_null")
print("cutoffs",poisson_cut,dep_cut)
truth=np.zeros(16,bool);truth[central]=True
rows=[]
for scenario in ["pois_null","dep_null","dep_delay_shift","pois_focal","dep_focal"]:
    score,zone,win=scan(sim(1000,scenario))
    for label,c in [("poisson_cal",poisson_cut),("dependent_delay_cal",dep_cut)]:
        alarm=score>c
        event=alarm[:,onset:onset+duration]; hit=event.any(1)
        is_event=scenario.endswith("focal")
        row=dict(scenario=scenario,cutoff_model=label,n=1000,any_alarm=alarm.any(1).mean(),
                 pre_event_alarm=alarm[:,:onset].any(1).mean(),detection=np.nan,localized_hit=np.nan,
                 mean_precision_given_detect=np.nan,mean_recall_given_detect=np.nan,mean_jaccard_given_detect=np.nan,
                 mean_delay_given_detect=np.nan)
        if is_event:
            ix=np.flatnonzero(hit)
            if not len(ix):
                row.update(detection=0.,localized_hit=0.)
                rows.append(row);continue
            delay=np.argmax(event[ix],axis=1); masks=Z[zone[ix,onset+delay]].astype(bool)
            overlap=(masks&truth).sum(1); precision=overlap/masks.sum(1); recall=overlap/truth.sum()
            jacc=overlap/(masks|truth).sum(1)
            row.update(detection=hit.mean(),localized_hit=np.sum(jacc>=.5)/1000,
                       mean_precision_given_detect=precision.mean(),mean_recall_given_detect=recall.mean(),
                       mean_jaccard_given_detect=jacc.mean(),mean_delay_given_detect=delay.mean())
        rows.append(row)
out=pd.DataFrame(rows)
assert len(out)==10
print(out.round(4).to_string(index=False))
out.to_csv(OUT,index=False,float_format="%.8g")
