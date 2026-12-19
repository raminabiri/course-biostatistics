"""Reproduce the two inputs and the hand calculation in M36."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M36_practice.csv")
# جمع پاسخ‌های دودویی در بالاترین دوز
left = d.loc[d.dose==d.dose.max(),"total_response"].sum()
# شمار دریافت‌کنندگان همان دوز
right = (d.dose==d.dose.max()).sum()
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
