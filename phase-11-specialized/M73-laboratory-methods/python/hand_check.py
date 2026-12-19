"""Reproduce the two inputs and the hand calculation in M73."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M73_L1.csv")
# سیگنال دوم
left = d.signal.iloc[1]
# سیگنال نخست
right = d.signal.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
