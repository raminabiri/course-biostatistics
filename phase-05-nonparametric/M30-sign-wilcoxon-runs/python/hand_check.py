"""Reproduce the two inputs and the hand calculation in M30."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/extended.csv")
# اندازهٔ پس
left = d.after.iloc[1]
# اندازهٔ پیش
right = d.before.iloc[1]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
