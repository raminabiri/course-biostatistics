"""Reproduce the two inputs and the hand calculation in M26."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/practice.csv")
# میانگین z در گروه یک
left = d.loc[d.a==1,"z"].mean()
# میانگین z در گروه صفر
right = d.loc[d.a==0,"z"].mean()
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
