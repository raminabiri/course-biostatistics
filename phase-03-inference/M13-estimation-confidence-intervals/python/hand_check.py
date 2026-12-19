"""Reproduce the two inputs and the hand calculation in M13."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/events.csv")
# شمار رخداد در A
left = d.loc[d.group=="A","event"].sum()
# تعداد افراد A
right = (d.group=="A").sum()
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
