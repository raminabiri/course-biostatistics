import csv, math, statistics as s
from scipy.stats import ttest_ind,t
from pathlib import Path
import scipy,sys
def eq(a,b): assert math.isclose(a,b,abs_tol=1e-8), (a,b)
def read(n):
    with open(Path(__file__).resolve().parents[1]/"data"/f"M73_L{n}.csv") as f: return list(csv.DictReader(f))
d=read(1); x=[float(r["x"]) for r in d]; y=[float(r["signal"]) for r in d]
b,a=s.linear_regression(x,y); eq(a,2); eq(b,3); eq((12.5-a)/b,3.5); eq(3.3*.3/b,.33); eq(10*.3/b,1); eq(s.stdev([9.8,10,10.2]),.2)
print("L1",a,b,(12.5-a)/b,3.3*.3/b,10*.3/b)
print("SE inverse",*[math.sqrt(.01*(1/m+1/6+1/17.5)) for m in [1,4]])
d=read(2); ts=[float(r["hour"]) for r in d]; cs=[float(r["conc"]) for r in d]; auc=sum((v-u)*(a+b)/2 for u,v,a,b in zip(ts,ts[1:],cs,cs[1:])); lam=-s.linear_regression(ts[-3:],[math.log(c) for c in cs[-3:]]).slope
mixed=4+7/math.log(2); inf=auc+cs[-1]/lam; eq(auc,14.5); eq(lam,math.log(2)); eq(inf,15.942695040888963)
print("L2",max(cs),ts[cs.index(max(cs))],auc,mixed,lam,math.log(2)/lam,inf,100*(cs[-1]/lam)/inf,80/inf,80/inf/lam)
d=read(3); a=[float(r["target"])-float(r["reference"]) for r in d if r["group"]=="control"]; b=[float(r["target"])-float(r["reference"]) for r in d if r["group"]=="comparison"]; diff=s.mean(b)-s.mean(a); res=ttest_ind(b,a,equal_var=False); se=math.sqrt(s.variance(a)/len(a)+s.variance(b)/len(b)); margin=t.ppf(.975,4)*se; eq(diff,-2); eq(2**(-diff),4); eq(res.pvalue,.07048399691021993); eq(res.df,4)
print("L3",diff,2**(-diff),res.statistic,res.pvalue,res.df,(diff-margin,diff+margin),(2**(-diff-margin),2**(-diff+margin)))
print("PASS",sys.version.split()[0],scipy.__version__)
