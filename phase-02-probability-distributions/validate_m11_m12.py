"""M11–M12 reproducible numerical checks and teaching datasets.
Run from phase folder: python validate_m11_m12.py --out generated_m11_m12
Requires numpy, scipy, matplotlib. All data synthetic.
"""
import argparse
import csv
from pathlib import Path
from math import sqrt, ceil
import numpy as np
from scipy.stats import norm, lognorm, expon, t, chi2, f, gamma
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,default=Path("generated_m11_m12"))
    out=parser.parse_args().out
    out.mkdir(parents=True,exist_ok=True)
    records=[]
    def check(label, actual, expected):
        assert np.isclose(actual, expected, rtol=2e-6, atol=1e-8), (label,actual,expected)
        records.append((label,float(actual),float(expected)))
    normal=norm(100,15)
    check("normal tail 130",normal.sf(130),.02275013195)
    check("normal central 1 SD",normal.cdf(115)-normal.cdf(85),.6826894921)
    check("normal asymmetric interval",normal.cdf(130)-normal.cdf(85),.8185946141)
    check("normal 95th quantile",normal.ppf(.95),124.6728044)
    check("normal rounded 100",normal.cdf(100.5)-normal.cdf(99.5),.02659122763)
    check("normal density center",normal.pdf(100),1/(15*sqrt(2*np.pi)))
    ln=lognorm(.5,scale=10)
    check("lognormal mean",ln.mean(),10*np.exp(.125))
    check("lognormal variance",ln.var(),(np.exp(.25)-1)*100*np.exp(.25))
    check("lognormal 95th quantile",ln.ppf(.95),22.760166085)
    check("lognormal tail 20",ln.sf(20),.0828285190)
    check("lognormal symmetric log tails",ln.cdf(5),ln.sf(20))
    check("exponential mean",expon.mean(scale=.5),.5)
    check("exponential variance",expon.var(scale=.5),.25)
    check("exponential survival 1h",expon.sf(1,scale=.5),np.exp(-2))
    check("exponential memoryless",expon.sf(1.5,scale=.5)/expon.sf(.5,scale=.5),np.exp(-2))
    check("t9 tail",t.sf(2,9),.03827641189)
    check("t9 q975",t.ppf(.975,9),2.2621571628)
    check("t9 variance",t.var(9),9/7)
    check("chi2 q95",chi2.ppf(.95,9),16.9189776046)
    check("chi2 variance",chi2.var(9),18)
    check("F q95",f.ppf(.95,4,10),3.478049691)
    check("F mean",f.mean(4,10),1.25)
    check("F variance",f.var(4,10),1.5625)
    check("F reciprocal",f.sf(2,4,10),f.cdf(.5,10,4))
    check("t squared",t.cdf(2,9)-t.cdf(-2,9),f.cdf(4,1,9))
    m=np.array([2,4,4,6])
    check("exact sampling mean",m.mean(),4)
    check("exact sampling variance",m.var(ddof=0),2)
    check("sample variance n-1",np.var([2,4,6,8],ddof=1),20/3)
    check("sample mean SE",np.std([2,4,6,8],ddof=1)/2,sqrt(20/3)/2)
    check("SE independent",10/sqrt(25),2)
    check("SE paired",sqrt((100+100-160)/25),sqrt(40)/5)
    check("FPC SE N100 n50",10/sqrt(50)*sqrt(50/99),10/sqrt(99))
    check("cluster DEFF",1+4*.2,1.8)
    check("cluster SE",10*sqrt(1.8/50),1.897366596)
    check("sample size half-width",ceil((1.96*10/2)**2),97)
    check("gamma exact n30",gamma.sf(12,30,scale=10/30),.1378876010)
    check("gamma exact n100",gamma.sf(12,100,scale=.1),.02786373989)
    check("normal approximate n30",norm.sf(12,10,10/sqrt(30)),.1366608391)
    check("normal approximate n100",norm.sf(12,10,1),.02275013195)
    check("rare binomial zero",.99**30,.7397003734)
    check("Monte Carlo SE",sqrt(.05*.95/10000),.00217944947)
    with (out/"validation.csv").open("w",newline="") as file:
        w=csv.writer(file); w.writerow(["check","actual","expected"]); w.writerows(records)
    rng=np.random.default_rng(20261230)
    B=500
    ns=[1,5,30,100]
    means=np.column_stack([rng.exponential(10,(B,n)).mean(axis=1) for n in ns])
    np.savetxt(out/"sample_means.csv",means,delimiter=",",fmt="%.8f",header="mean_n1,mean_n5,mean_n30,mean_n100",comments="")
    summaries=[]
    for j,n in enumerate(ns):
        summaries.append((n,B,means[:,j].mean(),means[:,j].std(ddof=1),10/sqrt(n),float((means[:,j]>12).mean()),gamma.sf(12,n,scale=10/n),norm.sf(12,10,10/sqrt(n))))
    with (out/"simulation_summary.csv").open("w",newline="") as file:
        w=csv.writer(file); w.writerow(["n","B","observed_mean","observed_sd","theoretical_se","empirical_tail","exact_tail","normal_tail"]); w.writerows(summaries)
    fig,ax=plt.subplots(2,3,figsize=(11,6))
    specs=[(normal,np.linspace(40,160,301),"Normal (100,15)"),(ln,np.linspace(.1,40,301),"Lognormal (median 10, s=.5)"),(expon(scale=.5),np.linspace(0,3,301),"Exponential (rate 2)"),(t(9),np.linspace(-5,5,301),"t (df=9)"),(chi2(9),np.linspace(.01,30,301),"Chi-square (df=9)"),(f(4,10),np.linspace(.01,6,301),"F (df=4,10)")]
    for a,(d,x,label) in zip(ax.ravel(),specs):
        a.plot(x,d.pdf(x)); a.set(title=label,xlabel="x",ylabel="Density")
    fig.tight_layout(); fig.savefig(out/"continuous_pdf.svg"); plt.close(fig)
    fig,axs=plt.subplots(1,4,figsize=(12,3),sharex=True,sharey=True)
    zgrid=np.linspace(-4,4,301)
    for j,(a,n) in enumerate(zip(axs,ns)):
        z=(means[:,j]-10)/(10/sqrt(n))
        a.hist(z,bins=np.linspace(-4,4,25),density=False,weights=np.ones(B)/B/(8/24),alpha=.6)
        a.plot(zgrid,norm.pdf(zgrid),color="black")
        a.set(title=f"n={n}",xlabel="Standardized mean",xlim=(-4,4))
    axs[0].set_ylabel("Density (full B denominator)")
    fig.tight_layout(); fig.savefig(out/"clt_standardized.svg"); plt.close(fig)
    fig,axs=plt.subplots(1,2,figsize=(8,4))
    x=rng.normal(100,15,100); y=rng.lognormal(np.log(10),.5,100)
    z=norm.ppf((np.arange(1,101)-.5)/100)
    for a,v,title in zip(axs,[x,y],["Normal sample","Lognormal raw sample"]):
        v=np.sort(v); fit=np.polyfit(z,v,1)
        a.scatter(z,v,s=8); a.plot(z,np.polyval(fit,z),color="black")
        a.set(title=title,xlabel="Normal theoretical quantile",ylabel="Observed quantile")
    fig.tight_layout(); fig.savefig(out/"qq_comparison.svg"); plt.close(fig)
    print(f"PASS: {len(records)} numerical assertions")
    for row in summaries: print(row)

if __name__=="__main__":
    main()
