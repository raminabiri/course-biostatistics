# Phase 10 — Dataset provenance, complete codebook and reproducibility contract

## Common guarantees
All four new CSVs in this phase are **entirely synthetic** and were constructed for educational purposes only. No person, patient, hospital, true outbreak, administrative geographic boundary, protected health data or real prevalence estimates are included. Underlying pseudo-random generator: xorshift32 unsigned 32-bit with seed `20261229`; transform uniform to Poisson counts via Knuth's product algorithm. Original Python standard-library generator: `scripts/generate_phase10.py`. The output is deterministic, though Python and JavaScript may serialize equivalent decimal values with different trailing zeroes.

Units: month as sequential index; case counts as nonnegative integers; `expected` as unitless expected counts for the same interval; population as a synthetic number of people. Artificial grid coordinates are **unitless**, not latitude/longitude, and must not be assigned a real EPSG code. Missing values: zero in the generated CSVs; repeated areas in the space–time panel are intentional because they are distinguished by month. Original legacy teaching CSVs remain intact.

## M70_monthly72_synthetic.csv
Location: `M70-time-series/data/M70_monthly72_synthetic.csv`
72 rows × 6 variables:
- `month`: integer 1..72, 1 row per successive calendar-length teaching month, no actual dates;
- `post`: 0 through month 36, 1 at month 37 and later;
- `since`: `max(0,month-37)` (0 in intervention month);
- `truth_lambda`: the Poisson generating mean `25 + 0.12*month + 6*sin(2*pi*(month%12)/12) - 5*post - 0.05*since`;
- `cases`: one sampled Poisson count with mean `truth_lambda`;
- `population`: artificial denominator `10000+10*month`, **not** used to generate cases; intentionally highlights denominator/estimand mismatch.

**Crucial interpretation:** `truth_lambda` is the generator truth for simulated counts, not a population-adjusted incidence model. If the population column is used as an offset, it introduces a rate estimand that is not identical to the data-generating process. The coefficient -5 is an **additive count change** in the generating mean; do not report `exp(-5)` as an incidence rate ratio. Questions: detect an intervention, compare Gaussian segmented approximation with Poisson modeling, distinguish predicted counts vs rates and model misspecification.

## M71_grid16_synthetic.csv
Location: `M71-disease-mapping-spatial-clusters/data/M71_grid16_synthetic.csv`
16 rows × 6 variables:
- `area_id`: A01..A16, unique identifier;
- `grid_row` and `grid_col`: 0..3 index for artificial 4×4 grid, not a true coordinate system;
- `expected`: integer expected count `7+(3*i)%9` where i=0..15;
- `observed`: Poisson count with mean `expected * truth_rr`;
- `truth_rr`: `1 + 0.1*grid_row + 0.35*1(central 2×2 cells)`. Truth is available for simulation QA but unknown in observational health data.

Original 4-region training table `M71_L1.csv` remains unchanged and yields SIR [1,2,4,5], Moran I=0.4 with 3 symmetric line-graph edges. The new grid is distinct and yields another Moran value. **Do not mix W or I from the four-region dataset with the 16-region dataset.**

## M71_M72_rook_undirected_edges.csv
Location: `M71-disease-mapping-spatial-clusters/data/M71_M72_rook_undirected_edges.csv`
24 rows × 3 variables:
- `from_area` and `to_area`: endpoints of each undirected rook adjacency, written once each;
- `adjacent`: always 1.

When building full adjacency matrix W, mirror each edge. The resulting 16×16 symmetric binary matrix has **48 directed/nonzero entries**, 4 corner nodes with degree 2, 8 edge nodes with degree 3, 4 interior nodes with degree 4 and zero diagonal. Row standardization produces a potentially asymmetric W. Standardize only if indicated by the statistical method; global Moran test results differ with convention.

## M72_area_month_panel_synthetic.csv
Location: `M72-spatial-regression-spatiotemporal/data/M72_area_month_panel_synthetic.csv`
576 rows × 8 variables, one each of 16 areas × 36 months:
- `area_id`: A01..A16;
- `month`: 1..36 for each area;
- `expected`: `10+(3*i)%8+2*1(month%12 is 1,2 or 12)`;
- `cases`: sampled Poisson count with mean `expected*exp(truth_log_rr)`;
- `truth_outbreak`: 1 only in months 19..24 and central 2×2 grid cells (24 panel rows), else 0;
- `grid_row`, `grid_col`: as above;
- `truth_log_rr`: `0.07*grid_row+0.05*grid_col+0.14*sin(2*pi*(month%12)/12)+0.65*truth_outbreak`.

