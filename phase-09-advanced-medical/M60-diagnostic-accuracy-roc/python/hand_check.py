"""Reproduce the two inputs and the hand calculation in M60."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M60_table.csv")
# تعداد مثبت درست
left = d.loc[(d.reference==1)&(d.test==1),"count"].sum()
# کل موارد مرجع مثبت
right = d.loc[d.reference==1,"count"].sum()
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
