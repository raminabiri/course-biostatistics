"""Reproduce the two inputs and the hand calculation in M09."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M09_individuals.csv")
# شمار مثبت‌های هم‌زمان در آزمون و مرجع
left = ((d.test=="positive") & (d.reference=="positive") & (d.population=="baseline")).sum()
# شمار آزمون‌های مثبت
right = ((d.test=="positive") & (d.population=="baseline")).sum()
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
