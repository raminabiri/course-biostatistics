"""Reproduce the two inputs and the hand calculation in M44."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M44_rasch.csv")
# جمع امتیازهای دودویی پرسش نخست
left = d.q1.sum()
# تعداد پاسخ‌دهندگان
right = len(d)
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
