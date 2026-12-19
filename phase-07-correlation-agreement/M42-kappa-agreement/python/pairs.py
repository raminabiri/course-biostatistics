"""Audit agreement with the same case as the sampling unit."""
from pathlib import Path
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parents[1]/'data'
two = pd.read_csv(root/'M42_two.csv')
assert two.id.is_unique and not two.isna().any().any()
t = pd.crosstab(two.rater_a,two.rater_b)
print(t)
n = len(two)
row = t.sum(axis=1).to_numpy()
col = t.sum(axis=0).to_numpy()
expected = row * col / n
print("n, rows, columns, diagonal expected",n,row,col,expected)
actual = np.trace(t)
print("actual, excess, room, kappa",actual,actual-expected.sum(),
      n-expected.sum(),(actual-expected.sum())/(n-expected.sum()))
gap = (two.rater_a-two.rater_b).abs()
print("gap counts",gap.value_counts().sort_index().to_dict())
print("linear agreement credits",sum(1-gap/2))
print("quadratic agreement credits",sum(1-(gap/2)**2))
many = pd.read_csv(root/'M42_multiple.csv')
print("three-rater file, pairwise agreement")
for x,y in [('a','b'),('a','c'),('b','c')]:
    print(x,y,(many['rater_'+x]==many['rater_'+y]).sum(),len(many))
