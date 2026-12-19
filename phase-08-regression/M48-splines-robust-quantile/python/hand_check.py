"""Reproduce the two inputs and the hand calculation in M48."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M48_practice.csv")
# پاسخ سطر دوم
left = d.y.iloc[1]
# پاسخ سطر اول
right = d.y.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
