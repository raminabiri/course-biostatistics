"""Reproduce the two inputs and the hand calculation in M29."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/means.csv")
# میانگین روش تازه
left = d.loc[d.group_id==1, "value"].mean()
# میانگین مرجع
right = d.loc[d.group_id==0, "value"].mean()
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
