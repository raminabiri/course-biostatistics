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
ref = 50
sd, n = stdev(a), len(a)
average = mean(a)
df = n-1
se = sd / sqrt(n)
stat = (average-ref) / se
right = t.sf(stat, df)
two = 2 * t.sf(abs(stat), df)
h = t.ppf(.975, df) * se
lo, hi = average-ref-h, average-ref+h
assert abs(two-.05694)<.0001 and lo < 0 < hi
print("L1:", stat, df)
print("L2:", right, two)
print("L3:", lo, hi)