Truth variables exist to validate an estimator **retrospectively**. They must be removed from model features in prospective alert modeling to avoid target leakage. A model fitted to `truth_outbreak` is explicitly an *oracle demonstration*, not an outbreak detector.

## Data quality assertions and limitations
- M70: 72 contiguous months, intervention begins at 37, no missingness.
- M71: 16 unique area IDs, 4×4 topological grid, expected>0.
- M72: exactly 576 unique (area_id,month) pairs, expected>0, 24 injected event rows.
- Files have no shapefile/real-world geometry. To draw a synthetic *grid* map, rectangles `[col,col+1]×[row,row+1]` are allowed; never label this as a map of a named real country/city or assign real CRS.
- EB with 16 small regions has unstable hyperparameter inference; credible research requires larger data and parameter sensitivity.
- Poisson simulations omit reporting delay, overdispersion, changes in case ascertainment, within-region patient clustering and actual movement networks. This is pedagogical, not a realistic outbreak forecasting benchmark.

## Independent verification (Python run)
Environment: Python 3, NumPy, Pandas, SciPy, statsmodels, Matplotlib. The **local validation run** using these CSVs obtained (rounded): M70 segmented OLS-HAC immediate effect −3.594, slope change −0.0909; M71 binary-rook global Moran I=−0.00394386, 1999-permutation one-sided p≈0.379; estimated Gamma prior shape ≈2980.96, rate≈2375.50; M72 Poisson GLM with *oracle indicator* RR≈1.819 (95% Wald CI≈1.665–1.988). These are synthetic analysis outputs, not clinical rates or claims about intervention effectiveness.

For independent verification in a different environment, install exact dependency versions or record installed versions and execute the Python checker. **R, SPSS, GraphPad Prism and Microsoft Excel application runtimes were not used for these numeric cross-checks.**

## Reproducible citations
- ARIMA guide: https://otexts.com/fpp3/arima.html
- Global Moran formula: https://r-spatial.github.io/spdep/reference/moran.html
- Local Moran documentation: https://r-spatial.github.io/spdep/reference/localmoran.html
- Spatialreg: https://r-spatial.github.io/spatialreg/reference/ML_models.html
- statsmodels statespace: https://www.statsmodels.org/stable/statespace.html


## Stage 3 — derived educational outputs (not new empirical data)
- M70-time-series/data/rolling_forecasts.csv: 36 one-step rows (months 37–72); observed, naive, seasonal naive, ARIMA(1,1,0) conditional CLS and seasonal difference AR1. Only preceding counts used at each origin.
- M71-disease-mapping-spatial-clusters/data/gwr_blocked_cv.csv: 16 outer held-out rows, quadrant ID 0–3, bandwidth selected only in inner training folds, log-ratio and two predictions.
- M71-disease-mapping-spatial-clusters/data/bym2_posterior_summary.csv: 19 parameter rows, posterior mean, q025, median, q975, classical split and rank/folded Rhat, approximate within-chain autocorrelation ESS. Four chain seeds 731,829,947,1051; 5000 warm-up + 20000 draws per chain; PPC seed 20261230. Synthetic reported counts only, without truth_rr. Figure maps RR median and credible interval width, not geographic coordinates.
- M72-spatial-regression-spatiotemporal/data/scan_scenario_results.csv: 18 scenario/cutoff combinations; 1000 independent trajectories per scenario (8 scenarios); 1500 Poisson and 1500 Gamma-Poisson(k=10) calibration trajectories, separate from evaluation. RNG numpy default_rng(20261230). Training 12 months, surveillance 24; candidate 41 synthetic zones, up to 3-month trailing windows; each trajectory estimates baseline from training. any_alarm includes all 24 test months, monthly_alarm is fraction of 1000×24 month indicators, pre_event_alarm is any alarm in first six test months, event_detection is any alarm during four injected months, conditional_delay is mean first alarm offset among detected trajectories. NA if no injected event. Wilson intervals for any_alarm only. This is not a spatial localization metric, not clinical sensitivity, and not a SaTScan implementation. NB k known to the simulator, not estimated from historical data. Explicit report_shift illustrates observation bias.
