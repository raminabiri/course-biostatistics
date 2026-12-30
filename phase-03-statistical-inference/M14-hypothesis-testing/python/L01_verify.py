"""Acceptance checks for direction, transformations and paired inference."""
from pathlib import Path
import csv
from scipy import stats
import numpy as np
DATA=Path(__file__).resolve().parents[1]/"data"
def read(name):
    with (DATA/name).open(newline="") as stream:
        return list(csv.DictReader(stream))
r=read("measurements.csv")
assert len({x["id"] for x in r})==len(r)==25
x=np.array([float(i["value"]) for i in r if i["group"]=="A"])
np.testing.assert_allclose([len(x),x.mean(),x.std(ddof=1)],[25,54,10])
def run(x,mu):
    return [stats.ttest_1samp(x,mu,alternative=s) for s in ("greater","less","two-sided")]
a=run(x,50); b=run(x+50,100); c=run(100-x,50)
np.testing.assert_allclose([y.statistic for y in a],[2,2,2])
np.testing.assert_allclose([y.pvalue for y in a],[.028469925,.971530075,.056939850],atol=1e-9,rtol=0)
np.testing.assert_allclose([y.pvalue for y in b],[y.pvalue for y in a])
np.testing.assert_allclose([y.statistic for y in c],[-2,-2,-2])
np.testing.assert_allclose([y.pvalue for y in c],[a[1].pvalue,a[0].pvalue,a[2].pvalue])
print("Original:",a,"shifted:",b,"reflected:",c)
r=read("L01_paired_ct.csv"); assert len({i["id"] for i in r})==len(r)==6
u=np.array([float(i["before"]) for i in r]);v=np.array([float(i["after"]) for i in r])
z=stats.ttest_rel(u,v,alternative="greater")
np.testing.assert_allclose([z.statistic,z.df,z.pvalue],[3.050851079,5,.014198363],atol=1e-9,rtol=0)
np.testing.assert_allclose(stats.ttest_rel(u,v).pvalue,.028396725,atol=1e-9,rtol=0)
print("Paired:",z)
np.testing.assert_allclose(2*stats.t.sf(stats.t.ppf(.95,24),24),.1)
print("PASS: numerical assertions and post-selection error calculation")
