source("r/M15_workshop.R")
print(data.frame(n=c(length(a),length(b)),mean=c(mean(a),mean(b)),sd=c(sd(a),sd(b)),
                 ss=c((length(a)-1)*var(a),(length(b)-1)*var(b))))
J <- exp(lgamma(df/2)-.5*log(df/2)-lgamma((df-1)/2))
print(c(df=df,pooled=pooled,delta=mean(a)-mean(b),d=d,approx=1-3/(4*df-1),J=J,exact_g=J*d))
print(t.test(a,b,var.equal=TRUE)$conf.int)
print(with(events,table(group,event)))
print(c(pa=pa,pb=pb,rd=rd,points=100*rd,rr=rr,relative=100*(rr-1),or=or,reverse=1/rr))
for(effect in c(d,d/2)){
  exact <- power.t.test(delta=effect,sd=1,power=.8,strict=TRUE)$n
  n <- ceiling(exact)
  print(c(effect=effect,alpha=.05,target=.8,exact=exact,n=n,total=2*n,
          before=power.t.test(n=n-1,delta=effect,sd=1,strict=TRUE)$power,
          power=power.t.test(n=n,delta=effect,sd=1,strict=TRUE)$power,
          loss=.15,enrol=ceiling(n/.85)))
}
stopifnot(abs(d*sqrt(length(a)*length(b)/(length(a)+length(b)))-t.test(a,b,var.equal=TRUE)$statistic)<1e-10)
se <- sqrt(sum(1/with(events,table(group,event))))
print(c(logOR=log(or),SE=se,critical=qnorm(.975),exp(log(or)+c(-1,1)*qnorm(.975)*se),
        odds_a=pa/(1-pa),odds_b=pb/(1-pb),alternative_d=(mean(a)-mean(b))/4,retained=.85))
