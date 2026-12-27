"""Reproduce the two inputs and the hand calculation in M49."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M49_calibration.csv")
# تعداد رخدادهای گروه نخست
left = d.observed.iloc[0]
# شمار افراد همان گروه
right = d.n.iloc[0]
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
