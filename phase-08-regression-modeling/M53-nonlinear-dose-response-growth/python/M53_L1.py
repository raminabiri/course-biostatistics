from csv import DictReader
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares


def curve(x, low, high, mid, slope, shape=1):
    return low + (high - low) / (1 + (mid / x) ** slope) ** shape


data_path = Path(__file__).resolve().parents[1] / "data/M53_curve.csv"
with data_path.open() as file:
    rows = list(DictReader(file))

inputs = np.array([float(row["input"]) for row in rows])
observed = np.array([float(row["observed"]) for row in rows])
start = np.array([10, 90, 2, 1.5])


def residuals(parameters):
    low, span, mid, slope = parameters
    return observed - curve(inputs, low, low + span, mid, slope)


initial = [start[0], start[1] - start[0], start[2], start[3]]
fit = least_squares(
    residuals, initial, bounds=([-np.inf, 1e-8, 1e-8, 1e-8], np.inf)
)
if not fit.success:
    raise RuntimeError(fit.message)

low, span, mid, slope = fit.x
initial_error = np.sum(residuals(initial) ** 2)
fitted_error = np.sum(fit.fun ** 2)
print(dict(low=low, high=low + span, mid=mid, slope=slope))
print(dict(initial_error=initial_error, fitted_error=fitted_error))
print("Response at the initial midpoint:", curve(2, *start), curve(2, *start, shape=2))
assert np.isclose(fitted_error, 1.292594, atol=1e-5)
