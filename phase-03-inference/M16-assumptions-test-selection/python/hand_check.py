"""Reproduce the two inputs and the hand calculation in M16."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M16_groups.csv")
# واریانس نمونهٔ A
left = d.A.var()
# واریانس نمونهٔ B
right = d.B.var()
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
