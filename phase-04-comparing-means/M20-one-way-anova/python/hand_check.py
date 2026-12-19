"""Reproduce the two inputs and the hand calculation in M20."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/practice.csv")
# بیشترین میانگین گروهی
left = d.groupby("group").value.mean().max()
# کمترین میانگین گروهی
right = d.groupby("group").value.mean().min()
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
