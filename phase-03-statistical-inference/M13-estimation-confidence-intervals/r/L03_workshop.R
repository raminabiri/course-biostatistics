d <- read.csv("data/measurements.csv")
a <- d$value[d$group=="A"]; b <- d$value[d$group=="B"]
t.test(a,b,var.equal=FALSE)

p <- read.csv("data/L03_pairs.csv")
stopifnot(!anyDuplicated(p$isolate), all(complete.cases(p)))
t.test(p$before,p$after,paired=TRUE)

wilson <- function(x,n) {
 p <- x/n; z <- qnorm(.975); c0 <- (p+z^2/(2*n))/(1+z^2/n)
 h <- z*sqrt(p*(1-p)/n+z^2/(4*n^2))/(1+z^2/n)
 c(c0-h,c0+h)
}
rd <- function(x,n,y,m){
 p <- x/n; q <- y/m; w <- wilson(x,n); v <- wilson(y,m); d <- p-q
 h <- qnorm(.975)*sqrt(p*(1-p)/n+q*(1-q)/m)
 c(d, d-sqrt((p-w[1])^2+(v[2]-q)^2),d+sqrt((w[2]-p)^2+(q-v[1])^2),d-h,d+h)
}
s <- read.csv("data/L03_risk.csv"); print(t(mapply(rd,s$eventsA,s$nA,s$eventsB,s$nB)))

sessionInfo()
