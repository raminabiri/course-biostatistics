"""Reproduce the two inputs and the hand calculation in M06."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M06_icu.csv")
# چارک بالا با درون‌یابی خطی
left = d.los.quantile(.75)
# چارک پایین با همان روش
right = d.los.quantile(.25)
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
