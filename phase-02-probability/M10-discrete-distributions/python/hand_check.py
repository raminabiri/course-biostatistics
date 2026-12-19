"""Reproduce the two inputs and the hand calculation in M10."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M10_draws.csv")
# جمع ستون exactly_two
left = d.exactly_two.sum()
# شمار همهٔ برداشت‌ها
right = len(d)
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
