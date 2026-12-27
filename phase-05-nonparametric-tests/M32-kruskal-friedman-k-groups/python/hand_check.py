"""Reproduce the two inputs and the hand calculation in M32."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/blocked_wide.csv")
# خوانش ستون t3
left = d.t3.iloc[0]
# خوانش ستون t1
right = d.t1.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
