"""Cross-check M54 against independent library implementations."""
from pathlib import Path
import math
import csv
import numpy as np
from scipy.optimize import minimize_scalar

data = Path(__file__).resolve().parents[1] / "data"
with (data / "M54_models.csv").open() as stream:
    for row in csv.DictReader(stream):
        n,k,ll = map(float,(row['n'],row['k'],row['loglik']))
        print(row['model'], n,k,ll, -2*ll,2*k,k*math.log(n),-2*ll+2*k,-2*ll+k*math.log(n))

ids,folds,x,y = np.loadtxt(data/"M54_cv.csv",delimiter=",",skiprows=1).T
pred = np.full((len(ids),2),np.nan)
for fold in np.unique(folds):
    train = folds!=fold
    hold = ~train
    a,b = x[train],y[train]
    slope,offset = np.polyfit(a,b,1)
    pred[hold,0] = b.mean()
    pred[hold,1] = offset+slope*x[hold]
    print('fold',fold,'ids',ids[hold],'sum y',b.sum(),'means',a.mean(),b.mean(),
          'slope intercept',slope,offset)
    print('id, x, y, baseline, line, line error')
    print(np.column_stack([ids,x,y,pred,y-pred[:,1]])[hold])
assert np.isfinite(pred).all()
sse = ((y[:,None]-pred)**2).sum(axis=0)
print('n, SSE, RMSE',len(ids),sse,np.sqrt(sse/len(ids)))

x,y = np.loadtxt(data/"M54_penalty.csv",delimiter=",",skiprows=1).T
print('n, xx, xy',len(x),x@x,x@y)
for lam in (0,5,10,20):
    ridge = (x@y)/(x@x+lam)
    lasso = np.sign(x@y)*max(abs(x@y)-lam,0)/(x@x)
    for penalty,target in [(lambda v:v*v/2,ridge),(abs,lasso)]:
        opt = minimize_scalar(lambda v:sum((y-v*x)**2)/2 + lam*penalty(v))
        assert opt.success and abs(opt.x-target)<1e-6
    print(lam,ridge,lasso,'sklearn alpha ridge, lasso',lam,lam/len(x))
