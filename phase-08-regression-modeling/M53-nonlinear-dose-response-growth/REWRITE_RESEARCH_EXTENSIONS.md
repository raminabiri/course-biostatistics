# M53 | Research extension: nonlinear dose-response and kinetic models

**Status:** Supplement to L1–L3.

In the 4PL form f4(x)=L+(U−L)/[1+(M/x)^h] for x>0, L and U are plateaus, h is Hill slope, and M is the input giving the midpoint response. With L=10,U=90,M=2,h=1.5, f4(2)=50. The 5PL form f5(x)=L+(U−L)/[1+(M/x)^h]^s has asymmetry s, and **M ceases to denote the 50% midpoint when s≠1** under this parameterization. Solve f5(x)=(L+U)/2 to get x50=M/[2^(1/s)−1]^(1/h). At s=2 and x=M response is 30, not 50. Prism's built-in asymmetric curve can use a differently parameterized logEC50; write the exact equation before comparing parameters.

Probit for binomial response: p=Φ(α+β ln dose). Its LD50 is exp(−α/β), assuming dose>0 and β nonzero; with log10 the inverse is 10^(−α/β). Michaelis–Menten v=Vmax[S]/(Km+[S]); at [S]=Km, v=Vmax/2. Saturating enzyme kinetics, logistic growth and Gompertz growth are distinct models; linearly fitting them without mechanism loses interpretability. Repeated measures on one culture require appropriate covariance structure.

**Worked checks:** 4PL (L=0,U=100,M=4,h=2): f(8)=80. 5PL (M=2,s=2,h=1.5): midpoint input ≈3.60 rather than 2. At Vmax=100,Km=5 and [S]=15, v=75.

**Software:** Excel Solver nonlinear least squares; R nls, minpack.lm::nlsLM, drc::drm, glm with probit link; SPSS nonlinear/probit feature availability version-dependent; Prism XY nonlinear regression has official 4PL variable-slope and asymmetric 5PL equations; Python scipy.optimize.curve_fit/least_squares and statsmodels binomial probit. Report bounds, starting values, residuals, fit identifiability and uncertainty.

References: https://www.graphpad.com/guides/prism/latest/curve-fitting/reg_dr_stim_variable.htm ; https://www.graphpad.com/guides/prism/latest/curve-fitting/reg_asymmetric_dose_response_ec.htm