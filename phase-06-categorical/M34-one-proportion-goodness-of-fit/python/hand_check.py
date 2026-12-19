"""Reproduce the two inputs and the hand calculation in M34."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M34_practice.csv")
# شمار کدهای یک
left = d.on_time.sum()
# شمار سطرهای ثبت‌شده
right = len(d)
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
