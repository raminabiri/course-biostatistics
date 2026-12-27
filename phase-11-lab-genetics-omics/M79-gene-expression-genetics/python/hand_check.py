"""Reproduce the two inputs and the hand calculation in M79."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M79_L1.csv")
# تغییر لگاریتمی ژن نخست
left = d.log2fc.iloc[0]
# تغییر لگاریتمی ژن دوم
right = d.log2fc.iloc[1]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
