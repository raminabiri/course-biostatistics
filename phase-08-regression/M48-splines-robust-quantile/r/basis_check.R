source("r/M48_workshop.R")
s <- lm(y~x+basis(x))
alt <- lm(y~splines::ns(x,knots=12,Boundary.knots=c(4,20)))
print(coef(s))
print(c(error=max(abs(fitted(s)-fitted(alt))),scale=256))
stopifnot(max(abs(fitted(s)-fitted(alt)))<1e-8)
u <- abs((y-robust$par[1]-robust$par[2]*x)/2)
w <- pmin(1,1.345/u)
print(coef(lm(y~x,weights=w)))
stopifnot(max(abs(coef(lm(y~x,weights=w))-robust$par))<1e-5)
for (tau in c(.5,.9)){
 residual <- c(-2,2)
 print(c(tau=tau,negative=(tau-1)*residual[1],positive=tau*residual[2]))
}
