"""Reproduce the two-species contrast and omnibus comparison."""
from pathlib import Path
import pandas as pd
from scipy import stats

data = pd.read_csv(Path(__file__).resolve().parents[1]/'data/iris.csv')
groups = data.groupby('species').sepal_length
print(groups.agg(['count','mean','std']))
a,b,c = (groups.get_group('Iris-'+s) for s in ('setosa','versicolor','virginica'))
fit = stats.ttest_ind(a,b,equal_var=False)
print('setosa - versicolor',a.mean()-b.mean(),fit,fit.confidence_interval())
print('all species',stats.f_oneway(a,b,c))
