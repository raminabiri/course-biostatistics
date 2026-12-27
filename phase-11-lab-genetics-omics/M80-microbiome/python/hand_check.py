"""Reproduce the two inputs and the hand calculation in M80."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M80_L1.csv")
# شمار جزء نخست
left = d.t1.iloc[0]
# مجموع اجزای همان نمونه
right = d[["t1","t2","t3"]].iloc[0].sum()
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
