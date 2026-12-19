"""Reproduce the two inputs and the hand calculation in M46."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M46_practice.csv")
# امتیاز نفر دوم
left = d.score.iloc[1]
# امتیاز نفر نخست
right = d.score.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
