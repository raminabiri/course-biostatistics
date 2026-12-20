source("r/M43_workshop.R")
stopifnot(!anyDuplicated(d$id),all(is.finite(x)))
dat <- data.frame(value=c(a,b),person=factor(rep(d$id,2)),method=gl(2,n))
tab <- anova(lm(value~person+method,data=dat))
print(tab)
stopifnot(max(abs(tab[["Mean Sq"]]-c(msi,msr,mse)))<1e-8)
person <- (msi-mse)/k
method <- (msr-mse)/n
print(c(n=n,k=k,person=person,method=method,error=mse,
        absolute=person/(person+method+mse),consistency=person/(person+mse)))
print(c(a=a[1],b=b[1],mid=mean(x[1,]),difference=diff[1],r=cor(a,b),
        multiplier=1.96,margin=1.96*sd(diff),outside=sum(abs(diff-mean(diff))>1.96*sd(diff))))
print(c(r_after=cor(a,b-mean(diff)),bias_after=mean(diff-mean(diff)),
        sd_after=sd(diff-mean(diff)),trend=unname(coef(lm(diff~I((a+b)/2)))[2])))
print(c(a2=a[2],b2=b[2],rise=b[2]-b[1],run=a[2]-a[1],slope=slopes[1],
        count=length(slopes),minimum=min(slopes),change=10*deming))
for (ratio in c(0.25,1,4)) {
  fit <- optimize(function(s) sum(((b-mean(b))-s*(a-mean(a)))^2)/(ratio+s^2),
                  c(0,3),tol=1e-10)
  s <- fit$minimum
  print(c(ratio=ratio,slope=s,intercept=mean(b)-s*mean(a)))
  if(ratio==1) stopifnot(abs(s-deming)<1e-7)
}
