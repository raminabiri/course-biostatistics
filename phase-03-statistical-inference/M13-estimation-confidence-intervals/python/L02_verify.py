"""Numerical acceptance checks for lesson 13.2."""
from pathlib import Path
import csv
import numpy as np
from scipy.stats import binomtest, binom, norm

DATA=Path(__file__).resolve().parents[1]/"data"
def intervals(x,n):
    p=x/n
    h=norm.ppf(.975)*np.sqrt(p*(1-p)/n)
    obj=binomtest(x,n)
    return np.array([(p-h,p+h),tuple(obj.proportion_ci(method="wilson")),tuple(obj.proportion_ci(method="exact"))])
with (DATA/"events.csv").open(newline="") as stream:
    raw=list(csv.DictReader(stream))
assert len(raw)==20 and len({r["id"] for r in raw})==20
assert {r["event"] for r in raw}=={"0","1"}
assert sum(int(r["event"]) for r in raw)==2
expected={
 "small":[[-.031478,.231478],[.027866,.301034],[.012349,.316983]],
 "zero":[[0,0],[0,.161125],[0,.168433]],
 "all":[[1,1],[.838875,1],[.831567,1]],
 "larger":[[.041201,.158799],[.055229,.174366],[.049005,.176223]]
}
with (DATA/"L02_binomial_scenarios.csv").open(newline="") as stream:
    for r in csv.DictReader(stream):
        result=intervals(int(r["events"]),int(r["n"]))
        np.testing.assert_allclose(result,expected[r["scenario"]],atol=1e-6,rtol=0)
        print(r["scenario"],result.tolist())
p=.05;n=20
coverage=np.zeros(3)
for x in range(n+1):
    bounds=intervals(x,n)
    coverage += ((bounds[:,0]<=p)&(p<=bounds[:,1]))*binom.pmf(x,n,p)
np.testing.assert_allclose(coverage,[.638940,.924516,.984098],atol=1e-6,rtol=0)
print("Coverage Wald, Wilson, CP:",coverage.tolist())
assert 1-.05**(1/299)<.01 and 1-.05**(1/298)>=.01
print("PASS: numerical assertions and exact enumeration")
