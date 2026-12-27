"""Reproduce the two inputs and the hand calculation in M72."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M72_L1.csv")
# شمار هفتهٔ بعد
left = d.requests.iloc[1]
# شمار هفتهٔ آغاز
right = d.requests.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
