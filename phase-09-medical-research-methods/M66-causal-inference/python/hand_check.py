"""Reproduce the two inputs and the hand calculation in M66."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M66_L1.csv")
# میانگین تیمار در لایهٔ نخست
left = d.treated_mean.iloc[0]
# میانگین مقایسه در همان لایه
right = d.control_mean.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
