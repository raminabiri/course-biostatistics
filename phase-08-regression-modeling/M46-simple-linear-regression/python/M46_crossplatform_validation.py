#!/usr/bin/env python3
"""M46 cross-platform OLS validation. Requires numpy, scipy, statsmodels, pandas."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm

path = Path(__file__).resolve().parents[1] / "data/M46_crossplatform.csv"
df = pd.read_csv(path)
assert len(df) == 8 and df[["x", "y"]].notna().all().all()
x = df["x"].to_numpy(dtype=float)
y = df["y"].to_numpy(dtype=float)
fit = sm.OLS(y, sm.add_constant(x)).fit()
Sxx = sum((x - x.mean()) ** 2)
Sxy = sum((x - x.mean()) * (y - y.mean()))
slope = Sxy / Sxx
intercept = y.mean() - slope * x.mean()
sse = sum((y - intercept - slope * x) ** 2)
mse = sse / (len(x) - 2)
se = np.sqrt(mse / Sxx)
t = slope / se
p = 2 * stats.t.sf(abs(t), len(x) - 2)
assert np.isclose(slope, 20/21, atol=1e-12)
assert np.isclose(intercept, 17/14, atol=1e-12)
assert np.allclose(fit.params, [intercept, slope], atol=1e-12)
assert np.isclose(fit.rsquared, 0.907029478458, atol=1e-10)
assert np.isclose(fit.pvalues[1], p, atol=1e-12)
new = pd.DataFrame({"const": [1.0], "x": [5.0]})
pred = fit.get_prediction(new).summary_frame(alpha=0.05)
print("n=", len(x), "Sxx=", Sxx, "Sxy=", Sxy)
print("intercept=", intercept, "slope=", slope, "R2=", fit.rsquared)
print("SSE=", sse, "MSE=", mse, "SE(slope)=", se, "t=", t, "p=", p)
print("95% slope CI:", fit.conf_int()[1].tolist())
print("prediction for x=5:", pred.to_string(index=False))
print("Cook distances:", fit.get_influence().cooks_distance[0])
print("PASS: direct calculations agree with statsmodels.")
