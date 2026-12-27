"""Reproduce the two inputs and the hand calculation in M64."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M64_densities.csv")
# موقعیت دوم پارامتر
left = d.probability.iloc[1]
# موقعیت اول پارامتر
right = d.probability.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
