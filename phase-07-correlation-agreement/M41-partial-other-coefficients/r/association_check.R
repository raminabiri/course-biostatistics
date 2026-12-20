source("r/M41_L1.R")
print(head(cbind(d,px=d$marker_x-rx,py=d$marker_y-ry,rx,ry),1))
print(c(n=nrow(d),df=df,t=t,partial2=r^2,reduced=summary(lm(marker_y~age,d))$r.squared,
        full=summary(lm(marker_y~age+marker_x,d))$r.squared))
C <- cor(d[c("age","marker_x","marker_y")])
print(C)
stopifnot(abs(r-(C[2,3]-C[1,2]*C[1,3])/sqrt((1-C[1,2]^2)*(1-C[1,3]^2)))<1e-8)
source("r/M41_L2.R")
print(tapply(y,h,mean))
print(c(p=p,density=dnorm(qnorm(1-p)),x2=x2,eta2=eta^2))
print(chisq.test(tab)$expected)
stopifnot(abs(summary(lm(y~xb))$r.squared-eta^2)<1e-10)
source("r/M41_L3.R")
for(tab in list(binary,ordinal)){
  limits <- function(n) qnorm(head(cumsum(n)/sum(n),-1))
  print(addmargins(tab))
  print(limits(rowSums(tab)))
  print(limits(colSums(tab)))
  if(requireNamespace("polycor",quietly=TRUE)){
    rho <- polycor::polychor(tab,ML=FALSE)
    print(c(two_step=rho))
    stopifnot(abs(rho-estimate(tab))<1e-4)
  }
}
