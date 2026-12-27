"""Reproduce the two inputs and the hand calculation in M24."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/change.csv")
# مقدار آغازین سطر نخست
left = d.baseline.iloc[0]
# تغییر پایان منهای آغاز
right = d.change.iloc[0]
result = left + right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
