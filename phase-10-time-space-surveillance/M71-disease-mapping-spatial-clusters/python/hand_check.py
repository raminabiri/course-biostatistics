"""Reproduce the two inputs and the hand calculation in M71."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M71_L1.csv")
# شمار ثبت‌شده
left = d.observed.iloc[-1]
# شمار مورد انتظار
right = d.expected.iloc[-1]
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
