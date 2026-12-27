"""Reproduce the two inputs and the hand calculation in M03."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M03_frame.csv")
# شمار افراد هم‌منطقه با سطر نخست
left = d.district.eq(d.district.iloc[0]).sum()
# شمار افراد در چارچوب
right = len(d)
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
