"""Reproduce the two inputs and the hand calculation in M12."""
from pathlib import Path
import math
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1] / "data/M12_sample_means.csv")
# انحراف معیار ستون n1
left = d.n1.std()
# انحراف معیار ستون n30
right = d.n30.std()
result = left / right
assert all(math.isfinite(v) for v in (left, right, result))
print("left", left)
print("right", right)
print("result", result)
