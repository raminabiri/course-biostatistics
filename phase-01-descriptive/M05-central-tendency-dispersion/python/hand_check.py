"""Reproduce the two inputs and the hand calculation in M05."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M05_lipid.csv")
# جمع سنجش‌های موجود
left = d.ldl.sum()
# تعداد سنجش‌های موجود
right = d.ldl.count()
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
