source("r/M61_L1.R")
print(d)
print(c(z_alpha=qnorm(.975),z_power=qnorm(.8),ratio=normal[2]/normal[1]))
for (i in seq_len(nrow(d))) {
  n <- ceiling(exact[i])
  sizes <- c(n-1,n)
  prob <- function(m) power.t.test(n=m,delta=d$difference[i],sd=d$sd[i],
    sig.level=d$alpha[i],strict=TRUE)$power
  pw <- sapply(sizes,prob)
  print(data.frame(n=sizes,total=2*sizes,power=pw))
  stopifnot(pw[1]<d$power[i],pw[2]>=d$power[i])
}
source("r/M61_L2.R")
p0 <- .25
u <- qnorm(.975)*sqrt(2*p0*(1-p0))
v <- qnorm(.8)*sqrt(.2*.8+.3*.7)
means <- c(8,10,12)
print(means)
print(c(p1=.2,p2=.3,p0=p0,u=u,v=v,n=((u+v)/.1)^2,total=2*ceiling(p),
        rho=.3,fisher=atanh(.3),pairs=ceiling(c),center=mean(means),
        between=var(means),sd=5,within=25,per_group=ceiling(a),N=3*ceiling(a)))
stopifnot(abs(((u+v)/.1)^2-p)<.001)
for(n in c(293,294)) print(c(n=n,power=power.prop.test(n=n,p1=.2,p2=.3)$power))
for(n in c(31,32)) print(c(n=n,power=power.anova.test(groups=3,n=n,between.var=4,within.var=25)$power))
source("r/M61_L3.R")
print(c(q=.5,hr=.75,logHR=log(.75),events_required=ceiling(events)))
for (frac in c(.3,.4,.5)) print(c(fraction=frac,total=ceiling(ceiling(events)/frac)))
print(c(margin=3,sd=10,true_difference=0,z_one=qnorm(.95),z_central=qnorm(.9),coverage=.9))
for (n in c(190,191)) {
  se <- 10*sqrt(2/n)
  bound <- 3-qnorm(.95)*se
  prob <- max(0,2*pnorm(bound/se)-1)
  print(c(n=n,se=se,bound=bound,power=prob))
  stopifnot((prob>=.8)==(n>=ceiling(equiv)))
}
