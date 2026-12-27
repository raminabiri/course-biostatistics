source("r/M67_L1.R")
print(d)
print(transform(d,rate=success/n,adherent=adherent_success/adherent_n,rest=(success-adherent_success)/(n-adherent_n)))
print(c(se=sqrt(sum((d$success/d$n)*(1-d$success/d$n)/d$n))))
