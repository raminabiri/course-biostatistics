source("r/M53_L1.R")
print(start)
print(data.frame(d,initial,fitted=fitted(fit),residual=residuals(fit)))
for (shape in c(1,2)) {
  half <- 2/(2^(1/shape)-1)^(1/1.5)
  f <- function(x) curve(x,10,90,2,1.5,shape)
  print(c(shape=shape,at_mid=f(2),half=half,response=f(half)))
  stopifnot(abs(uniroot(function(x) f(x)-50,c(.01,100),tol=1e-10)$root-half)<1e-7)
}
d <- read.csv("data/M53_probit.csv")
stopifnot(all(d$input>0),all(d$positive>=0 & d$positive<=d$total))
fit <- glm(cbind(positive,total-positive)~log(input),family=binomial("probit"),data=d)
eta <- predict(fit)
print(cbind(d,negative=d$total-d$positive,logx=log(d$input),eta,p=pnorm(eta)))
a <- unname(coef(fit)[1])
b <- unname(coef(fit)[2])
target <- c(.25,.5,.75)
x <- exp((qnorm(target)-a)/b)
print(c(a=a,b=b,df=df.residual(fit)))
print(data.frame(target,x,back=pnorm(a+b*log(x))))
stopifnot(max(abs(pnorm(eta)-fitted(fit)))<1e-8,max(abs(pnorm(a+b*log(x))-target))<1e-8)
source("r/M53_L3.R")
stopifnot(max(abs(SSmicmen(x,100,2)-mm))<1e-9,
          max(abs(SSlogis(t,100,4,2)-logistic))<1e-9,
          max(abs(SSgompertz(t,100,exp(2),exp(-.5))-gompertz))<1e-9)
print(c(cap=100,rate=.5,mid_time=4,half_gompertz=4-log(log(2))/.5,
        simple=96,full=60,extra=2,df=20,gain=(96-60)/2,noise=60/20))
