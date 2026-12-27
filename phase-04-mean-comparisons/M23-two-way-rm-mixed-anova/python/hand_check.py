"""Reproduce the two inputs and the hand calculation in M23."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/condition-differences.csv")
# اختلاف وضعیت‌ها در نوبت بعد
left = d.condition_1_minus_0.iloc[1]
# اختلاف وضعیت‌ها در نوبت نخست
right = d.condition_1_minus_0.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
