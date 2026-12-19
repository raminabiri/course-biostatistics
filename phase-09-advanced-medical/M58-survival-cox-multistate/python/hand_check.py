"""Reproduce the two inputs and the hand calculation in M58."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M58_cox.csv")
# افراد در معرض خطر درست پیش از زمان انتخابی
left = (d.time>=d.time.iloc[1]).sum()
# افرادی که در همان زمان پیگیری‌شان پایان یافت
right = (d.time==d.time.iloc[1]).sum()
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
