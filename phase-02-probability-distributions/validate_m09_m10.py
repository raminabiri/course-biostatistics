"""Phase 02 (M09-M10) reproducible validation and teaching plots.
Run: python validate_m09_m10.py --out generated_m09_m10
Dependencies: numpy, scipy, matplotlib. All data synthetic.
"""
import argparse
import csv
from math import comb, sqrt
from pathlib import Path
import numpy as np
from scipy.stats import binom, poisson, nbinom, hypergeom
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("generated_m09_m10"))
    out = parser.parse_args().out
    out.mkdir(parents=True, exist_ok=True)
    records = []
    def check(label, actual, expected):
        assert np.isclose(actual, expected, rtol=1e-8, atol=1e-10), (label, actual, expected)
        records.append((label, float(actual), float(expected)))
    tp, fn, fp, tn = 90, 10, 90, 810
    n = tp + fn + fp + tn
    check("M09 union", (tp+fn+fp)/n, .19)
    check("M09 exclusive", (fn+fp)/n, .1)
    check("M09 sensitivity", tp/(tp+fn), .9)
    check("M09 specificity", tn/(fp+tn), .9)
    check("M09 PPV", tp/(tp+fp), .5)
    check("M09 NPV", tn/(tn+fn), 81/82)
    check("M09 rare PPV", .009/(.009+.099), 1/12)
    check("M09 improved specificity PPV", .009/(.009+.0099), 90/189)
    check("M09 conditional independence marginal joint", .1*.81+.9*.01, .09)
    check("M09 total probability", .2*.4+.8*.05, .12)
    check("M09 posterior serial positives", (9**2/9)/(1+9**2/9), .9)
    check("M09 without replacement", comb(7,2)/comb(10,2), 21/45)
    d = binom(5,.2)
    check("M10 binomial mass", d.pmf(2), .2048)
    check("M10 binomial CDF", d.cdf(2), .94208)
    check("M10 binomial tail", d.sf(1), .26272)
    check("M10 binomial quantile", d.ppf(.95), 3)
    check("M10 binomial mean", d.mean(), 1)
    check("M10 binomial variance", d.var(), .8)
    d = poisson(2)
    check("M10 Poisson mass", d.pmf(2), 2*np.exp(-2))
    check("M10 Poisson tail", d.sf(2), 1-5*np.exp(-2))
    check("M10 Poisson variance", d.var(), 2)
    d = nbinom(2,.5)
    check("M10 NB mass", d.pmf(1), .25)
    check("M10 NB CDF", d.cdf(1), .5)
    check("M10 NB mean", d.mean(), 2)
    check("M10 NB variance", d.var(), 4)
    d = hypergeom(10,3,4)
    check("M10 hypergeom mass", d.pmf(2), .3)
    check("M10 hypergeom CDF", d.cdf(2), 203/210)
    check("M10 hypergeom tail", d.sf(0), 5/6)
    check("M10 hypergeom mean", d.mean(), 1.2)
    check("M10 hypergeom variance", d.var(), .56)
    with (out/"validation.csv").open("w", newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["check", "actual", "expected"])
        writer.writerows(records)
    rng = np.random.default_rng(20261230)
    x = (rng.random(10000) < .18).astype(int)
    running = np.cumsum(x)/np.arange(1,len(x)+1)
    with (out/"empirical_frequency.csv").open("w", newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["n","observed","theoretical","theoretical_sd"])
        for n in (100,400,1000,10000):
            writer.writerow([n,running[n-1],.18,sqrt(.18*.82/n)])
    fig,ax=plt.subplots(figsize=(7,4))
    ax.plot(np.arange(1,len(x)+1),running,label="Simulated cumulative proportion")
    ax.axhline(.18,color="black",linestyle="--",label="Model p=0.18")
    ax.set(xscale="log",xlabel="Number of independent draws",ylabel="Relative frequency")
    ax.legend()
    fig.tight_layout()
    fig.savefig(out/"empirical_frequency.png",dpi=150)
    fig.savefig(out/"empirical_frequency.svg")
    plt.close(fig)
    fig,axs=plt.subplots(2,2,figsize=(9,6))
    for ax, dist, k, title in [
        (axs[0,0],binom(5,.2),np.arange(6),"Binomial n=5 p=.2"),
        (axs[0,1],poisson(2),np.arange(16),"Poisson lambda=2"),
        (axs[1,0],nbinom(2,.5),np.arange(16),"Neg. binomial r=2 p=.5"),
        (axs[1,1],hypergeom(10,3,4),np.arange(5),"Hypergeom N=10 K=3 n=4")]:
        ax.bar(k,dist.pmf(k))
        ax.set(title=title,xlabel="Count",ylabel="Probability mass")
    fig.tight_layout()
    fig.savefig(out/"discrete_pmf.png",dpi=150)
    fig.savefig(out/"discrete_pmf.svg")
    plt.close(fig)
    print(f"PASS: {len(records)} numerical assertions")
    print("Cumulative frequencies:", [(n, running[n-1]) for n in (100,1000,10000)])
if __name__ == "__main__":
    main()
