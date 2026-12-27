"""Reproduce the two inputs and the hand calculation in M55."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M55_clusters.csv")
# جمع پاسخ‌های کلاس نخست
left = d.loc[d.class_id==d.class_id.iloc[0],"y"].sum()
# تعداد اعضای همان کلاس
right = (d.class_id==d.class_id.iloc[0]).sum()
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
