"""Reproduce the two inputs and the hand calculation in M29."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/means.csv")
# میانگین نخست
left = d.groupby("group_id").value.mean().iloc[0]
# میانگین دوم
right = d.groupby("group_id").value.mean().iloc[1]
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
