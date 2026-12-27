"""Reproduce the two inputs and the hand calculation in M28."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/practice.csv")
# جمع مقدارهای طرح بلوکی
left = d.loc[d.design=="block","value"].sum()
# شمار سطرهای همان طرح
right = (d.design=="block").sum()
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
