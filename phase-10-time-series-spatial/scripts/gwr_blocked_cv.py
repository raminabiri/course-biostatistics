#!/usr/bin/env python3
"""Nested quadrant-block CV for exploratory Gaussian GWR on synthetic grid."""
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/"M71-disease-mapping-spatial-clusters/data/M71_grid16_synthetic.csv"
d=pd.read_csv(P,usecols=["area_id","grid_row","grid_col","expected","observed"]).sort_values("area_id")
xy=d[["grid_row","grid_col"]].to_numpy(float)
X=np.column_stack([np.ones(len(d)),xy])
y=np.log((d.observed.to_numpy()+.5)/(d.expected.to_numpy()+.5))
block=(xy[:,0]//2*2+xy[:,1]//2).astype(int)
hs=np.array([.6,1,1.5,2,4,8])
def predict(tr,te,h):
    ans=[]
    for j in te:
        w=np.ones(len(tr)) if np.isinf(h) else np.exp(-((xy[tr]-xy[j])**2).sum(1)/(2*h*h))
        A=X[tr]*np.sqrt(w[:,None])
        if np.linalg.matrix_rank(A)<3 or np.linalg.cond(A)>1e8: return None
        b=np.linalg.lstsq(A,y[tr]*np.sqrt(w),rcond=None)[0]
        ans.append(X[j]@b)
    return np.array(ans)
def select(outer):
    vals=[]
    for h in hs:
        err=[]
        for k in np.unique(block[outer]):
            tr=outer[block[outer]!=k]; te=outer[block[outer]==k]
            p=predict(tr,te,h)
            if p is None: err=[np.inf];break
            err.extend((p-y[te])**2)
        vals.append(np.mean(err))
    return hs[np.argmin(vals)]
rows=[]
for k in range(4):
    tr=np.flatnonzero(block!=k);te=np.flatnonzero(block==k)
    h=select(tr)
    p=predict(tr,te,h); base=predict(tr,te,np.inf)
    assert p is not None and base is not None and not np.intersect1d(tr,te).size
    for j,a,b in zip(te,p,base): rows.append((d.area_id.iloc[j],k,h,y[j],a,b))
out=pd.DataFrame(rows,columns=["area_id","heldout_block","inner_selected_h","observed_logratio","gwr_prediction","global_prediction"])
assert out.area_id.nunique()==16
for c in ["gwr_prediction","global_prediction"]:
    print(c,"RMSE",np.sqrt(np.mean((out[c]-out.observed_logratio)**2)),"MAE",np.mean(abs(out[c]-out.observed_logratio)))
print(out.round(5).to_string(index=False))
out.to_csv(ROOT/"M71-disease-mapping-spatial-clusters/data/gwr_blocked_cv.csv",index=False,float_format="%.8g")
