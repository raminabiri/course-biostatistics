"""Reproduce the two inputs and the hand calculation in M42."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M42_multiple.csv")
# شمار سطرهای با دو کد برابر
left = (d.rater_a==d.rater_b).sum()
# شمار سطرهای ارزیابی‌شده
right = len(d)
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
