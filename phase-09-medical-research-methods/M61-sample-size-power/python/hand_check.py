"""Reproduce the two inputs and the hand calculation in M61."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M61_design.csv")
# تفاوت هدف
left = d.difference.iloc[0]
# انحراف معیار مفروض
right = d.sd.iloc[0]
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
