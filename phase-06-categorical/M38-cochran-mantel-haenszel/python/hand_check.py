"""Reproduce the two inputs and the hand calculation in M38."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M38_practice.csv")
# سهم موفقیت در A
left = d.loc[(d.stratum=="easy")&(d.group=="A"),"success"].mean()
# سهم موفقیت در B
right = d.loc[(d.stratum=="easy")&(d.group=="B"),"success"].mean()
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
