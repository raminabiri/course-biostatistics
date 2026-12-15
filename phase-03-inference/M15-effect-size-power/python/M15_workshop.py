import csv
from pathlib import Path
from statistics import mean, stdev, variance
from math import sqrt
from scipy.stats import binomtest, nct, t


def groups(name, column):
    # Keep both the group label and the original numerical values.
    data = {}
    with (Path(__file__).resolve().parents[1] / "data" / name).open() as stream:
        for row in csv.DictReader(stream):
            data.setdefault(row["group"], []).append(int(row[column]))
    return data


values = groups("measurements.csv", "value")
a = values["A"]
b = values["B"]
df = len(a)+len(b)-2
pooled = sqrt(((len(a)-1)*variance(a)+(len(b)-1)*variance(b))/df)
d = (mean(a)-mean(b))/pooled
g = d*(1-3/(4*df-1))
events = groups("events.csv", "event")
pa, pb = mean(events["A"]), mean(events["B"])
rd, rr, odds_ratio = pa-pb, pa/pb, (pa/(1-pa))/(pb/(1-pb))

def power(n, effect):
    df = 2*n - 2
    critical = t.ppf(.975, df)
    noncentrality = effect * sqrt(n/2)
    return nct.sf(critical, df, noncentrality) + nct.cdf(-critical, df, noncentrality)

n = next(n for n in range(2, 300) if power(n, d) >= .8)
assert n == 64 and power(n-1, d) < .8
print("L1:", d, g)
print("L2:", rd, rr, odds_ratio)
print("L3:", n, "per group; power =", power(n, d))
