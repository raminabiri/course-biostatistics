source("r/M70_L1.R")
d$old <- predict(fit,transform(d,post=0,since=0))
d$gap <- d$wait-d$old
print(d)
print(c(raw=d$wait[7]-d$wait[6],pre=mean(d$wait[1:6]),post=mean(d$wait[7:12]),avg=mean(d$gap[7:12])))
print(coef(lm(wait~I(month-7)+post+since,d)))
print(coef(lm(wait~month+post+I(since+post),d)))
stopifnot(max(abs(resid(fit)))<1e-10)
source("r/M70_L2.R")
print(cbind(test,baseline,trend=baseline+growth,forecast))
print(c(drift=drift,mae=mean(abs(test-forecast)),rmse=sqrt(mean((test-forecast)^2))))
roll <- t(sapply(8:11,function(i){
  y <- d$requests[1:i]
  c(origin=i,last=tail(y,1),season=y[i-3],trend=y[i-3]+mean(diff(y,lag=4)),
    drift=tail(y,1)+mean(diff(y)),actual=d$requests[i+1])
}))
print(roll)
print(colMeans(abs(roll[,2:5]-roll[,"actual"])))
stopifnot(all(roll[,"trend"]==roll[,"actual"]))
