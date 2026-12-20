"""Balanced intercept-per-group estimating equations and a hypothetical GLMM."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.special import expit, logit, roots_hermitenorm

data=Path(__file__).resolve().parents[1]/"data"
binary=pd.read_csv(data/"M56_binary.csv")
assert not binary.duplicated(["id","time"]).any()
assert binary.groupby("id").group.nunique().eq(1).all()
def binary_fit(R):
    weights=np.linalg.solve(R,np.ones(len(R)))
    weights/=weights.sum()
    print("normalized weights",weights)
    estimates=[]
    variances=[]
    for group,g in binary.groupby("group"):
        Y=g.pivot(index="id",columns="time",values="completed").to_numpy()
        assert np.isin(Y,[0,1]).all()
        q=Y@weights
        p=q.mean()
        influence=(q-p)/(len(q)*p*(1-p))
        estimates.append(logit(p))
        variances.append(influence@influence)
        print(group,len(q),Y.size,Y.sum(),Y.mean(axis=0),p,p/(1-p),q[0],influence[0])
    beta=estimates[1]-estimates[0]
    se=np.sqrt(sum(variances))
    print("logOR, OR, cluster SE",beta,np.exp(beta),se)
    return np.array(estimates),se

dist=np.abs(np.subtract.outer(np.arange(3),np.arange(3)))
est,se=binary_fit(np.eye(3))
assert np.isclose(se,.5428619)
binary_fit(np.where(dist==0,1,.4))
binary_fit(.4**dist)
for sigma in [0,1]:
    nodes,w=roots_hermitenorm(64)
    prob=expit(est[:,None]+sigma*nodes)@(w/w.sum())
    print("hypothetical SD, marginal means, OR",sigma,prob,np.exp(np.diff(logit(prob))))
count=pd.read_csv(data/"M56_counts.csv")
assert (count.exposure>0).all() and not count.duplicated(["id","time"]).any()
var=0
rates=[]
for group,g in count.groupby("group"):
    persons=g.groupby("id")[["events","exposure"]].sum()
    rate=persons.events.sum()/persons.exposure.sum()
    rates.append(rate)
    residual=persons.events-rate*persons.exposure
    var+=sum(residual**2)/persons.events.sum()**2
    print(group,len(persons),persons.events.sum(),persons.exposure.sum(),rate,residual.to_list())
print("log IRR, SE",np.log(rates[1]/rates[0]),np.sqrt(var))
assert np.isclose(np.sqrt(var),.3227486)
