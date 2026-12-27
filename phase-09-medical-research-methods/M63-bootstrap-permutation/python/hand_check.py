"""Reproduce the two inputs and the hand calculation in M63."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M63_allocations.csv")
# فراوانی همان جمع در جدول
left = (d.sum_a==d.sum_a.iloc[0]).sum()
# تعداد تخصیص‌ها
right = len(d)
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
