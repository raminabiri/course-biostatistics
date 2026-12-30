from pathlib import Path
import csv
import numpy as np
from scipy import stats
DATA=Path(__file__).resolve().parents[1]/"data"
def read(name):
    with (DATA/name).open(newline="") as s:
        return list(csv.DictReader(s))
a=read("measurements.csv")
b=read("L01_direction.csv")
sets=[([float(r["value"]) for r in a],50,"greater"),([float(r["ct"]) for r in b if r["ct"]!=""],20,"two-sided"),([float(r["logcfu"]) for r in b],8,"less")]
expected=[(.028469924968295864,.9715300750317042,.05693984993659173),(.11509982054024945,.8849001794597505,.2301996410804989),(.9466272388224539,.05337276117754612,.10674552235509224)]
for i,((x,mu,main),want) in enumerate(zip(sets,expected),1):
    m=np.mean(x); n=len(x); se=stats.sem(x); t=(m-mu)/se; df=n-1
    results=[stats.ttest_1samp(x,mu,alternative=alt) for alt in ["greater","less","two-sided"]]
    ps=[r.pvalue for r in results]
    np.testing.assert_allclose(ps,want,atol=1e-10)
    np.testing.assert_allclose(ps,[stats.t.sf(t,df),stats.t.cdf(t,df),2*stats.t.sf(abs(t),df)],atol=1e-10)
    c=stats.t.ppf(.95,df)
    np.testing.assert_allclose(results[0].confidence_interval().low,m-c*se,atol=1e-10)
    np.testing.assert_allclose(results[1].confidence_interval().high,m+c*se,atol=1e-10)
    print(i, "primary",main,"t",t,"df",df,"P",ps,"CI",results[2].confidence_interval())
print("PASS: numerical assertions for directional tests and CI")
