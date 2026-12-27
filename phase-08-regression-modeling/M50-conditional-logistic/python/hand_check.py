"""Reproduce the two inputs and the hand calculation in M50."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M50_pairs.csv")
# جفت‌هایی که فقط بیمار مواجهه داشته
left = d.loc[(d.case_exposed==1)&(d.control_exposed==0),"pairs"].sum()
# جفت‌هایی که فقط شاهد مواجهه داشته
right = d.loc[(d.case_exposed==0)&(d.control_exposed==1),"pairs"].sum()
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
