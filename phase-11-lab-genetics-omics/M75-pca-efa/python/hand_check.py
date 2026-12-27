"""Reproduce the two inputs and the hand calculation in M75."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M75_L1.csv")
# خستگی نخستین فرد
left = d.fatigue.iloc[0]
# میانگین خستگی نمونه
right = d.fatigue.mean()
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
