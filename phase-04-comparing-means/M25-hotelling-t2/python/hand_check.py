"""Reproduce the two inputs and the hand calculation in M25."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/practice.csv")
# ستون y در سطر نخست
left = d.y.iloc[0]
# ستون y0 در همان سطر
right = d.y0.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
