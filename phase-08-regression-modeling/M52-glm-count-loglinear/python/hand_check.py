"""Reproduce the two inputs and the hand calculation in M52."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M52_counts.csv")
# سطرهای بدون رخداد
left = (d.events==0).sum()
# کل سطرهای دارای پیگیری
right = len(d)
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
