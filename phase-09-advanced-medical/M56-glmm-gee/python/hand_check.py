"""Reproduce the two inputs and the hand calculation in M56."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M56_binary.csv")
# شمار تکمیل در نخستین زمان
left = d.loc[d.time==d.time.min(),"completed"].sum()
# شمار افراد آن نوبت
right = (d.time==d.time.min()).sum()
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
