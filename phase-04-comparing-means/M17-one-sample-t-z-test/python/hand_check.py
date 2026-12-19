"""Reproduce the two inputs and the hand calculation in M17."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/values.csv")
# انحراف معیار نمونه
left = d.value.std()
# ریشهٔ شمار خوانش‌های مستقل
right = len(d)**.5
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
