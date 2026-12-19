"""Reproduce the two inputs and the hand calculation in M76."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M76_L1.csv")
# بار گویهٔ نخست
left = d.loading_i.iloc[0]
# بار گویهٔ دوم
right = d.loading_j.iloc[0]
result = left * right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
