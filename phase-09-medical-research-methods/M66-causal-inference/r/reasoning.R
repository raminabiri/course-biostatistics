source("r/M66_L1.R")
print(d)
print(cbind(e,treated=d$treated_n/e,control=d$control_n/(1-e)))
print(with(d,c(weighted.mean(treated_mean,treated_n),weighted.mean(control_mean,control_n),mean(treated_mean),mean(control_mean))))
