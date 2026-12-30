# Run Rscript analysis.R from this directory; base R only.
t <- read.csv("trial.csv", na.strings=c(""))
c <- read.csv("cohort.csv")
stopifnot(!anyDuplicated(t$id), nrow(t)==16, all(c$events<=c$n))
tab <- with(t, table(arm,day28))
print(tab)
p1 <- tab["1","1"]/sum(tab["1",])
p0 <- tab["0","1"]/sum(tab["0",])
wilson <- function(x,n,z=qnorm(.975)){
 p <- x/n; m <- (p+z^2/(2*n))/(1+z^2/n)
 h <- z*sqrt(p*(1-p)/n+z^2/(4*n^2))/(1+z^2/n)
 c(m-h,m+h)
}
w1 <- wilson(3,6); w0 <- wilson(1,6)
d <- p1-p0
ci <- c(d-sqrt((p1-w1[1])^2+(w0[2]-p0)^2),
        d+sqrt((w1[2]-p1)^2+(p0-w0[1])^2))
print(c(RD=d,RR=p1/p0,cilo=ci[1],cihi=ci[2]))
print(fisher.test(tab))
print(with(t,table(arm,is.na(day28))))
print(sum(t$arm!=t$received)); print(aggregate(adverse~arm,t,sum))
a <- aggregate(cbind(events,n)~exposed,c,sum)
p <- a$events/a$n
print(c(RR=p[2]/p[1],RD=p[2]-p[1]))
w <- aggregate(n~age_stratum,c,sum); w$weight <- w$n/sum(w$n); w$n <- NULL
cc <- merge(c,w,by="age_stratum")
cc$weighted <- cc$weight*cc$events/cc$n
s <- aggregate(weighted~exposed,cc,sum)
print(s)
print(c(RR=s$weighted[2]/s$weighted[1],RD=s$weighted[2]-s$weighted[1]))
stopifnot(abs(d-1/3)<1e-12,abs(fisher.test(tab)$p.value-6/11)<1e-12,
          abs(s$weighted[2]-5/12)<1e-12)
# Fisher's conditional MLE odds ratio in R differs from cross-product OR=5.
