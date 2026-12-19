"""Reproduce the two inputs and the hand calculation in M62."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M62_missing.csv")
# شمار خانه‌های خالی y
left = d.y.isna().sum()
# شمار همهٔ افراد
right = len(d)
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
