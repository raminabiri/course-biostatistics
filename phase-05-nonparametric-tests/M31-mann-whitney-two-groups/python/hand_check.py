"""Reproduce the two inputs and the hand calculation in M31."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/extended.csv")
# میانهٔ گروه نخست
left = d.groupby("group").value.median().iloc[0]
# میانهٔ گروه دوم
right = d.groupby("group").value.median().iloc[1]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
