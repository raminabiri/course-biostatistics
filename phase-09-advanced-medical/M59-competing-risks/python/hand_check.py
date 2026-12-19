"""Reproduce the two inputs and the hand calculation in M59."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M59_events.csv")
# رخداد هدف در اولین زمان
left = ((d.time==d.time.min())&(d.status==1)).sum()
# شمار افراد در آغاز
right = len(d)
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
