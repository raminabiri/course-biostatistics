"""Audit each component, including the contribution of non-events."""
import csv
from math import isclose
from pathlib import Path

with (Path(__file__).resolve().parents[1]/"data/M49_calibration.csv").open() as stream:
    rows = list(csv.DictReader(stream))
total = 0.
print("bin n p O E O-E observed_none expected_none event_term none_term sum")
for row in rows:
    n, p, o = (float(row[key]) for key in ("n","mean_prediction","observed"))
    assert n>0 and 0<p<1 and 0<=o<=n
    e = n*p
    a = (o-e)**2/e
    b = ((n-o)-(n-e))**2/(n-e)
    assert isclose(a+b,(o-e)**2/(n*p*(1-p)))
    print(row["bin"],n,p,o,e,o-e,n-o,n-e,a,b,a+b)
    total += a+b
print("total",total)
print("overall observed and expected",
      sum(int(row["observed"]) for row in rows),
      sum(int(row["n"])*float(row["mean_prediction"]) for row in rows))
