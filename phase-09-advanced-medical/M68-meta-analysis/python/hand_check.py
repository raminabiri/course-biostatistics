"""Reproduce the two inputs and the hand calculation in M68."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M68_L1.csv")
# برآورد مطالعهٔ آخر
left = d.effect.iloc[-1]
# برآورد مطالعهٔ نخست
right = d.effect.iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
