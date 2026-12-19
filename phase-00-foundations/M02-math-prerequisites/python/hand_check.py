"""Reproduce the two inputs and the hand calculation in M02."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M02_clinic.csv")
# شمار سن‌های بزرگ‌تر از ۴۰
left = d.age.gt(40).sum()
# شمار سطرهای فایل کامل
right = len(d)
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
