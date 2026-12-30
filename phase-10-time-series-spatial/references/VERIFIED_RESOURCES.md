# Phase 10 — Authoritative documentation and reviewed video links

**Review date: 2026-12-29.** This list distinguishes a source that is publicly indexed with title/description from one whose complete video has been viewed. Link existence and metadata do NOT certify every statement made inside the video.

## M70: time series, ARIMA and interrupted time series
- **Forecasting: Principles and Practice (3rd edition), ARIMA**, Rob J Hyndman and George Athanasopoulos: https://otexts.com/fpp3/arima.html . Official open textbook with stationarity, differencing, ARIMA model selection and diagnostics. Main reference.
- **Forecasting residual diagnostics**: https://otexts.com/fpp3/diagnostics.html
- **Official FPP3 video resources**: https://collaborate.robjhyndman.com/hyndsight/fpp3_videos.html
- **statsmodels state-space and SARIMAX documentation**: https://www.statsmodels.org/stable/statespace.html
- **Interrupted time series in health research** (peer-reviewed open access): https://pmc.ncbi.nlm.nih.gov/articles/PMC5407170/
- Two YouTube IDs already in the original M70 `software-videos.json` remain listed as `publisher_title_only`: https://www.youtube.com/watch?v=uuo8SwA1HO8 and https://www.youtube.com/watch?v=fHH-IOLCWg0. Their video playback/content has **not** been certified by this rewrite.

## M71: spatial data, statistics and scan
- **spdep: global Moran's I**: https://r-spatial.github.io/spdep/reference/moran.html
- **spdep: local Moran**: https://r-spatial.github.io/spdep/reference/localmoran.html
- **spdep: Getis–Ord G and G***: https://r-spatial.github.io/spdep/reference/localG.html
- **GeoPandas official CRS guide**: https://docs.geopandas.org/en/stable/docs/user_guide/projections.html
- **SaTScan official home and method scope**: https://www.satscan.org/
- **SaTScan official video tutorials**: https://www.satscan.org/videotutorials.html — indexed and described by SaTScan as covering prospective detection, analysis setup, network scanning and output interpretation.
- **SaTScan written tutorials**: https://www.satscan.org/tutorials.html — spatial Poisson and Bernoulli and prospective space–time applications.
- **SaTScan teaching datasets**: https://www.satscan.org/datasets.html
- **R Lesson — spatial epidemiology using R** (SEES Lectures, published 2018-10-10): https://www.youtube.com/watch?v=Fx3YaQCBvyY . Indexed title/description says spatial scan method and example R code; video playback not personally inspected.
- Original second M71 video link remains metadata-only: https://www.youtube.com/watch?v=Oa9y_MD31lw

## M72: spatial regression and surveillance
- **spatialreg official ML_models** (lagsarlm/errorsarlm): https://r-spatial.github.io/spatialreg/reference/ML_models.html
- **Spatial Data Science — Spatial Regression**: https://r-spatial.org/book/16-SpatialRegression.html
- **Spatial regression: autocorrelation of residuals**, WVU: GEOG 300, published 2021-03-27: https://www.youtube.com/watch?v=ZRFwUcOS-Ac . Indexed description covers spatial weights and positive/negative spatial autocorrelation of residuals; complete content not independently watched.
- Original Spatial regression overview: https://www.youtube.com/watch?v=62loleZm1y4 . The original metadata lists it; no independent playback verification was performed.
- **SaTScan prospective communicable disease surveillance tutorials**: https://www.satscan.org/tutorials/analysissetup.html

## How to verify a learning-video URL before publication
1. Open the actual URL and check availability, channel/author, upload date and whether captions/transcript exist.
2. Watch enough of the actual lesson to confirm the proposed methodology and whether the method supports the named software/version.
3. Identify time stamps for the relevant segment, not just a generic title.
4. Save review date and any regional availability limitations, and do not infer the contents from search snippets alone.

## Software support boundaries
Research-grade SAR/CAR/GWR/LISA/scan is demonstrated or documented in specialist R/Python packages and SaTScan. Excel, SPSS and GraphPad Prism are useful for appropriate descriptive data handling and visualization but do not automatically provide native parity with these methods. Always verify features against the actual installed version; never infer a proprietary menu or module exists from a screenshot in unrelated material.

## Stage 3 — research validation sources
- Lopez Bernal J, Cummins S, Gasparrini A. Interrupted time series regression for the evaluation of public health interventions: a tutorial. IJE 2017;46:348–355. https://doi.org/10.1093/ije/dyw098
- Hyndman & Athanasopoulos. Forecasting: Principles and Practice (3rd ed.), time series cross-validation. https://otexts.com/fpp3/tscv.html
- Roberts DR et al. Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. Ecography 2017;40:913–929. https://doi.org/10.1111/ecog.02881
- Riebler A et al. An intuitive Bayesian spatial model for disease mapping that accounts for scaling. Statistical Methods in Medical Research 2016;25:1145–1165. https://doi.org/10.1177/0962280216660421
- Murray I, Adams RP, MacKay DJC. Elliptical slice sampling. AISTATS 2010; PMLR 9:541–548. https://proceedings.mlr.press/v9/murray10a.html
- Vehtari A et al. Rank-normalization, folding, and localization: an improved R-hat for assessing convergence of MCMC. Bayesian Analysis 2021. https://doi.org/10.1214/20-BA1221
These scholarly records were located via web search. The custom teaching algorithms are not reproductions or validated equivalents of the authors' software; native R/INLA execution remains open.
