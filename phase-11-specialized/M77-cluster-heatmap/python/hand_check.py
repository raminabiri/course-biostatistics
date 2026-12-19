"""Reproduce the two inputs and the hand calculation in M77."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M77_L1.csv")
# مؤلفهٔ عمودی دومین نمونه
left = d.y.iloc[1]
# مؤلفهٔ عمودی نخستین نمونه
right = d.y.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
