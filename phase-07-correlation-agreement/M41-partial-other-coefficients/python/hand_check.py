"""Reproduce the two inputs and the hand calculation in M41."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M41_practice.csv")
# مقدار نشانگر دوم در سطر نخست
left = d.marker_y.iloc[0]
# میانگین نشانگر دوم
right = d.marker_y.mean()
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
