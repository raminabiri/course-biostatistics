"""Reproduce the two inputs and the hand calculation in M74."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M74_L1.csv")
# کران بالای رکورد
left = d.upper.iloc[1]
# کران پایین همان رکورد
right = d.lower.iloc[1]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
