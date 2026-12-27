d <- read.csv("data/M52_rates.csv")
stopifnot(all(d$exposure>0))
tot <- aggregate(cbind(events,exposure)~group,d,sum)
tot$rate <- tot$events/tot$exposure
print(tot)
model <- glm(events~group+offset(log(exposure)),poisson(),d)
print(coef(summary(model)))
manual <- d$exposure*tot$rate[match(d$group,tot$group)]
print(cbind(d,manual))
stopifnot(max(abs(manual-fitted(model)))<1e-7)
print(c(rate_ratio=tot$rate[2]/tot$rate[1],unit_ratio=100,
        converted=exp(coef(glm(events~group+offset(log(exposure/100)),poisson(),d)))))
x <- read.csv("data/M52_counts.csv")$events
mu <- mean(x)
size <- mu^2/(var(x)-mu)
q <- 0.25
p0 <- exp(-mu)
p1 <- mu*p0
print(c(n=length(x),zero=sum(x==0),mean=mu,variance=var(x),size=size,
        nb0=dnbinom(0,size,mu=mu),poisson0=p0,poisson1=p1,gate=q,positive=1-q,
        zip0=q+(1-q)*p0,zip1=(1-q)*p1,hurdle1=(1-q)*p1/(1-p0),
        conditional1=p1/(1-p0),zipmean=(1-q)*mu,hurdlemean=(1-q)*mu/(1-p0)))
stopifnot(abs(p1-dpois(1,mu))<1e-10)
z <- read.csv("data/M52_table.csv",colClasses=c("factor","factor","factor","numeric"))
r <- with(z,ave(count,a,stratum,FUN=sum))
s <- with(z,ave(count,b,stratum,FUN=sum))
n <- with(z,ave(count,stratum,FUN=sum))
e <- r*s/n
part <- 2*(z$count*log(z$count/e)-z$count+e)
print(cbind(z,r,s,n,e,part))
fit <- glm(count~a*stratum+b*stratum,poisson(),z)
print(c(cells=nrow(z),rank=fit$rank,df=df.residual(fit),G2=sum(part),
        p=pchisq(sum(part),df.residual(fit),lower.tail=FALSE)))
stopifnot(all(z$count>0),max(abs(e-fitted(fit)))<1e-7,abs(sum(part)-deviance(fit))<1e-7)
