"""Reproduce the two inputs and the hand calculation in M43."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M43_methods.csv")
# خوانش B
left = d.method_b.iloc[0]
# خوانش A
right = d.method_a.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
