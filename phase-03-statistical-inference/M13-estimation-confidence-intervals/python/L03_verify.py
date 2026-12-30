"""Numerical acceptance checks for lesson 13.3."""
from pathlib import Path
import csv
import numpy as np
from scipy import stats
DATA=Path(__file__).resolve().parents[1]/"data"
def read(name):
    with (DATA/name).open(newline="") as stream:
        return list(csv.DictReader(stream))
r=read("measurements.csv")
assert len({x["id"] for x in r})==len(r)==45
a=np.array([float(x["value"]) for x in r if x["group"]=="A"])
b=np.array([float(x["value"]) for x in r if x["group"]=="B"])
assert (len(a),len(b))==(25,20)
v=a.var(ddof=1)/len(a);w=b.var(ddof=1)/len(b)
df=(v+w)**2/(v*v/(len(a)-1)+w*w/(len(b)-1))
ci=stats.ttest_ind(a,b,equal_var=False).confidence_interval()
np.testing.assert_allclose([a.mean()-b.mean(),np.sqrt(v+w),df,*ci],[4,2.683282,42.998836,-1.411357,9.411357],atol=1e-6,rtol=0)
print("Welch:",df,ci)
print("Excel truncated-df approximation:",stats.t.interval(.95,int(df),loc=a.mean()-b.mean(),scale=np.sqrt(v+w)))
pairs=read("L03_pairs.csv")
assert len({x["isolate"] for x in pairs})==len(pairs)==6
u=np.array([float(x["before"]) for x in pairs]); z=np.array([float(x["after"]) for x in pairs])
ci=stats.ttest_rel(u,z).confidence_interval()
np.testing.assert_allclose([*(u-z),(u-z).mean(),(u-z).std(ddof=1),*ci],[3,1,4,4,2,5,3.166667,1.471960,1.621939,4.711394],atol=1e-6,rtol=0)
print("Paired:",ci)
expected={"moderate":[.1,-.020249,.216734,-.019220,.219220],"boundary":[-.15,-.360419,.038396,-.306491,.006491]}
for x in read("L03_risk.csv"):
    k,n,j,m=[int(x[key]) for key in ("eventsA","nA","eventsB","nB")]
    p=k/n;q=j/m;d=p-q
    a=stats.binomtest(k,n).proportion_ci(method="wilson")
    b=stats.binomtest(j,m).proportion_ci(method="wilson")
    h=stats.norm.ppf(.975)*np.sqrt(p*(1-p)/n+q*(1-q)/m)
    result=[d,d-np.hypot(p-a.low,b.high-q),d+np.hypot(a.high-p,q-b.low),d-h,d+h]
    np.testing.assert_allclose(result,expected[x["scenario"]],atol=1e-6,rtol=0)
    print(x["scenario"],result)
print("PASS: numerical assertions")
