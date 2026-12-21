source("r/M65_L1.R")
cells <- data.frame(Tx=rep(0:1,each=2),Z=rep(0:1,2),Y=c(d$control,d$treated))
model <- lm(Y~Tx*Z,cells)
print(cells)
print(coef(model))
print(df.residual(model))
print(coef(lm(Y~Tx*I(1-Z),cells)))
print(d$treated/d$control)
a <- 3
b <- 2
direct <- 4
print(c(a=a,b=b,direct=direct,indirect=a*b,total=direct+a*b))
stopifnot(isTRUE(all.equal(unname(coef(model)[4]),interaction)),df.residual(model)==0)
