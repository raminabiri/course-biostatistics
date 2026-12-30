from pathlib import Path
import csv
import numpy as np
from scipy import stats

path = Path(__file__).resolve().parents[1] / "data" / "L1_rewrite.csv"
with path.open(newline="") as f:
    rows = list(csv.DictReader(f))
expected = [(22,18.073513677,25.926486323), (6.5,4.536685693,8.463314307), (1.5,1.107337139,1.892662861)]
for (name, mu), target in zip([("ct",20),("log10_cfu",6),("fold_change",1)], expected):
    x = np.array([float(r[name]) for r in rows if r[name] != ""])
    n = len(x)
    mean, sd = x.mean(), x.std(ddof=1)
    se = sd / np.sqrt(n)
    out = stats.ttest_1samp(x, mu)
    ci = out.confidence_interval(.95)
    crit = stats.t.ppf(.975, n-1)
    manual = (mean - crit*se, mean + crit*se)
    np.testing.assert_allclose(ci, manual, rtol=0, atol=1e-10)
    np.testing.assert_allclose([mean,*ci],target,rtol=0,atol=1e-8)
    np.testing.assert_allclose(out.pvalue,2*stats.t.sf(abs((mean-mu)/se),n-1))
    print(name, f"n={n} mean={mean:.6f} sd={sd:.6f} se={se:.6f} CI={ci.low:.6f},{ci.high:.6f} t={out.statistic:.6f} p={out.pvalue:.6f} d={(mean-mu)/sd:.6f} diff_CI={ci.low-mu:.6f},{ci.high-mu:.6f}")
    if name == "log10_cfu":
        print("geometric mean and CI:",10**np.array([mean,*ci]))
print("PASS: numerical checks")
