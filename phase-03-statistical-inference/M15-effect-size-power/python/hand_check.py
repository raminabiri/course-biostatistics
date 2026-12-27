"""Reproduce the two inputs and the hand calculation in M15."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/events.csv")
# سهم رخداد در A
left = d.loc[d.group=="A","event"].mean()
# سهم رخداد در B
right = d.loc[d.group=="B","event"].mean()
result = left - right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
