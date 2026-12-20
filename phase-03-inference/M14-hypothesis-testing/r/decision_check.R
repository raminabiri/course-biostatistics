source("r/M14_workshop.R")
stopifnot(!anyDuplicated(values$id),all(is.finite(a)))
print(c(n=length(a),sum=sum(a),mean=mean(a),ss=sum((a-mean(a))^2),sd=sd(a),target=target,
        diff=mean(a)-target,first=a[1],second=a[2],first_dev=a[1]-mean(a),
        second_dev=a[2]-mean(a),se=se))
alpha <- .05
print(c(alpha=alpha,level=1-alpha,tail=alpha/2,critical1=qt(1-alpha,df),
        critical2=qt(1-alpha/2,df),margin=qt(1-alpha/2,df)*se))
for (side in c("greater","less","two.sided")){
 fit <- t.test(a,mu=target,alternative=side)
 print(c(side=side))
 print(c(t=unname(fit$statistic),df=df,p=fit$p.value,lower=fit$conf.int[1],upper=fit$conf.int[2]))
}
print(c(left_area=pt(-abs(tval),df),right_area=right,split_after=2*alpha))
print(c(shift=50,shifted_mean=mean(a+50),shifted_target=target+50))
for (mu in c(50,52,54,60)){
 fit <- t.test(a,mu=mu)
 print(c(mu=mu,t=unname(fit$statistic),p=fit$p.value))
 stopifnot((fit$p.value>=alpha)==(mu>=fit$conf.int[1] && mu<=fit$conf.int[2]))
}
stopifnot(abs(two-t.test(a+50,mu=100)$p.value)<1e-10,
          max(abs(ci-(t.test(a,mu=target)$conf.int-target)))<1e-10)
