"""Reproduce the geometry behind the one-sample and paired contrasts."""
from pathlib import Path
import numpy as np
x=np.loadtxt(Path(__file__).resolve().parents[1]/'data/practice.csv',delimiter=',',skiprows=1)
a=x[x[:,0]==0,4:6]
s=np.cov(a.T)
delta=a.mean(axis=0)-[47,27]
u=np.linalg.solve(s,delta)
print('n, center, delta',len(a),a.mean(axis=0),delta)
print('covariance',s,'determinant',np.linalg.det(s))
print('weights, squared distance, T2',u,delta@u,len(a)*delta@u)
print('mean difference A1-A0',x[x[:,0]==1,4:6].mean(axis=0)-a.mean(axis=0))
d=x[:,4:6]-x[:,6:8]
print('first paired change, mean',d[0],d.mean(axis=0))
