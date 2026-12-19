"""Reproduce the two inputs and the hand calculation in M04."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M04_labs.csv")
# LDL سطر دوم
left = d.ldl.iloc[1]
# LDL سطر نخست
right = d.ldl.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
