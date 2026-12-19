"""Reproduce the two inputs and the hand calculation in M07."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M07_module.csv")
# مجموع شمارهای مثبت مرکز A
left = d.loc[(d.center=="A") & (d.status=="positive"),"count"].sum()
# مجموع شمارهای دارای نتیجه در همان مرکز
right = d.loc[(d.center=="A") & (d.status!="unknown"),"count"].sum()
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
