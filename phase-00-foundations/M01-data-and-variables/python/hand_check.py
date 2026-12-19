"""Reproduce the two inputs and the hand calculation in M01."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M01_first_steps.csv")
# جمع ستون age
left = d.age.sum()
# شمار پرونده‌ها
right = len(d)
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
