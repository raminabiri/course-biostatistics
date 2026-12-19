"""Reproduce the two inputs and the hand calculation in M65."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M65_L1.csv")
# پاسخ گروه تیمار
left = d.treated.iloc[1]
# پاسخ گروه مقایسه
right = d.control.iloc[1]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
