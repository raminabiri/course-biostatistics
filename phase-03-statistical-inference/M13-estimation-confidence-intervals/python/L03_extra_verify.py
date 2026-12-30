from pathlib import Path
import csv
import numpy as np
from scipy import stats
DATA=Path(__file__).resolve().parents[1]/"data"
def read(name):
    with (DATA/name).open(newline="") as f:
        return list(csv.DictReader(f))
raw=read("measurements.csv")
assert len({r["id"] for r in raw})==len(raw)
a,b=[np.array([float(r["value"]) for r in raw if r["group"]==g]) for g in ("A","B")]
w=stats.ttest_ind(a,b,equal_var=False)
va=a.var(ddof=1)/len(a); vb=b.var(ddof=1)/len(b)
df=(va+vb)**2/(va**2/(len(a)-1)+vb**2/(len(b)-1))
se=np.sqrt(va+vb); diff=a.mean()-b.mean()
c=stats.t.ppf(.975,df)
beta=stats.beta.ppf(.05,df/2,.5)
np.testing.assert_allclose(c,np.sqrt(df*(1-beta)/beta),atol=1e-10)
np.testing.assert_allclose(w.pvalue,stats.beta.cdf(df/(df+(diff/se)**2),df/2,.5),atol=1e-10)
np.testing.assert_allclose(w.confidence_interval(),[diff-c*se,diff+c*se],atol=1e-10)
np.testing.assert_allclose(w.confidence_interval(),[-1.4113572533946215,9.411357253394621],atol=1e-8)
print("Welch",diff,se,df,w,w.confidence_interval())
raw=read("L03_paired.csv")
assert len({r["id"] for r in raw})==6
a,b=[np.array([float(r[k]) for r in raw]) for k in ("before","after")]
d=a-b
r=stats.ttest_rel(a,b)
np.testing.assert_allclose(r.confidence_interval(),stats.ttest_1samp(d,0).confidence_interval())
np.testing.assert_allclose(r.confidence_interval(),[.12271245694527111,3.877287543054729],atol=1e-8)
print("paired",d.tolist(),r,r.confidence_interval(),"dz",d.mean()/d.std(ddof=1))
def newcombe(x,n,y,m):
    p=x/n; q=y/m
    l,u=stats.binomtest(x,n).proportion_ci(method="wilson")
    L,U=stats.binomtest(y,m).proportion_ci(method="wilson")
    rd=p-q
    return np.array([rd-np.hypot(p-l,U-q),rd+np.hypot(u-p,q-L)])
raw=read("L03_binary.csv")
assert [r["group"] for r in raw]==["A","B"]
(x,n),(y,m)=[(int(r["positive"]),int(r["total"])) for r in raw]
ci=newcombe(x,n,y,m)
np.testing.assert_allclose(ci,[-.02024936215301336,.2167343540177859],atol=1e-8)
np.testing.assert_allclose(newcombe(y,m,x,n),-ci[::-1],atol=1e-12)
np.testing.assert_allclose(newcombe(0,20,0,20),[-.16112515805281935,.16112515805281935],atol=1e-8)
np.testing.assert_allclose(newcombe(2,20,1,25),[-.11136229537435871,.26370857704968886],atol=1e-8)
wald=(x/n-y/m)+np.array([-1,1])*stats.norm.ppf(.975)*np.sqrt((x/n)*(1-x/n)/n+(y/m)*(1-y/m)/m)
print("Newcombe",ci,"Wald",wald,"Fisher",stats.fisher_exact([[x,n-x],[y,m-y]]).pvalue)
print("PASS: numerical checks")
