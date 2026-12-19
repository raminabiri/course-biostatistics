"""Reproduce the two inputs and the hand calculation in M81."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M81_L1.csv")
# احتمال پیش‌بینی
left = d.p.iloc[0]
# برچسب رخداد
right = d.y.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
