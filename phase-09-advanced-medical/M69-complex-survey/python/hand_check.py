"""Reproduce the two inputs and the hand calculation in M69."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M69_L1.csv")
# جمع حاصل‌ضرب پاسخ هر فرد در وزنش
left = (d.y*d.weight).sum()
# مجموع وزن‌ها
right = d.weight.sum()
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
