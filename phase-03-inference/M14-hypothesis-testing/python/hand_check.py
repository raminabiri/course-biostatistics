"""Reproduce the two inputs and the hand calculation in M14."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/measurements.csv")
# میانگین سنجه در فایل
left = d.value.mean()
# مقدار مرجع کارگاه
right = 50
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
