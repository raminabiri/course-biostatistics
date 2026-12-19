"""Reproduce the two inputs and the hand calculation in M53."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M53_curve.csv")
# ورودی دوم
left = d.input.iloc[1]
# ورودی نخست
right = d.input.iloc[0]
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
