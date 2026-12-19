"""Reproduce the two inputs and the hand calculation in M57."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M57_time.csv")
# شمار رخداد در نخستین زمان
left = d.loc[d.time==d.time.min(),"event"].sum()
# کل افراد حاضر در شروع
right = len(d)
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
