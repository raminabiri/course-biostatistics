"""Reproduce the two inputs and the hand calculation in M54."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M54_cv.csv")
# شمار تمام سطرها
left = len(d)
# اندازهٔ بخش کنارگذاشته‌شده
right = (d.fold==d.fold.iloc[0]).sum()
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
