"""Reproduce the two inputs and the hand calculation in M08."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M08_followup.csv")
# مقدار روز پایانی
left = d.day14.iloc[0]
# مقدار آغاز برای همان شناسه
right = d.day0.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
