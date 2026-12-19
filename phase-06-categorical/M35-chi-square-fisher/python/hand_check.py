"""Reproduce the two inputs and the hand calculation in M35."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M35_practice.csv")
# پاسخ مثبت در A
left = ((d.group=="A") & (d.response=="yes")).sum()
# کل اعضای A
right = (d.group=="A").sum()
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
