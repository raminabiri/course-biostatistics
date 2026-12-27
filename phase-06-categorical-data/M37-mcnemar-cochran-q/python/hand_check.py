"""Reproduce the two inputs and the hand calculation in M37."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M37_repeated.csv")
# شمار تغییر صفر به یک
left = ((d.t0==0)&(d.t1==1)).sum()
# شمار تغییر یک به صفر
right = ((d.t0==1)&(d.t1==0)).sum()
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
