source("r/M19_workshop.R")
print(cbind(before,after,d))
print(c(cov=cov(before,after),var=var(d),p=fit$p.value))
