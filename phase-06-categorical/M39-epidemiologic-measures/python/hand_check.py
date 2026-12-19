"""Reproduce the two inputs and the hand calculation in M39."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M39_followup.csv")
# شمار رخدادها
left = d.events.iloc[0]
# کل نفرسال پیگیری
right = d.person_years.iloc[0]
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
