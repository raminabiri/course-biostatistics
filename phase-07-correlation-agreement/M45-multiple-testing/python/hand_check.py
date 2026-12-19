"""Reproduce the two inputs and the hand calculation in M45."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M45_pvalues.csv")
# کوچک‌ترین مقدار خام
left = d.p_raw.min()
# شمار آزمون‌های خانواده
right = len(d)
result = left * right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
