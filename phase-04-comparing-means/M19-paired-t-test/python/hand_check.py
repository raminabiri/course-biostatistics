"""Reproduce the two inputs and the hand calculation in M19."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/values.csv")
# خوانش پایانی سطر نخست
left = d.after.iloc[0]
# خوانش آغازین همان سطر
right = d.before.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
