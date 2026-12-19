"""Reproduce the two inputs and the hand calculation in M51."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M51_counts.csv")
# شمار پاسخ کامل
left = d.full.iloc[1]
# شمار بدون پاسخ در همان گروه
right = d.no.iloc[1]
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
