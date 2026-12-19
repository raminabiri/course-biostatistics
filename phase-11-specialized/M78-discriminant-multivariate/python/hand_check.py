"""Reproduce the two inputs and the hand calculation in M78."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M78_L1.csv")
# میانگین گروه دوم به ترتیب نام
left = d.groupby("group").score.mean().iloc[1]
# میانگین گروه نخست
right = d.groupby("group").score.mean().iloc[0]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
