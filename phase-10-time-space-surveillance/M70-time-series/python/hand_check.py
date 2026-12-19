"""Reproduce the two inputs and the hand calculation in M70."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M70_L1.csv")
# اولین زمان انتظار پس از شروع
left = d.loc[d.post==1,"wait"].iloc[0]
# آخرین زمان انتظار پیش از شروع
right = d.loc[d.post==0,"wait"].iloc[-1]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
