"""Numerical acceptance checks for lesson 13.1 (synthetic educational data)."""
from pathlib import Path
import csv
import numpy as np
from scipy import stats
import scipy

DATA = Path(__file__).resolve().parents[1] / "data"

def ci(x, level=.95):
    x = np.asarray(x, dtype=float)
    assert len(x) > 1 and np.isfinite(x).all()
    return stats.t.interval(level, len(x)-1, loc=x.mean(), scale=stats.sem(x))

with (DATA / "measurements.csv").open(newline="") as file:
    rows = list(csv.DictReader(file))
a = np.array([float(r["value"]) for r in rows if r["group"] == "A"])
assert len(a) == 25
np.testing.assert_allclose([a.mean(), a.std(ddof=1), stats.sem(a)], [50,10,2])
for level, expected in [(0.90,[46.578236,53.421764]),(.95,[45.872203,54.127797]),(.99,[44.406121,55.593879])]:
    np.testing.assert_allclose(ci(a,level),expected,atol=1e-6,rtol=0)
    print(f"A {level:.0%}: {ci(a,level)}")
with (DATA / "L01_technical_repeats.csv").open(newline="") as file:
    tech = list(csv.DictReader(file))
groups = {}
for r in tech:
    groups.setdefault(r["isolate"],[]).append(float(r["value"]))
assert len(groups)==4 and all(len(v)==3 for v in groups.values())
assert len({(r["isolate"],r["replicate"]) for r in tech})==12
means = np.array([np.mean(v) for v in groups.values()])
raw = np.array([float(r["value"]) for r in tech])
np.testing.assert_allclose(means,[10,14,18,22])
np.testing.assert_allclose(ci(means),[7.782959,24.217041],atol=1e-6,rtol=0)
np.testing.assert_allclose(ci(raw),[12.983134,19.016866],atol=1e-6,rtol=0)
np.testing.assert_allclose(stats.t.interval(.95,24,loc=50,scale=10*np.sqrt(1+1/25)),[28.952282,71.047718],atol=1e-6,rtol=0)
assert next(n for n in range(2,200) if stats.t.ppf(.975,n-1)*10/np.sqrt(n)<=2)==99
print("Isolate-level:",ci(means),"INVALID raw:",ci(raw))
print("PASS: numerical assertions; numpy",np.__version__,"scipy",scipy.__version__)
