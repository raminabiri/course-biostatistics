"""Reproduce the two inputs and the hand calculation in M40."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M40_practice.csv")
# نشانگر افقی فرد نخست
left = d.marker_x.iloc[0]
# میانگین نشانگر افقی
right = d.marker_x.mean()
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
