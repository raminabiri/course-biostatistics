source("r/M35_workshop.R")
print(addmargins(binary))
print(unadjusted$expected)
print(unadjusted$residuals^2)
p <- binary[,1]/rowSums(binary)
pool <- sum(binary[,1])/sum(binary)
print(c(p,pool=pool,se=sqrt(pool*(1-pool)*sum(1/rowSums(binary))),
        OR=prod(diag(binary))/prod(binary[cbind(1:2,2:1)])))
k <- 0:50
mass <- dhyper(k,50,50,50)
obs <- mass[k==binary[1,1]]
tail <- mass<=obs*(1+1e-10)
print(c(tables=length(k),observed=obs,lower=max(k[tail & k<25]),upper=min(k[tail & k>25]),
        total=sum(mass[tail]),df=unadjusted$parameter))
stopifnot(abs(sum(mass[tail])-fisher$p.value)<1e-10)
print(addmargins(large))
print(e)
print(r$residuals^2)
print(r$stdres)
print(c(df=r$parameter,V=sqrt(unname(r$statistic)/(sum(large)*2))))
print(addmargins(small))
