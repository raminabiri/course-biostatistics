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
events = groups("events.csv", "event")["A"]
n1, n2 = len(a), len(b)
v1, v2 = variance(a)/n1, variance(b)/n2
mean_ci = t.interval(.95, n1-1, loc=mean(a), scale=sqrt(v1))
test = binomtest(sum(events), len(events))
exact = test.proportion_ci(method="exact")
wilson = test.proportion_ci(method="wilson")
df = (v1 + v2)**2 / (v1**2/(n1-1) + v2**2/(n2-1))
diff_ci = t.interval(.95, df, loc=mean(a)-mean(b), scale=sqrt(v1+v2))
assert abs(mean_ci[0] - 45.87) < .01
assert abs(exact.high - .317) < .001
assert abs(diff_ci[1] - 9.41) < .02
print("L1:", mean_ci)
print("L2:", exact, wilson)
print("L3:", diff_ci)
