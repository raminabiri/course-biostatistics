"""Reproduce the two inputs and the hand calculation in M47."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M47_practice.csv")
# امتیاز کنونی
left = d.score.iloc[0]
# امتیاز پیشین
right = d.prior.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
