"""Reproduce the two inputs and the hand calculation in M21."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/practice.csv")
# میانگین در a برابر یک
left = d.loc[(d.a==1)&(d.b==0),"value"].mean()
# میانگین در a برابر صفر
right = d.loc[(d.a==0)&(d.b==0),"value"].mean()
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
